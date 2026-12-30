"""Choose the settings of each method on the earlier period only, and write down everything tried.

Forecast date December 1, 2024, crashes from then to November 2025, five folds with companies kept whole. A change
is kept only if it raises the share of later crashes picked and the 95% range of the gain stays above zero.

    python -m tss.tune
"""
import json
import sys
import time

import numpy as np
import pandas as pd

from tss import fair_test, history, models
from tss.contest import DRAWS, interval
from tss.stage import ROOT, WORK, connect

START, END = fair_test.DATES["earlier"]


def load(db=None):
    path = WORK / "snap_earlier.parquet"
    if not path.exists():
        db = db or connect()
        f = history.snapshot(db, START)
        fair_test.outcomes_for(db, f, START, END).to_parquet(path)
    f = pd.read_parquet(path)
    return fair_test.main_group(f).reset_index(drop=True)


def out_of_fold(build, x, y, fold):
    p = np.empty(len(x))
    for k in range(models.FOLDS):
        held = fold == k
        p[held] = build().fit(x[~held].reset_index(drop=True), y[~held]).predict(x[held].reset_index(drop=True))
    return p


class Tuning:
    def __init__(self):
        self.f = load()
        self.x, self.y = models.table(self.f), self.f.later.to_numpy(float)
        self.fold = models.folds(self.f.company)
        self.rows, self.best = [], {}

    def attempt(self, method, what, build, against="kept"):
        """Score one version of a method against the version kept so far."""
        t = time.time()
        p = out_of_fold(build, self.x, self.y, self.fold)
        now = self.best.get(method)
        f = self.f.assign(new=p, old=now["p"] if now else p)
        c, _ = fair_test.contest(f, {"new": "new", "old": "old"})
        share, row = c.share("new"), {"method": method, "tried": what}
        if now is None:
            row.update(share=share, gain=None, low=None, high=None, kept=True)
        else:
            d = c.draws(["new", "old"], DRAWS)
            low, high = interval(d[:, 0] - d[:, 1])
            row.update(share=share, gain=share - c.share("old"), low=low, high=high, kept=low > 0)
        if row["kept"]:
            self.best[method] = {"p": p, "what": what, "build": build}
        row["seconds"] = round(time.time() - t, 1)
        self.rows.append(row)
        gain = "" if now is None else f"gain {row['gain'] * 100:+.2f} ({row['low'] * 100:+.2f} to {row['high'] * 100:+.2f})"
        print(f"{method:12} {what:60} {share:.2%} {gain} {'KEPT' if row['kept'] else ''} {row['seconds']}s", flush=True)
        return row["kept"]


def simple_rules(t):
    M = models.SimpleRule
    t.attempt("simple rule", "two years of crashes, k = 20", lambda: M(20))
    k = 20
    for other in (5, 10, 40, 80):
        if t.attempt("simple rule", f"k = {other}", lambda other=other: M(other)):
            k = other
    crashes = "crashes_2"
    for name, what in (("crashes_1", "one year of crashes"), ("crashes_5", "five years of crashes"),
                       ("crashes_recent", "five years, with a crash counting half as much each year back")):
        if t.attempt("simple rule", what, lambda name=name: M(k, name)):
            crashes = name
    return k, crashes


def trees(t):
    columns = models.base_columns(t.x)
    settings = {}
    T = lambda cols, **s: (lambda: models.Trees(cols, **{**settings, **s}))
    t.attempt("trees", "the settings from the rough test", T(columns))
    for names, what in (
        (["crashes_5", "crashes_5_per_truck", "crashes_older_per_truck"], "add crashes three to five years back"),
        (["crashes_recent_per_truck"], "add crashes with recent ones counted more"),
        (["trucks_seen", "trucks_seen_per_truck"], "add the number of different trucks seen at inspections"),
        (["inspections_recent_per_truck", "inspections_90_share"], "add how inspections changed lately"),
        (["after_crash_per_truck"], "add inspections done after a crash"),
        (["miles_per_truck"], "add reported miles per truck"),
    ):
        if t.attempt("trees", what, T(columns + names)):
            columns = columns + names
    for change, what in (
        (dict(learning_rate=0.03, rounds=470), "smaller steps, more of them"),
        (dict(num_leaves=15), "15 leaves"), (dict(num_leaves=63), "63 leaves"),
        (dict(min_data_in_leaf=1000), "at least 1,000 companies in a leaf"),
        (dict(min_data_in_leaf=100), "at least 100 companies in a leaf"),
        (dict(rounds=120), "120 rounds"), (dict(rounds=350), "350 rounds"),
        (dict(lambda_l2=50.0), "a penalty on large steps"),
    ):
        if t.attempt("trees", what, T(columns, **change)):
            settings.update(change)
    return columns, settings


def glms(t, k, crashes):
    G = models.GLM
    keep = dict(k=k, crashes=crashes)
    t.attempt("GLM", "Poisson, fourteen banded factors", lambda: G(**keep))
    for change, what in (
        (dict(spread=0.5), "negative binomial, spread 0.5"), (dict(spread=1.0), "negative binomial, spread 1.0"),
        (dict(k=5), "past crashes pulled in with k = 5"), (dict(k=50), "past crashes pulled in with k = 50"),
        (dict(crashes="crashes_recent"), "past crashes with recent ones counted more"),
        (dict(crashes="crashes_5"), "five years of past crashes"),
    ):
        if {**keep, **change} == keep:
            continue
        if t.attempt("GLM", what, lambda change=change: G(**{**keep, **change})):
            keep.update(change)
    return keep


def write(rows, chosen):
    lines = ["# Everything tried", "",
             "All of this used the earlier period only: a forecast date of December 1, 2024 and crashes from then to",
             "November 2025, with companies kept whole across five folds. The number is the share of later crashes at the",
             "companies picked. A change was kept only if the 95% range of its gain stayed above zero, and each one was",
             "compared with the best version of the same method so far.", "",
             "| Method | What was tried | Share picked | Gain, points (95% range) | Kept |", "|---|---|---|---|---|"]
    for r in rows:
        gain = "starting point" if r["gain"] is None else f"{r['gain'] * 100:+.2f} ({r['low'] * 100:+.2f} to {r['high'] * 100:+.2f})"
        lines.append(f"| {r['method']} | {r['tried']} | {r['share']:.1%} | {gain} | {'yes' if r['kept'] else 'no'} |")
    lines += ["", "What was chosen is in `src/tss/chosen.json`.", "",
              "The same list was run a second time after the main test, once two sums were rounded, and it kept a different input for",
              "the trees. Those settings weren't used. [That run](tried_again.md) has its own page, and entry 16 of the plan says why."]
    (ROOT / "docs" / "tried.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "src" / "tss" / "chosen.json").write_text(json.dumps(chosen, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    t = Tuning()
    print(f"{len(t.f):,} companies, {t.f.trucks.sum():,.0f} trucks, {t.y.sum():,.0f} crash records", flush=True)
    k, crashes = simple_rules(t)
    glm = glms(t, k, crashes)
    columns, settings = trees(t)
    write(t.rows, {"simple": {"k": k, "crashes": crashes}, "glm": glm,
                   "trees": {"added": [c for c in columns if c in models.TRIED_LATER], **settings}})
    fair_test.save("tried", t.rows)


if __name__ == "__main__":
    sys.exit(main())
