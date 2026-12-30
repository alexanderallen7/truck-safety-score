"""docs/data_manifest.json: what was saved, when, and how many rows. No company data. python -m tss.manifest"""
import json

import duckdb

from tss.stage import RAW, ROOT, SAVED, saved

# The column with the date in it, and how it's written.
DATES = {"inspections": ("insp_date", "%Y%m%d"), "crashes": ("report_date", "%Y%m%d"), "sms_inspections": ("insp_date", "%d-%b-%y"),
         "sms_violations": ("insp_date", "%d-%b-%y"), "sms_crashes": ("report_date", "%d-%b-%y")}
KEEP = ("file", "dataset", "fetched_utc", "rows", "rows_on_server", "bytes_received", "parquet_bytes", "parquet_sha256")


def main():
    db = duckdb.connect()
    out = {"saved_on": SAVED, "source": "https://data.transportation.gov", "files": []}
    for path in sorted(RAW.glob("*.json")):
        if path.name == "manifest.json":
            continue
        m = json.loads(path.read_text())
        row = {k: m[k] for k in KEEP if k in m}
        if path.stem in DATES:
            c, f = DATES[path.stem]
            row["first_day"], row["last_day"] = db.execute(
                f"select min(strptime({c}, '{f}'))::date::varchar, max(strptime({c}, '{f}'))::date::varchar from {saved(path.stem)}").fetchone()
        out["files"].append(row)
    (ROOT / "docs" / "data_manifest.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    return out


if __name__ == "__main__":
    for f in main()["files"]:
        print(f)
