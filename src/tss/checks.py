"""The main test, the other dates, and every way the result could be wrong. python -m tss.checks

Everything is saved as totals in data/work/results. Nothing about a single company leaves this module.
"""
import json
import os
import sys
import time
from datetime import date

import numpy as np
import pandas as pd

from tss import fair_test, forecast, history, models, put_back, stage
from tss.contest import DRAWS, SEED, band, interval
from tss.fair_test import DATES, SIZES, main_group, result, show
from tss.stage import ROOT, WORK, connect

CHOSEN = ROOT / "src" / "tss" / "chosen.json"
YEARS_BACK = 2                          # mileage counts if it was reported for the forecast year or the two before it
MILES_PER_TRUCK = (1_000, 200_000)      # and if it comes to this many miles per truck
A_MILLION = 1_000_000                   # nobody drives this far: it's 114 miles an hour, all year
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


def known(db, start, folder, last={}):
    """What was on file and what both scores said. Several checks need the same one, so the last is kept."""
    if (start, folder) not in last:
        last.clear()
        last[start, folder] = history.snapshot(db, start, folder)
        for (name,) in db.execute("select table_name from duckdb_tables() where temporary").fetchall():
            db.execute(f'drop table "{name}"')          # they hold two years of records, and memory is short
    return last[start, folder].copy()


def snapshot(db, when, folder=WORK, filed_only=False, without_activity=False, methods=None):
    """Forecasts, both scores and what happened afterward, one row per company."""
    start, end = DATES[when]
    f = known(db, start, folder)
    if filed_only:
        f = f[f.filed_before].reset_index(drop=True)
    made = forecast.make(db, start, builders(methods, without_activity), folder, filed_only)
    f = f.merge(made, on="company", validate="one_to_one")
    f["miles"] = f.miles.where((f.miles > 0) & (f.miles_year >= start.year - YEARS_BACK))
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
    return f[(f.miles / f.trucks).between(*MILES_PER_TRUCK)]


def without_rulings(db):
    """The public files say a crash was ruled not preventable and don't say when. The score leaves those crashes out, so
    some rulings may have come after the forecast date. This is a copy where nobody knows about any of them."""
    folder = WORK / "no_rulings"
    folder.mkdir(exist_ok=True)
    for name in history.SOURCES:
        to = folder / f"{name}.parquet"
        to.unlink(missing_ok=True)
        if name == "crashes":
            db.execute(f"copy (select * replace (false as not_preventable) from {stage.work(name)}) to '{to.as_posix()}' (format parquet, compression zstd)")
        else:
            os.link(WORK / f"{name}.parquet", to)
    return folder


def shares_only(r):
    """Three companies are the whole difference between this check and the main test, so subtracting one from the other
    would describe a single company. Rounded shares are all that's kept."""
    return {"methods": {m: {k: ([round(x, 3) for x in v[k]] if k.endswith("range") else round(v[k], 3))
                            for k in ("share", "share_range", "lead", "lead_range") if k in v} for m, v in r["methods"].items()}}


def lists_per_mile(g):
    """The main test's own lists, for companies with usable mileage: how far their trucks drive, and crashes per mile.
    Then the same with no limits on miles per truck, where a few companies with impossible mileage decide the answer (plan entry 28)."""
    c, keep = fair_test.contest(g, METHODS)
    reported, per = keep[keep.miles > 0], keep.miles / keep.trucks
    million = keep[per > A_MILLION]
    return {**per_mile(mileage_group(keep), c, keep), "no_limits": per_mile(reported, c, keep),
            "limits": {"from_year": DATES["main"][0].year - YEARS_BACK, "least": MILES_PER_TRUCK[0], "most": MILES_PER_TRUCK[1]},
            "over_a_million": {"companies": len(million), "part_of_miles": million.miles.sum() / reported.miles.sum(), "miles_an_hour": A_MILLION / (365 * 24)}}


def per_mile(use, c, keep):
    """Miles per truck and crashes per mile on each list, counting only the companies in use."""
    names = ["current", *METHODS]
    part = np.array([pd.Series(c.part(m), index=keep.index)[use.index].to_numpy() for m in names])
    crashes, miles, trucks = (use[x].to_numpy(float) for x in ("later", "miles", "trucks"))
    draws = []
    for i in range(DRAWS):
        w = np.bincount(np.random.default_rng([SEED, i]).integers(0, len(use), len(use)), minlength=len(use))
        draws.append((part * crashes) @ w / ((part * miles) @ w))
    d = np.array(draws)
    out = {"companies": len(use), "everyone": {"per_mile": crashes.sum() / miles.sum(), "miles_per_truck": miles.sum() / trucks.sum()}, "methods": {}}
    for i, m in enumerate(names):
        out["methods"][m] = {"per_mile": part[i] @ crashes / (part[i] @ miles), "per_mile_range": interval(d[:, i]),
                             "against_current": interval(d[:, i] - d[:, 0]), "per_truck": part[i] @ crashes / (part[i] @ trucks),
                             "miles_per_truck": part[i] @ miles / (part[i] @ trucks)}
    return out


def same_mileage(k):
    """Fleet-size band and fifth of miles per truck inside it."""
    b = band(k.trucks)
    fifth = (k.miles / k.trucks).groupby(b).transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    return b * 10 + fifth.to_numpy(int)


def mileage(g, s, keep):
    """How much of the lead is how far trucks drive. The first is the plan's second measure. The other three were added
    after a review found that the main lists turn around per mile (plan entry 21). s is the group whose fleet sizes were filed before the date."""
    m = mileage_group(g)
    keep("with_miles", result(m, METHODS))
    keep("miles", result(m, METHODS, size="miles"))
    keep("miles_same_order", result(m, METHODS, size="miles", reorder=False))
    keep("same_mileage", result(m, METHODS, cells=same_mileage))
    keep("same_mileage_filed", result(mileage_group(s), METHODS, cells=same_mileage))
    fair_test.save("lists_per_mile", lists_per_mile(g))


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

    def keep(name, r, cut=None):
        out[name] = cut(r) if cut else r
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
    keep("big_entries", result(f, METHODS), shares_only)
    keep("preventable", result(g, METHODS, outcome="later_preventable"))
    keep("hurt", result(g, METHODS, outcome="later_hurt"))
    states = pd.factorize(g.state.fillna("none"))[0]
    keep("same_state", result(g, METHODS, cells=lambda k: band(k.trucks) * 1000 + states[g.index.get_indexer(k.index)], hold=True))
    mileage(g, s, keep)
    keep("sizes", by_size(g))
    keep("sizes_filed", by_size(s))

    quiet = snapshot(db, "main", without_activity=True)
    keep("no_activity", result(main_group(quiet), METHODS))

    unruled = main_group(snapshot(db, "main", folder=without_rulings(db)))
    keep("no_rulings", result(unruled, METHODS))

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


def mileage_only():
    """The mileage step on its own, from the saved snapshot, added to what's there."""
    out = json.loads((fair_test.TOTALS / "checks.json").read_text())

    def keep(name, r):
        out[name] = r
        say(name, r)

    mileage(*(main_group(pd.read_parquet(WORK / f"snap_{n}.parquet")).copy() for n in ("main", "strict")), keep)
    fair_test.save("checks", out)


if __name__ == "__main__":
    db = connect()
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    if step in ("main", "all"):
        main_test(db)
    if step in ("checks", "all"):
        all_checks(db)
    if step in ("dates", "all"):
        other_dates(db)
    if step == "mileage":
        mileage_only()
