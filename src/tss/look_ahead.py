"""Check 11 on the real records: scramble everything from the forecast date on, forecast again, and compare.

    python -m tss.look_ahead            the three stages, one process each
    python -m tss.look_ahead records    one stage: records, fleets or early

One database connection is open at a time and each stage gives its memory back, since holding two of them made
Windows grow its page file by 12 GB.
"""
import json
import shutil
import sys

import pandas as pd

from tss import checks, fair_test, forecast, guard, history, made_up
from tss.stage import WORK, connect

STAGES = ("records", "fleets", "early")


def moved(a, b, columns):
    both = a.merge(b, on="company", how="outer", suffixes=("", "_after"), indicator=True)
    out = {"companies": len(a), "only_in_one": int((both._merge != "both").sum())}
    both = both[both._merge == "both"]          # a company on one side only is already counted
    out["in_both"] = len(both)
    for c in columns:
        out[c] = int((both[c] != both[f"{c}_after"]).sum())
    return out


def alone(make):
    """Run one query-heavy job on its own connection and close it."""
    db = connect("2GB", 2)
    try:
        return make(db)
    finally:
        db.close()


def stage(name, source=WORK, when="main", builders=None):
    start = fair_test.DATES[when][0]
    builders = builders or checks.builders()
    folder = source / "scrambled"
    out = {}

    def compare(make, columns):
        before, after = (alone(lambda db: make(db, f)) for f in (source, folder))
        return moved(before, after, columns)

    try:
        if name == "records":
            out["forecast_date"] = str(start)
            out["scrambled"] = made_up.scramble(source, folder, start)
            out["forecasts_moved"] = compare(lambda db, f: forecast.make(db, start, builders, f), list(builders))
            out["scores_moved"] = compare(lambda db, f: history.scores(db, start, f)[["company", "flagged", "over", "new_over"]], ["flagged", "over", "new_over"])
        elif name == "fleets":
            out["scrambled_with_fleets"] = made_up.scramble(source, folder, start, companies_filed_later=True)
            out["filed_forecasts_moved"] = compare(lambda db, f: forecast.make(db, start, builders, f, filed_only=True), list(builders))
        elif name == "early":
            # The same test has to be able to fail, so this one scrambles six months from before the forecast date too.
            earlier = (pd.Timestamp(start) - pd.DateOffset(months=6)).date()
            out["scrambled_too_early"] = made_up.scramble(source, folder, earlier)
            out["moved_when_the_past_is_scrambled"] = compare(lambda db, f: forecast.make(db, start, builders, f), list(builders))
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    return out


def add(name, out):
    path = fair_test.TOTALS / "look_ahead.json"
    so_far = json.loads(path.read_text(encoding="utf-8")) if path.exists() and name != STAGES[0] else {}
    fair_test.save("look_ahead", {**so_far, **out})


def main(which):
    if which:
        out = stage(which)
        add(which, out)
        for k, v in out.items():
            print(k, v, flush=True)
        return 0
    for name in STAGES:
        code, lowest = guard.run([sys.executable, "-W", "ignore::FutureWarning", "-m", "tss.look_ahead", name])
        print(f"-- {name}: exit {code}, lowest free space {lowest:.1f} GB", flush=True)
        if code:
            return code
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
