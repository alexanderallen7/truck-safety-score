"""The monthly record: a forecast saved before the month is known, and graded once the crashes are in.

    python -m tss.month run                save this month's forecast, then grade any month that's ready
    python -m tss.month run --tryout       the same on the files already here, writing nothing to record/

The list of companies stays in data/record. What goes in record/ is its SHA-256 and totals by fleet size, so nobody
can change a forecast afterward without it showing. States have up to 90 days to report a crash, so a month is graded
once 120 days have passed since it ended. Nothing here commits or pushes.
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

from tss import checks, fair_test, forecast, guard, history, october, raw
from tss.stage import ROOT, SAVED, STUDY, WORK, connect

PUBLIC = ROOT / "record"
PRIVATE = ROOT / "data" / "record"
WAIT = 120
FEW = 20


def next_month(first):
    return (first.replace(day=1) + timedelta(days=32)).replace(day=1)


def make(db, first, folder=WORK, builders=None):
    """One row per company in the test on the first of the month: fleet size, each method's forecast and its pick."""
    f = history.snapshot(db, first, folder)
    f = f.merge(forecast.make(db, first, builders or checks.builders(), folder), on="company", validate="one_to_one")
    f = fair_test.main_group(f).assign(later=1.0).sort_values("company").reset_index(drop=True)
    c, keep = fair_test.contest(f, checks.METHODS)
    out = pd.DataFrame({"company": keep.company, "trucks": keep.trucks.astype(int), "current": c.part("current")})
    for name in checks.METHODS:
        out[name] = c.part(name).round(9)
    for name in checks.OWN:
        out[f"{name}_expected"] = (keep[name] * keep.trucks).round(9)
    return out.reset_index(drop=True)


def totals(rows):
    """By fleet size, with small groups left out."""
    out = []
    for name, (a, b) in fair_test.SIZES.items():
        g = rows[rows.trucks.between(a, b)]
        if len(g) >= FEW and (g.current > 0).sum() >= FEW:
            out.append({"fleet": name, "companies": len(g), "trucks": int(g.trucks.sum()), "trucks_picked": float((g.current * g.trucks).sum()),
                        "expected_a_year": {m: float(g[f"{m}_expected"].sum()) for m in checks.OWN}})
    return out


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(fair_test.plain(value), indent=1) + "\n", encoding="utf-8", newline="\n")


def save(db, first, folder=WORK, public=PUBLIC, private=PRIVATE, today=None, builders=None, data_day=SAVED):
    """Make the forecast for the month starting on first. A saved month is never written over."""
    today = today or date.today()
    name = first.strftime("%Y-%m")
    if (public / f"{name}.json").exists():
        return "already saved"
    if today >= next_month(first):
        raise ValueError(f"{name} is already over, so a forecast for it wouldn't be one")
    rows = make(db, first, folder, builders)
    text = rows.to_csv(index=False, lineterminator="\n", float_format="%.9g").encode()
    private.mkdir(parents=True, exist_ok=True)
    (private / f"{name}.csv").write_bytes(text)
    write(public / f"{name}.json", {
        "month": name, "saved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "files_from": data_day,
        "uses_records_that_arrived_before": str(first), "list_sha256": hashlib.sha256(text).hexdigest(), "methods_sha256": october.fingerprint(),
        "companies": len(rows), "trucks": int(rows.trucks.sum()), "by_fleet_size": totals(rows), "grade": None})
    return "saved"


def ready(first, data_day):
    return date.fromisoformat(data_day) >= next_month(first) + timedelta(days=WAIT)


def grade(db, first, folder=WORK, public=PUBLIC, private=PRIVATE, data_day=SAVED):
    """Count the month's crash records at the companies each method picked, from the list that was saved."""
    path = public / f"{first:%Y-%m}.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    if record["grade"]:
        return "already graded"
    if not ready(first, data_day):
        return f"too early, {WAIT} days have to pass"
    text = (private / f"{first:%Y-%m}.csv").read_bytes()
    if hashlib.sha256(text).hexdigest() != record["list_sha256"]:
        raise ValueError(f"the saved list for {first:%Y-%m} isn't the one that was fingerprinted")
    rows = pd.read_csv(private / f"{first:%Y-%m}.csv")
    later = forecast.crash_counts(history.outcomes(db, first, next_month(first), folder), rows.company)
    share = {m: float((rows[m] * later).sum() / later.sum()) for m in ["current", *checks.METHODS]}
    rng, draws = np.random.default_rng(20270101), {m: [] for m in checks.METHODS}
    for _ in range(1000):
        w = np.bincount(rng.integers(0, len(rows), len(rows)), minlength=len(rows)) * later
        for m in checks.METHODS:
            draws[m].append(((rows[m] - rows.current) * w).sum() / w.sum())
    record["grade"] = {"files_from": data_day, "crash_records": float(later.sum()), "share": share,
                       "lead_range": {m: [float(q) for q in np.percentile(d, [2.5, 97.5])] for m, d in draws.items()}}
    write(path, record)
    return "graded"


def months_saved(public):
    return [date.fromisoformat(p.stem + "-01") for p in sorted(public.glob("20*.json"))]


def second_half(tryout):
    """Runs with TSS_SAVED set, so every path points at the files just fetched."""
    public, private = (WORK / "tryout", WORK / "tryout" / "lists") if tryout else (PUBLIC, PRIVATE)
    db = connect()
    first = date.today().replace(day=1)
    print(f"{first:%Y-%m}:", save(db, first, public=public, private=private))
    for m in months_saved(public):
        print(f"grade {m:%Y-%m}:", grade(db, m, public=public, private=private))


def tidy(day, raw_folder, work_folder):
    """After a real run, keep that day's scoring and company files and drop the rest, about a gigabyte a month."""
    if day == STUDY or raw_folder.name != day or work_folder.name != f"work_{day}":
        raise ValueError("only a monthly run's own folders are ever cleaned up")
    for p in raw_folder.glob("*.parquet"):
        if not p.name.startswith("sms_") and p.name != "companies.parquet":
            p.unlink()
    shutil.rmtree(raw_folder / "pieces", ignore_errors=True)
    shutil.rmtree(work_folder, ignore_errors=True)


def run(tryout):
    if not raw.FREEZE.exists() or not october.unchanged():
        raise SystemExit("the methods have to be frozen and unchanged")
    today = str(date.today())
    env = {**os.environ, "TSS_SAVED": SAVED if tryout else today}
    os.environ.update(env)          # the guard's steps inherit it
    steps = [["tss.month", "second-half", *(["--tryout"] if tryout else [])]]
    if not tryout:
        steps = [["tss.download", today], ["tss.raw"]] + steps
    for s in steps:
        code, lowest = guard.run([sys.executable, "-W", "ignore::FutureWarning", "-m", *s])
        if code:
            raise SystemExit(f"{s[0]} stopped with code {code}, lowest free space {lowest:.1f} GB")
    if not tryout:
        tidy(today, ROOT / "data" / "raw" / today, ROOT / "data" / f"work_{today}")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["run", "second-half"])
    a.add_argument("--tryout", action="store_true")
    a = a.parse_args()
    run(a.tryout) if a.what == "run" else second_half(a.tryout)
