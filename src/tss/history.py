"""Everything known on a forecast date, everything that came after, and what the two scores said."""
from datetime import date, timedelta

import numpy as np

from tss import score
from tss.raw import FIRST_DAY, folder_file, later_crashes, score_tables
from tss.stage import WORK

# Inspections go back to December 29, 2023, so on the first forecast date there are 338 days of them. Models look
# back the same number of days on every date, so that a count means the same thing when they learn and when they score.
LOOK_BACK = (date(2024, 12, 1) - FIRST_DAY).days

SOURCES = ["inspections", "violations", "trucks_seen", "crashes", "companies"]


def features(db, as_of, folder=WORK, look_back=LOOK_BACK):
    for name in SOURCES:
        db.execute(f"create or replace temp view src_{name} as select * from {folder_file(folder, name)}")
    db.execute(f"create or replace temp table look as select date '{as_of}' as as_of, date '{as_of - timedelta(days=look_back)}' as since")
    score.run_file(db, "features.sql")
    f = db.execute("select * from features order by company").df()
    # A company with none of something is missing from that table, so its count is zero.
    counts = list(f.columns[f.columns.get_loc("inspections"):])
    f[counts] = f[counts].astype("float64").fillna(0)
    return f


def scores(db, as_of, folder=WORK, extra=""):
    """The current score and the approved version, one row per company with anything measured."""
    score_tables(db, as_of, folder, extra)
    score.current(db)
    score.approved(db)
    now = db.execute("""
        select company, bool_or(flagged) as flagged, coalesce(max(percentile - cutoff), -101) as over,
               """ + ", ".join(f"bool_or(flagged and category = '{c}') as flagged_{c}" for c in score.CATEGORIES) + """
        from flags group by company order by company""").df()
    new = db.execute("""
        select company, bool_or(flagged) as new_flagged, coalesce(max(percentile - cutoff), -101) as new_over
        from new_flags group by company order by company""").df()
    return now.merge(new, on="company", how="outer")


def outcomes(db, start, end, folder=WORK, known_by=None):
    """Crash records per company from start up to end. known_by keeps only those that had arrived by a date."""
    later_crashes(db, start, end, folder)
    rows = db.fetchdf()
    if known_by:
        rows = rows[rows.known < np.datetime64(known_by)]
    rows["month"] = rows.day.dt.to_period("M").astype(str)
    return rows


def snapshot(db, as_of, folder=WORK, with_scores=True, look_back=LOOK_BACK):
    f = features(db, as_of, folder, look_back)
    if with_scores:
        f = f.merge(scores(db, as_of, folder), on="company", how="left")
        for c in [c for c in f.columns if c.startswith("flagged") or c == "new_flagged"]:
            f[c] = f[c].fillna(False).astype(bool)
        f["over"], f["new_over"] = f["over"].fillna(-101), f["new_over"].fillna(-101)
    return f
