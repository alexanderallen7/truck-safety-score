"""Learn from a year ago, forecast from today, using only what was on file."""
from datetime import date

import pandas as pd

from tss import history, models
from tss.stage import WORK


def year_before(as_of):
    return date(as_of.year - 1, as_of.month, as_of.day)


def crash_counts(rows, companies, only=None):
    if only is not None:
        rows = rows[only(rows)]
    return rows.groupby("company").size().reindex(companies, fill_value=0).to_numpy(float)


def training(db, as_of, folder=WORK, filed_only=False):
    """The snapshot a year before as_of, and the crashes since then that had been reported by as_of."""
    before = year_before(as_of)
    f = history.features(db, before, folder)
    if filed_only:
        f = f[f.filed.notna() & (f.filed < pd.Timestamp(as_of))].reset_index(drop=True)
    y = crash_counts(history.outcomes(db, before, as_of, folder, known_by=as_of), f.company)
    return f, y


def make(db, as_of, builders, folder=WORK, filed_only=False):
    """Expected crashes per truck from each method for every company in the test on as_of."""
    old, y = training(db, as_of, folder, filed_only)
    now = history.features(db, as_of, folder)
    if filed_only:
        now = now[now.filed_before].reset_index(drop=True)
    keep = old.trucks <= 60_000
    x_old, x_now = models.table(old[keep]), models.table(now)
    out = pd.DataFrame({"company": now.company})
    for name, build in builders.items():
        out[name] = build(x_old).fit(x_old, y[keep.to_numpy()]).predict(x_now)
    return out
