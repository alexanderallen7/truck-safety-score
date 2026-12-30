"""Stream the government's files straight to Parquet, with a manifest.

    python -m tss.download 2026-12-29 inspections violations

Each file is read once and written as it arrives, so the CSV never touches the
disk. The manifest records the row count, the date range, and the SHA-256 of
both the bytes received and the Parquet file.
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


def server_count(url):
    return int(get(url, {"$select": "count(*) as n"}).text.split()[1].strip('"'))


def fetch(name, folder):
    """Download one file. Returns its manifest entry."""
    url = files.BASE.format(id=files.dataset_id(name))
    cols = files.columns(name)
    before = server_count(url)
    say(name, f"{before:,} rows on the server")
    started = time.time()
    response = get(url, {"$select": ",".join(cols), "$limit": LIMIT}, stream=True)
    body = HashedStream(response)
    types = {c: pa.int64() if c in files.WHOLE_NUMBERS else pa.string() for c in cols}
    reader = pacsv.open_csv(
        pa.PythonFile(body, mode="r"),
        read_options=pacsv.ReadOptions(block_size=16 << 20),
        parse_options=pacsv.ParseOptions(newlines_in_values=True),
        convert_options=pacsv.ConvertOptions(
            column_types=types, null_values=[""], strings_can_be_null=True,
            quoted_strings_can_be_null=True),
    )
    path = folder / f"{name}.parquet"
    part = folder / f"{name}.part"
    rows, first, last, told = 0, None, None, time.time()
    date_col = files.DATE_COLUMN.get(name)
    with pq.ParquetWriter(part, pa.schema(list(types.items())), compression="zstd",
                          compression_level=6) as out:
        waiting, size = [], 0
        for batch in reader:
            rows += batch.num_rows
            if date_col and batch.num_rows:
                low_high = pc.min_max(batch.column(date_col)).as_py()
                if low_high["min"] is not None:
                    first = min(first or "~", low_high["min"])
                    last = max(last or "", low_high["max"])
            waiting.append(batch)
            size += batch.num_rows
            if size >= 500_000:
                out.write_table(pa.Table.from_batches(waiting))
                waiting, size = [], 0
            if time.time() - told > 30:
                told = time.time()
                say(name, f"{rows:,} rows, {body.bytes / 1e6:,.0f} MB")
        if waiting:
            out.write_table(pa.Table.from_batches(waiting))
    after = server_count(url)
    # The export can hold a few thousand more rows than the counter, because the two
    # aren't refreshed together. Fewer would mean the download was cut off.
    if rows < min(before, after):
        raise RuntimeError(f"{name}: read {rows:,} rows, the server has {before:,}")
    part.replace(path)
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            digest.update(block)
    entry = {
        "file": name, "dataset": files.dataset_id(name),
        "fetched_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "rows": rows, "rows_on_server_before": before, "rows_on_server_after": after,
        "date_column": date_col, "first_date": first, "last_date": last,
        "bytes_received": body.bytes, "sha256_received": body.sha.hexdigest(),
        "parquet_bytes": path.stat().st_size, "sha256_parquet": digest.hexdigest(),
        "columns": cols, "seconds": round(time.time() - started),
    }
    (folder / f"{name}.json").write_text(json.dumps(entry, indent=1))
    say(name, f"done: {rows:,} rows, {first} to {last}, "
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
        for attempt in range(5):
            try:
                fetch(name, folder)
                break
            except (requests.RequestException, pa.ArrowInvalid, OSError, RuntimeError) as e:
                say(name, "failed:", type(e).__name__, str(e)[:200])
                time.sleep(20)
        else:
            raise SystemExit(f"{name} could not be saved")
        write_manifest(folder)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
