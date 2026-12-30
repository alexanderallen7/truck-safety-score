"""The main test, the other dates, and every way the result could be wrong. python -m tss.checks

Everything is saved as totals in data/work/results. Nothing about a single company leaves this module.
"""
import json
import sys
import time
from datetime import date

import numpy as np
import pandas as pd

from tss import fair_test, forecast, history, models, put_back
from tss.contest import band
from tss.fair_test import DATES, SIZES, main_group, result, show
from tss.stage import ROOT, WORK, connect

CHOSEN = ROOT / "src" / "tss" / "chosen.json"
METHODS = {"approved": "new_over", "simple": "simple", "glm": "glm", "trees": "trees"}
OWN = ("simple", "glm", "trees")
ACTIVITY = ["inspections", "inspections_per_truck", "vehicle_inspections_per_truck", "traffic_stops_per_truck", "states_seen",
            "unsafe_driving_per_truck", "hours_of_service_per_truck"]


def builders(chosen=None, without_activity=False):
    """The three methods with the settings chosen on the earlier period."""
    c = chosen or json.loads(CHOSEN.read_text())
    g, t = c["glm"], dict(c["trees"])
    added = t.pop("added")
    drop = ("Inspections per truck", "Unsafe driving violations per truck") if without_activity else ()

    def columns(x):
        keep = models.base_columns(x) + added
        return [n for n in keep if not (without_activity and (n in ACTIVITY or n.startswith(("inspections_", "trucks_seen"))))]

    return {"simple": lambda x: models.SimpleRule(c["simple"]["k"], c["simple"]["crashes"]),
            "glm": lambda x: models.GLM(**g, drop=drop),
            "trees": lambda x: models.Trees(columns(x), **t)}


def snapshot(db, when, folder=WORK, filed_only=False, without_activity=False, methods=None):
    """Forecasts, both scores and what happened afterward, one row per company."""
    start, end = DATES[when]
    f = history.snapshot(db, start, folder)
    if filed_only:
        f = f[f.filed_before].reset_index(drop=True)
    made = forecast.make(db, start, builders(methods, without_activity), folder, filed_only)
    f = f.merge(made, on="company", validate="one_to_one")
    f["miles"] = f.miles.where((f.miles > 0) & (f.miles_year >= start.year - 2))
    return fair_test.outcomes_for(db, f, start, end, folder)


def fits_trucks_seen(f):
    """Check 2: the fleet on file is believable next to the different trucks seen at inspections."""
    return (f.trucks_seen <= 1.25 * f.trucks) & ~((f.trucks >= 200) & (f.trucks_seen < f.trucks / 50))


def corrected_trucks(f):
    """Check 2 again, with a fleet size corrected from the trucks seen: raised when more were seen than reported, and
    cut to 50 times what was seen when a big fleet hardly ever shows up."""
    raised = np.maximum(f.trucks, f.trucks_seen)
    return raised.where(~((f.trucks >= 200) & (f.trucks_seen < f.trucks / 50)), np.maximum(50 * f.trucks_seen, 1))


def mileage_group(f):
    """For the test per mile: reported miles that a truck could drive."""
    per = f.miles / f.trucks
    return f[per.between(1_000, 200_000)]


def spread(f):
    """Each method on each part of the period."""
    months = sorted(c for c in f if c.startswith("later_20"))
    parts = [months[i:i + 3] for i in range(0, len(months), 3)]
    if len(parts) > 1 and len(parts[-1]) < 2:
        parts[-2:] = [parts[-2] + parts[-1]]
    out = {}
    for p in parts:
        f["part"] = f[p].sum(axis=1)
        out[f"{p[0][6:]} to {p[-1][6:]}"] = result(f, METHODS, outcome="part")
    return out


def say(name, r):
    print(f"\n== {name}")
    show(r)
    sys.stdout.flush()


def main_test(db):
    """The main comparison. The snapshot is kept for the steps that follow."""
    f = snapshot(db, "main")
    f.to_parquet(WORK / "snap_main.parquet")
    r = result(main_group(f), METHODS)
    say("Main test", r)
    fair_test.save("main", r)
    return r


def by_size(f):
    return {name: result(f[f.trucks.between(a, b)], METHODS) for name, (a, b) in SIZES.items()}


def all_checks(db):
    t = time.time()
    f = pd.read_parquet(WORK / "snap_main.parquet")
    g = main_group(f).copy()
    out = {}

    def keep(name, r):
        out[name] = r
        for label, one in (r.items() if "methods" not in r else [("", r)]):
            say(f"{name} {label}", one)
        print(round(time.time() - t), "s", flush=True)
        fair_test.save("checks", out)

    strict = snapshot(db, "main", filed_only=True)
    strict.to_parquet(WORK / "snap_strict.parquet")
    s = main_group(strict)
    keep("filed", result(s, METHODS))
    keep("fits", result(g[fits_trucks_seen(g)], METHODS))
    g["corrected"] = corrected_trucks(g)
    keep("corrected", result(g, METHODS, size="corrected", cells=lambda k: band(k.corrected)))
    keep("filed_and_fits", result(s[fits_trucks_seen(s)], METHODS))
    keep("parts", spread(g))
    keep("big_entries", result(f, METHODS))
    keep("preventable", result(g, METHODS, outcome="later_preventable"))
    keep("hurt", result(g, METHODS, outcome="later_hurt"))
    states = pd.factorize(g.state.fillna("none"))[0]
    keep("same_state", result(g, METHODS, cells=lambda k: band(k.trucks) * 1000 + states[g.index.get_indexer(k.index)], hold=True))
    keep("miles", result(mileage_group(g), METHODS, size="miles"))
    keep("sizes", by_size(g))
    keep("sizes_filed", by_size(s))

    quiet = snapshot(db, "main", without_activity=True)
    keep("no_activity", result(main_group(quiet), METHODS))

    counts = put_back.build(db)
    back = snapshot(db, "main", folder=put_back.FOLDER)
    b = main_group(back)
    new = b[b.status == "put back"]
    keep("put_back", {**result(b, METHODS), "added": {**counts, "in_test": len(new), "trucks": float(new.trucks.sum()), "crashes": float(new.later.sum())}})
    return out


def other_dates(db):
    out = {}
    for when in ("march", "june"):
        f = snapshot(db, when)
        out[when] = result(main_group(f), METHODS)
        s = main_group(snapshot(db, when, filed_only=True))
        out[when + "_filed"] = result(s, METHODS)
        say(when, out[when])
        say(when + ", fleet size filed before", out[when + "_filed"])
        fair_test.save("dates", out)
    return out


if __name__ == "__main__":
    db = connect()
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    if step in ("main", "all"):
        main_test(db)
    if step in ("checks", "all"):
        all_checks(db)
    if step in ("dates", "all"):
        other_dates(db)
