"""docs/data_manifest.json: what was saved, when, and how many rows. No company data. python -m tss.manifest"""
import json

import duckdb

from tss.stage import RAW, ROOT, SAVED, saved

# The column with the date in it, and how it's written. The other files have no date to give a range for.
DATES = {"inspections": ("insp_date", "%Y%m%d"), "crashes": ("report_date", "%Y%m%d"), "sms_inspections": ("insp_date", "%d-%b-%y"),
         "sms_violations": ("insp_date", "%d-%b-%y"), "sms_crashes": ("report_date", "%d-%b-%y"), "companies": ("mcs150_date", "%Y%m%d"),
         "sms_companies": ("mcs150_date", "%d-%b-%y"), "closing_orders": ("oos_date", "%Y-%m-%d"), "citations": ("change_date", "%Y%m%d %H%M"),
         "units": ("change_date", "%Y%m%d %H%M"), "violations": ("change_date", "%Y%m%d %H%M")}
KEEP = ("file", "dataset", "fetched_utc", "rows", "rows_on_server", "bytes_received", "parquet_bytes", "sha256_received", "sha256_parquet")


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
            row["date_column"] = c
            row["first_day"], row["last_day"] = db.execute(
                f"select min(try_strptime({c}::varchar, '{f}'))::date::varchar, max(try_strptime({c}::varchar, '{f}'))::date::varchar from {saved(path.stem)}").fetchone()
        out["files"].append(row)
    (ROOT / "docs" / "data_manifest.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    return out


if __name__ == "__main__":
    for f in main()["files"]:
        print(f)
