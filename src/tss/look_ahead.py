"""Check 11 on the real records: scramble everything from the forecast date on, forecast again, and compare.

    python -m tss.look_ahead
"""
import shutil

import pandas as pd

from tss import checks, fair_test, forecast, history, made_up
from tss.stage import WORK, connect


def moved(a, b, columns):
    both = a.merge(b, on="company", how="outer", suffixes=("", "_after"), indicator=True)
    out = {"companies": len(a), "only_in_one": int((both._merge != "both").sum())}
    for c in columns:
        out[c] = int((both[c] != both[f"{c}_after"]).sum())
    return out


def run(db, when="main"):
    start = fair_test.DATES[when][0]
    folder = WORK / "scrambled"
    own = list(checks.OWN)
    scores = ["flagged", "over", "new_over"]
    out = {"forecast_date": str(start)}

    out["scrambled"] = made_up.scramble(WORK, folder, start)
    before, after = (forecast.make(db, start, checks.builders(), f) for f in (WORK, folder))
    out["forecasts_moved"] = moved(before, after, own)
    before, after = (history.scores(db, start, f) for f in (WORK, folder))
    out["scores_moved"] = moved(before, after, scores)

    out["scrambled_with_fleets"] = made_up.scramble(WORK, folder, start, companies_filed_later=True)
    before, after = (forecast.make(db, start, checks.builders(), f, filed_only=True) for f in (WORK, folder))
    out["filed_forecasts_moved"] = moved(before, after, own)

    # The same test has to be able to fail, so this one scrambles six months from before the forecast date too.
    earlier = (pd.Timestamp(start) - pd.DateOffset(months=6)).date()
    out["scrambled_too_early"] = made_up.scramble(WORK, folder, earlier)
    after = forecast.make(db, start, checks.builders(), folder)
    before = forecast.make(db, start, checks.builders(), WORK)
    out["moved_when_the_past_is_scrambled"] = moved(before, after, own)
    shutil.rmtree(folder)
    fair_test.save("look_ahead", out)
    return out


if __name__ == "__main__":
    for k, v in run(connect()).items():
        print(k, v)
