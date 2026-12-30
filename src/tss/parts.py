"""What sits next to the main result: each category on its own, picks with no crash afterward, how the forecast lines
up with what happened, the planner, and the GLM as a table of relativities. python -m tss.parts

Totals only. A group with fewer than 20 companies or 5 crashes is left out.
"""
import itertools
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from tss import checks, fair_test, forecast, history, models, planner, score
from tss.contest import Contest, band, interval
from tss.fair_test import DATES, SIZES, main_group
from tss.stage import WORK, connect

FEW_COMPANIES, FEW_CRASHES = 20, 5
FLEETS = {"1 truck": (1, 1), "2 to 4": (2, 4), **{k: v for k, v in SIZES.items() if k != "1 to 4"}}


def enough(companies, crashes):
    return companies >= FEW_COMPANIES and crashes >= FEW_CRASHES


# ------------------------------------------------------------------ each category on its own

def against_same_size(size, crashes, flags, cells):
    """Crashes per truck at flagged companies, over what companies of the same sizes had. One answer for each row of flags."""
    k = cells.max() + 1
    rate = np.bincount(cells, crashes, k) / np.maximum(np.bincount(cells, size, k), 1e-9)
    usual = rate[cells] * size
    return np.array([crashes[f].sum() / usual[f].sum() for f in flags])


def categories(f, draws=1000, seed=11):
    size, crashes, cells = f.trucks.to_numpy(float), f.later.to_numpy(float), band(f.trucks)
    everyone = crashes.sum() / size.sum()
    flags = {c: f["flagged" if c == "any" else f"flagged_{c}"].to_numpy(bool) for c in [*score.CATEGORIES, "any"]}
    flags = {c: np.flatnonzero(x) for c, x in flags.items() if enough(x.sum(), crashes[x].sum())}
    ratios = []
    for i in range(draws):
        w = np.bincount(np.random.default_rng([seed, i]).integers(0, len(f), len(f)), minlength=len(f))
        ratios.append(against_same_size(size * w, crashes * w, flags.values(), cells))
    itself = against_same_size(size, crashes, flags.values(), cells)
    rows = []
    for j, (c, flag) in enumerate(flags.items()):
        rows.append({"category": c, "companies": len(flag), "trucks": float(size[flag].sum()), "crashes": float(crashes[flag].sum()),
                     "rate": float(crashes[flag].sum() / size[flag].sum()), "share_with_a_crash": float((crashes[flag] > 0).mean()),
                     "against_same_size": float(itself[j]), "range": interval(np.array(ratios)[:, j])})
    own = f.new_flagged.to_numpy(bool)
    return {"everyone": float(everyone), "rows": rows,
            "approved_own_list": {"companies": int(own.sum()), "trucks": float(size[own].sum()), "crashes": float(crashes[own].sum()),
                                  "rate": float(crashes[own].sum() / size[own].sum()), "both": int((own & f.flagged).sum()),
                                  "share": float(crashes[own].sum() / crashes.sum())}}


def fitness_by_size(f):
    """Driver Fitness flags against everyone else of the same size, since its flags fall mostly on some sizes."""
    rows = []
    for name, (a, b) in FLEETS.items():
        g = f[f.trucks.between(a, b)]
        k = g[g.flagged_driver_fitness]
        if enough(len(k), k.later.sum()):
            rows.append({"fleet": name, "companies": len(k), "rate": float(k.later.sum() / k.trucks.sum()), "everyone": float(g.later.sum() / g.trucks.sum())})
    return rows


# ------------------------------------------------------------------ picks with no crash afterward

def wrong_picks(f):
    c, keep = fair_test.contest(f, checks.METHODS)
    fleet = np.select([keep.trucks.between(a, b) for a, b in FLEETS.values()], list(FLEETS), "none")
    none = keep.later.to_numpy() == 0
    out = {"fleets": {}, "methods": {}}
    for name in FLEETS:
        at = fleet == name
        out["fleets"][name] = {"companies": int(at.sum()), "no_crash": float(none[at].mean())}
    for m in ["current", *checks.METHODS]:
        p = c.part(m)
        rows = {}
        for name in FLEETS:
            at = fleet == name
            rows[name] = {"picked": float(p[at].sum()), "no_crash": float((p * none)[at].sum() / p[at].sum())}
        total = {"picked": float(p.sum()), "no_crash": float((p * none).sum() / p.sum()),
                 "one_truck_share_of_picks": rows["1 truck"]["picked"] / float(p.sum()),
                 "one_truck_share_of_wrong": rows["1 truck"]["picked"] * rows["1 truck"]["no_crash"] / float((p * none).sum())}
        out["methods"][m] = {"all": total, "by_fleet": rows}
    return out


# ------------------------------------------------------------------ forecast against what happened

def calibration(f, months):
    """Companies in ten groups with the same number of trucks, from lowest to highest forecast."""
    out = {}
    for m in checks.OWN:
        g = f.sort_values([m, "company"])
        tenth = np.minimum((g.trucks.cumsum() - g.trucks / 2) / g.trucks.sum() * 10, 9.999).astype(int)
        t = pd.DataFrame({"tenth": tenth, "trucks": g.trucks, "expected": g[m] * g.trucks, "later": g.later}).groupby("tenth").sum()
        if m == "simple":
            t["expected"] *= t.later.sum() / t.expected.sum()          # its level is a five-year decayed count, so only the shape means anything
        else:
            t["expected"] *= months / 12
        out[m] = [{"tenth": int(i) + 1, "trucks": float(r.trucks), "expected": float(r.expected / r.trucks), "happened": float(r.later / r.trucks)}
                  for i, r in t.iterrows()]
        out[m + "_total"] = {"expected": float(t.expected.sum()), "happened": float(t.later.sum())}
    return out


# ------------------------------------------------------------------ the planner

GRID = {"hours": list(planner.HOURS), "total": [0.75, 1.0, 1.25], "room": [0.0, 0.25, None], "floor": [0.0, 0.1, 0.15]}
START = {"hours": "grows with fleet size", "total": 1.0, "room": 0.25, "floor": 0.1}


def describe(p, picked, f):
    """Totals for one plan. Small groups come out as None."""
    later = f.later.to_numpy(float)
    groups = []
    for g, name in enumerate(planner.GROUPS):
        at = picked & (p.group == g)
        groups.append({"fleet": name, "visits": int(at.sum()), "hours": float(p.hours[at].sum()), "crashes": float(later[at].sum())} if enough(at.sum(), later[at].sum())
                      else {"fleet": name, "visits": None if at.any() else 0, "hours": None if at.any() else 0, "crashes": None if at.any() else 0})
    hours_by_state = np.bincount(p.state[picked], p.hours[picked], len(p.states))
    full = int((hours_by_state > p.state_hours - p.hours.min()).sum()) if p.state_hours is not None else None
    return {"visits": int(picked.sum()), "hours": float(p.hours[picked].sum()), "expected": p.reached(picked), "crashes": float(later[picked].sum()),
            "share": float(later[picked].sum() / later.sum()), "groups": groups, "states_full": full}


def keep(f, expected):
    """Give each worker its own copy of the companies once, so a job is only a setting."""
    global COMPANIES
    COMPANIES = f, expected


def one_setting(job):
    choice, gap, seconds = job
    f, expected = COMPANIES
    q = planner.Problem(expected, f.trucks, f.state, **choice)
    d = describe(q, q.solve(gap, seconds), f)
    return {"setting": choice, "gap": float(q.bound / d["expected"] - 1), **q.work, **d}


def plans(f, months, seconds=120, gap=1e-4, workers=6):
    f = f.reset_index(drop=True)
    expected = (f.trees * f.trucks * months / 12).to_numpy()

    def problem(**kw):
        return planner.Problem(expected, f.trucks, f.state.fillna(""), **{**START, **kw})

    out = {"start": START, "all_crashes": float(f.later.sum()), "grid": [], "lists": {}, "limits": {}}
    p = problem()
    out["total_hours"], out["states"] = float(p.total_hours), len(p.states)
    best = p.solve(gap, seconds)
    out["best"] = {**describe(p, best, f), "gap": float(p.bound / p.reached(best) - 1)}
    rng = np.random.default_rng(5)
    lists = {
        "current": f.over.to_numpy() + rng.random(len(f)) * 1e-6,
        "current_biggest": f.flagged.to_numpy(bool) * 1e9 + f.trucks.to_numpy() / p.hours,
        "biggest": f.trucks.to_numpy() / p.hours,
        "approved": f.new_over.to_numpy() + rng.random(len(f)) * 1e-6,
        "simple": (f.simple * f.trucks).to_numpy() / p.hours,
        "trees_rate": f.trees.to_numpy(),
        "trees_total": expected,
        "trees_per_hour": expected / p.hours,
    }
    for name, s in lists.items():
        picked = p.down_the_list(s)
        assert p.meets_limits(picked)
        out["lists"][name] = describe(p, picked, f)
        assert out["best"]["expected"] >= out["lists"][name]["expected"] * (1 - 1e-3), name
    for name, kw in {"no state limits": {"room": None}, "no fleet-size floor": {"floor": 0.0}, "neither": {"room": None, "floor": 0.0}}.items():
        q = problem(**kw)
        out["limits"][name] = describe(q, q.solve(gap, seconds), f)
    small = f[["trucks", "state", "later"]].assign(state=f.state.fillna("").astype(str))
    jobs = [(dict(zip(GRID, choice)), gap, seconds) for choice in itertools.product(*GRID.values())]
    with ProcessPoolExecutor(workers, initializer=keep, initargs=(small, expected)) as pool:
        out["grid"] = list(pool.map(one_setting, jobs))
    return out


# ------------------------------------------------------------------ the GLM as relativities

def relativities(db, when="main"):
    start = DATES[when][0]
    old, y = forecast.training(db, start)
    keep = (old.trucks <= 60_000).to_numpy()
    old, y = old[keep].reset_index(drop=True), y[keep]
    x = models.table(old)
    g = checks.builders()["glm"](x).fit(x, y)
    spread = g.result.pearson_chi2 / g.result.df_resid
    f = models.factors(x, g.average, g.k, g.crashes)
    beta, se = g.result.params, g.result.bse * np.sqrt(spread)
    out = []
    for name in f:
        levels = []
        for level in f[name].cat.categories:
            at = (f[name] == level).to_numpy()
            if not enough(at.sum(), y[at].sum()):
                continue
            key = f"{name}|{level}"
            b, s = (0.0, 0.0) if level == models.BASE[name] else (beta.get(key, np.nan), se.get(key, np.nan))
            levels.append({"level": str(level), "relativity": float(np.exp(b)), "low": float(np.exp(b - 1.96 * s)), "high": float(np.exp(b + 1.96 * s)),
                           "trucks": float(x.trucks[at].sum() / x.trucks.sum()), "companies": int(at.sum()), "base": level == models.BASE[name]})
        out.append({"factor": name, "levels": levels})
    return {"base_rate": float(np.exp(beta["const"])), "average_rate": float(y.sum() / x.trucks.sum()), "spread": float(spread),
            "companies": len(x), "trucks": float(x.trucks.sum()), "crashes": float(y.sum()), "average_past": float(g.average), "k": g.k, "factors": out}


def main(which):
    db = connect()
    f = main_group(pd.read_parquet(WORK / "snap_main.parquet"))
    strict = main_group(pd.read_parquet(WORK / "snap_strict.parquet"))
    months = (DATES["main"][1].year - DATES["main"][0].year) * 12 + DATES["main"][1].month - DATES["main"][0].month
    steps = {
        "categories": lambda: {**categories(f), "fitness_by_size": fitness_by_size(f), "filed": categories(strict)},
        "wrong": lambda: wrong_picks(f),
        "calibration": lambda: calibration(f, months),
        "relativities": lambda: relativities(db),
        "planner": lambda: plans(f, months),
    }
    for name, step in steps.items():
        if which in ("all", name):
            t = time.time()
            value = step()
            fair_test.save(name, value)
            print(f"\n== {name} {time.time() - t:.0f} s\n" + json.dumps(value, indent=None, default=float)[:3500], flush=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
