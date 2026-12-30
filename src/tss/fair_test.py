"""Run the contest on a forecast date, for everyone or for part of the group."""
import json
from datetime import date

import numpy as np
import pandas as pd

from tss import forecast, history
from tss.contest import BIG_ENTRY, DRAWS, Contest, band, interval
from tss.stage import ROOT, WORK

TOTALS = ROOT / "results" / "totals"

DATES = {
    "earlier": (date(2024, 12, 1), date(2025, 12, 1)),
    "main": (date(2025, 12, 1), date(2026, 10, 1)),
    "march": (date(2026, 3, 1), date(2026, 10, 1)),
    "june": (date(2026, 6, 1), date(2026, 10, 1)),
    "october": (date(2026, 10, 1), date(2026, 11, 1)),
}
SIZES = {"1 to 4": (1, 4), "5 to 19": (5, 19), "20 to 99": (20, 99), "100 to 999": (100, 999), "1,000 or more": (1000, 1e9)}


def outcomes_for(db, f, start, end, folder=WORK):
    """Add what happened afterward to a snapshot: all crash records, and the kinds the checks need."""
    rows = history.outcomes(db, start, end, folder)
    f = f.copy()
    f["later"] = forecast.crash_counts(rows, f.company)
    f["later_hurt"] = forecast.crash_counts(rows, f.company, lambda r: r.hurt)
    f["later_preventable"] = forecast.crash_counts(rows, f.company, lambda r: ~r.not_preventable)
    for month in sorted(rows.month.unique()):
        f[f"later_{month}"] = forecast.crash_counts(rows, f.company, lambda r: r.month == month)
    return f


def contest(f, methods, outcome="later", size="trucks", cells=None, reorder=True):
    """methods maps a name to the column it ranks by. 'current' is always in. reorder=False keeps each method's order by
    crashes per truck even when something else is being shared out."""
    keep = f[f[size].notna() & (f[size] > 0)]
    where = band(keep.trucks) if cells is None else cells(keep)
    c = Contest(keep[size], keep[outcome], keep.flagged, where)
    for name, column in methods.items():
        score = keep[column]
        if reorder and size != "trucks" and column not in ("new_over", "over"):
            score = score * keep.trucks / keep[size]        # expected crashes per mile, or per truck on another count
        c.order(name, score)
    return c, keep


def result(f, methods, draws=DRAWS, lead_over="current", hold=False, **kw):
    """The table for one group: each method's share with its range, and its lead over the current score."""
    c, keep = contest(f, methods, **kw)
    names = ["current", *methods]
    d = (c.draws_with_picks_held if hold else c.draws)(names, draws) if draws else None
    out = {"companies": int(c.n), "trucks": float(keep.trucks.sum()), "crashes": float(c.crashes.sum()),
           "picked_size": float((c.size * c.flagged).sum()), "size": float(c.size.sum()), "by_chance": c.by_chance(), "methods": {}}
    base = c.share("current")
    for i, name in enumerate(names):
        m = c.measure(name)
        if d is not None:
            m["share_range"] = interval(d[:, i])
            m["lead"], m["lead_range"] = m["share"] - base, interval(d[:, i] - d[:, 0])
        out["methods"][name] = m
    return out


def main_group(f):
    return f[f.trucks <= BIG_ENTRY]


def show(r):
    """A plain table of one result."""
    rows = []
    for name, m in r["methods"].items():
        low, high = m.get("share_range", (np.nan, np.nan))
        a, b = m.get("lead_range", (np.nan, np.nan))
        rows.append([name, f"{m['share']:.1%}", f"{low:.1%} to {high:.1%}", f"{m.get('lead', np.nan) * 100:+.1f}",
                     f"{a * 100:+.1f} to {b * 100:+.1f}", f"{m['companies']:,.0f}", f"{m['with_a_crash']:.1%}",
                     f"{m['rate'] * (1e6 if m['size'] > 1e8 else 100):.3f}"])
    print(f"{r['companies']:,} companies, {r['trucks']:,.0f} trucks, {r['crashes']:,.0f} crash records, "
          f"{r['picked_size']:,.0f} picked")
    print(pd.DataFrame(rows, columns=["method", "share", "range", "lead", "lead range", "companies", "any crash", "per 100"]).to_string(index=False))


def plain(value):
    """Numbers rounded to nine digits, so the committed files don't change when nothing has."""
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, (bool, np.bool_)):
        return bool(value)
    if isinstance(value, (int, np.integer)):
        return int(value)
    if isinstance(value, (float, np.floating)):
        return None if np.isnan(value) else float(f"{value:.9g}")
    return value


def save(name, value):
    """Totals go in the repository. The site is built from them."""
    TOTALS.mkdir(exist_ok=True, parents=True)
    (TOTALS / f"{name}.json").write_text(json.dumps(plain(value), indent=1) + "\n", encoding="utf-8", newline="\n")
