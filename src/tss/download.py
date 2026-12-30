"""Stream the government's files straight to Parquet, with a manifest.

    python -m tss.download 2026-12-29 inspections violations

Each file is read once and written as it arrives, so the CSV never touches the
disk. The big ones come in pieces, a month or so at a time, because the server
drops long downloads without saying so. Every piece is checked against the
server's own count, and a piece that's already saved isn't fetched again. The
manifest records the row count, the date range, and the SHA-256 of both the
bytes received and the Parquet file.
"""
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pacsv
import pyarrow.parquet as pq
import requests

from . import files

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
LIMIT = 30_000_000


class HashedStream:
    """The response body as a file, hashing and counting what goes by."""

    def __init__(self, response):
        self.chunks = response.iter_content(1 << 20)
        self.left = b""
        self.sha = hashlib.sha256()
        self.bytes = 0
        self.closed = False

    def read(self, size=-1):
        while size < 0 or len(self.left) < size:
            chunk = next(self.chunks, None)
            if chunk is None:
                break
            self.sha.update(chunk)
            self.bytes += len(chunk)
            self.left += chunk
        if size < 0:
            size = len(self.left)
        out, self.left = self.left[:size], self.left[size:]
        return out

    def readable(self):
        return True

    def writable(self):
        return False

    def seekable(self):
        return False

    def close(self):
        self.closed = True


def say(*words):
    print(datetime.now().strftime("%H:%M:%S"), *words, flush=True)


def get(url, params, stream=False, tries=12):
    for attempt in range(tries):
        try:
            r = requests.get(url, params=params, stream=stream, timeout=(30, 900))
        except requests.RequestException as e:
            say("retrying after", type(e).__name__)
            time.sleep(15)
            continue
        if r.status_code == 200:
            return r
        say("status", r.status_code, "so waiting")
        r.close()
        time.sleep(15 if r.status_code in (429, 500, 502, 503) else 5)
    raise RuntimeError(f"gave up on {url}")


def server_count(url, only=None):
    return int(get(url, {"$select": "count(*) as n", **(only or {})}).text.split()[1].strip('"'))


def months(first, last):
    """'202312', '202401', ... up to and including last."""
    y, m = divmod(first, 100)
    while y * 100 + m <= last:
        yield f"{y}{m:02d}"
        y, m = (y, m + 1) if m < 12 else (y + 1, 1)


def pieces(name, day):
    """The filters that split a big file into pieces, or [None] to read it whole."""
    last = int(day[:4] + day[5:7])
    names = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    column = {"inspections": "insp_date", "violations": "change_date", "crashes": "report_date"}.get(name)
    if column:
        # Crashes from before 2018 are left on the server. Nothing here looks back that far.
        first = 201801 if name == "crashes" else 202312
        starts = list(months(first, last + 1 if last % 100 < 12 else last + 89))
        return [f"{column} >= '{a}' and {column} < '{b}'" for a, b in zip(starts, starts[1:])]
    if name == "companies":
        years = ["0", *(str(y) for y in range(1990, int(day[:4]) + 2))]
        return [f"add_date >= '{a}' and add_date < '{b}'" for a, b in zip(years, years[1:])] + ["add_date is null"]
    if name in ("sms_violations", "sms_inspections"):
        return [f"insp_date like '%-{names[int(m[4:]) - 1]}-{m[2:4]}'" for m in months(202411, last - 1)]
    return [None]


def read_piece(name, where, path):
    """One request, written to Parquet and checked against the server's count. Returns what went by."""
    url = files.BASE.format(id=files.dataset_id(name))
    cols = files.columns(name)
    only = {"$where": where} if where else {}
    # The server answers from two copies, one a day behind the other, so either one's count will do.
    counts = {server_count(url, only) for _ in range(4)}
    expected = max(counts)
    response = get(url, {"$select": ",".join(cols), "$limit": LIMIT, **only}, stream=True)
    body = HashedStream(response)
    types = {c: pa.int64() if c in files.WHOLE_NUMBERS else pa.string() for c in cols}
    schema = pa.schema(list(types.items()))
    date_col = files.DATE_COLUMN.get(name)
    rows, first, last = 0, None, None
    part = path.with_suffix(".part")
    with pq.ParquetWriter(part, schema, compression="zstd", compression_level=6) as out:
        if expected:
            reader = pacsv.open_csv(
                pa.PythonFile(body, mode="r"),
                read_options=pacsv.ReadOptions(block_size=16 << 20),
                parse_options=pacsv.ParseOptions(newlines_in_values=True),
                convert_options=pacsv.ConvertOptions(
                    column_types=types, null_values=[""], strings_can_be_null=True, quoted_strings_can_be_null=True))
            waiting, size = [], 0
            for batch in reader:
                rows += batch.num_rows
                if date_col and batch.num_rows:
                    seen = pc.min_max(batch.column(date_col)).as_py()
                    if seen["min"] is not None:
                        first, last = min(first or "~", seen["min"]), max(last or "", seen["max"])
                waiting.append(batch)
                size += batch.num_rows
                if size >= 500_000:
                    out.write_table(pa.Table.from_batches(waiting))
                    waiting, size = [], 0
            if waiting:
                out.write_table(pa.Table.from_batches(waiting))
    # An export can hold a few more rows than the counter. Fewer means the download was cut off.
    if rows < expected and rows not in counts:
        raise RuntimeError(f"read {rows:,} rows, the server has {' or '.join(f'{c:,}' for c in sorted(counts))}")
    part.replace(path)
    seen = {"where": where, "rows": rows, "expected": expected, "first": first, "last": last,
            "bytes": body.bytes, "sha256": body.sha.hexdigest()}
    path.with_suffix(".json").write_text(json.dumps(seen))
    return seen


def fetch(name, folder):
    """Download one file. Returns its manifest entry."""
    started = time.time()
    url = files.BASE.format(id=files.dataset_id(name))
    on_server = server_count(url)
    todo = pieces(name, folder.name)
    say(name, f"{on_server:,} rows on the server, reading {len(todo)} piece(s)")
    parts = folder / "pieces" / name
    parts.mkdir(parents=True, exist_ok=True)
    got = []
    for i, where in enumerate(todo):
        path = parts / f"{i:03d}.parquet"
        if path.exists():
            got.append(json.loads(path.with_suffix(".json").read_text()))
            continue
        for attempt in range(8):
            try:
                got.append(read_piece(name, where, path))
                break
            except (requests.RequestException, pa.ArrowInvalid, OSError, RuntimeError) as e:
                say(name, f"piece {i} failed:", type(e).__name__, str(e)[:150])
                time.sleep(20)
        else:
            raise SystemExit(f"{name} piece {i} could not be saved")
        if len(todo) > 1:
            say(name, f"piece {i + 1} of {len(todo)}, {sum(g['rows'] for g in got):,} rows so far")
    path = folder / f"{name}.parquet"
    with pq.ParquetWriter(path, pq.read_schema(parts / "000.parquet"), compression="zstd", compression_level=6) as out:
        for i in range(len(todo)):
            for batch in pq.ParquetFile(parts / f"{i:03d}.parquet").iter_batches(500_000):
                out.write_batch(batch)
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            digest.update(block)
    dates = [g for g in got if g["first"]]
    entry = {
        "file": name, "dataset": files.dataset_id(name),
        "fetched_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "rows": sum(g["rows"] for g in got), "rows_on_server": on_server, "pieces": len(todo),
        "date_column": files.DATE_COLUMN.get(name),
        "first_date": min((g["first"] for g in dates), default=None),
        "last_date": max((g["last"] for g in dates), default=None),
        "bytes_received": sum(g["bytes"] for g in got),
        "sha256_received": got[0]["sha256"] if len(got) == 1
            else hashlib.sha256("".join(g["sha256"] for g in got).encode()).hexdigest(),
        "parquet_bytes": path.stat().st_size, "sha256_parquet": digest.hexdigest(),
        "columns": files.columns(name), "seconds": round(time.time() - started),
    }
    (folder / f"{name}.json").write_text(json.dumps(entry, indent=1))
    for p in parts.iterdir():
        p.unlink()
    parts.rmdir()
    say(name, f"done: {entry['rows']:,} rows, {entry['first_date']} to {entry['last_date']}, "
              f"{entry['parquet_bytes'] / 1e6:,.0f} MB in {entry['seconds']} s")
    return entry


def write_manifest(folder):
    entries = [json.loads(p.read_text()) for p in sorted(folder.glob("*.json"))
               if p.name != "manifest.json"]
    (folder / "manifest.json").write_text(json.dumps(entries, indent=1))


def main(day, names):
    folder = RAW / day
    folder.mkdir(parents=True, exist_ok=True)
    for name in names or files.FILES:
        if (folder / f"{name}.json").exists():
            say(name, "is already saved")
            continue
        fetch(name, folder)
        write_manifest(folder)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
