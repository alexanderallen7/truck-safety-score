"""A small invented world with the same files and columns as the real one, for tests and for GitHub.

Each made-up company has a hidden risk. Crashes and violations both follow from it, so a method that reads the
records well should find it.
"""
from datetime import date

import numpy as np
import pandas as pd

from tss.stage import CARGO, INPUTS, KINDS

START, END = date(2018, 1, 1), date(2026, 12, 28)
INSPECTIONS_START = date(2023, 12, 29)


def days(rng, n, first, last):
    return np.datetime64(first) + rng.integers(0, (last - first).days, n).astype("timedelta64[D]")


def save(frame, path):
    for c in frame.columns:
        if frame[c].dtype.kind == "M":
            frame[c] = frame[c].dt.date
    frame.to_parquet(path)


def world(folder, companies=3000, seed=1):
    rng = np.random.default_rng(seed)
    folder.mkdir(parents=True, exist_ok=True)
    n = companies
    ids = np.arange(1, n + 1) * 7
    trucks = np.minimum(np.ceil(rng.lognormal(1.6, 1.5, n)), 3000)
    risk = rng.gamma(2.5, 1 / 2.5, n)
    combination = rng.random(n) < 0.6

    c = pd.DataFrame({
        "company": ids, "operation": rng.choice(["A", "A", "A", "B", "C"], n), "status": "A", "trucks": trucks,
        "drivers": np.ceil(trucks * rng.uniform(0.8, 1.5, n)), "cdl_drivers": np.ceil(trucks * rng.uniform(0.5, 1, n)),
        "filed": days(rng, n, date(2022, 1, 1), END), "added": days(rng, n, date(1990, 1, 1), date(2024, 6, 1)),
        "miles": trucks * rng.uniform(10_000, 150_000, n), "miles_year": rng.choice([2023, 2024, 2025], n),
        "us_based": rng.random(n) < 0.95, "state": rng.choice(["TX", "CA", "OH", "TN"], n),
        "hazmat_registered": rng.random(n) < 0.1,
        "classdef": rng.choice(["AUTHORIZED FOR HIRE", "PRIVATE PROPERTY"], n), "has_authority": True,
        "drivers_far": trucks, "drivers_near": 1.0,
    })
    for kind in KINDS:
        c[kind] = 0.0
    c["tractors"], c["straight"] = np.where(combination, trucks, 0), np.where(combination, 0, trucks)
    c["trailers"] = c.tractors * 2
    for cargo in CARGO:
        c[f"crgo_{cargo}"] = rng.random(n) < 0.1
    save(c, folder / "companies.parquet")

    years = (END - INSPECTIONS_START).days / 365.25
    who = np.repeat(np.arange(n), rng.poisson(np.minimum(trucks, 400) * 0.5 * years + 0.5))
    m = len(who)
    day = days(rng, m, INSPECTIONS_START, END)
    level = rng.choice([1, 2, 3, 3], m)
    i = pd.DataFrame({
        "inspection_id": np.arange(1, m + 1), "company": ids[who], "day": day,
        "known": day + rng.integers(1, 6, m).astype("timedelta64[D]"), "level": level,
        "placarded": rng.random(m) < 0.03, "tank": rng.random(m) < 0.01, "after_crash": rng.random(m) < 0.01,
        "traffic_stop": rng.random(m) < 0.2, "at_station": rng.random(m) < 0.5,
        "report_state": rng.choice(["TX", "CA", "OH", "TN"], m), "hour": rng.integers(0, 24, m),
        "driver_oos": (rng.random(m) < 0.05 * risk[who]).astype(int), "vehicle_oos": (rng.random(m) < 0.15 * risk[who]).astype(int),
        "driver_found": rng.poisson(0.4 * risk[who]), "vehicle_found": rng.poisson(1.2 * risk[who]),
    })
    save(i, folder / "inspections.parquet")

    weights = pd.read_csv(INPUTS / "violation_weights.csv")
    groups = pd.read_csv(INPUTS / "approved_violation_groups.csv").set_index("plain_code")
    weights = weights[weights.counts_from.isna()].groupby("category").head(12)
    which = np.repeat(np.arange(m), rng.poisson(0.9 * risk[who]))
    pick = weights.iloc[rng.integers(0, len(weights), len(which))]
    new = groups.loc[pick.plain_code]
    pd.DataFrame({
        "inspection_id": i.inspection_id.to_numpy()[which], "seq_no": 1, "code": pick.plain_code.to_numpy(),
        "category": pick.category.to_numpy(), "weight": pick.weight.to_numpy(), "counts_from": pd.Series([pd.NaT] * len(which)),
        "new_category": new.category.to_numpy(), "violation_group": new.violation_group.to_numpy(),
        "disqualifying": (new.disqualifying == "Y").to_numpy(), "oos": rng.random(len(which)) < 0.15,
        "unit": "D", "verification": "3", "dismissed": rng.random(len(which)) < 0.01, "lesser": rng.random(len(which)) < 0.01,
        "court_day": (pd.to_datetime(i.day.to_numpy()[which]) + pd.Timedelta(days=90)).date,
    }).to_parquet(folder / "violations.parquet")

    pd.DataFrame({"inspection_id": i.inspection_id, "vin": (ids[who] * 10_000 + rng.integers(0, trucks[who])).astype("uint64"),
                  "kind": "11"}).to_parquet(folder / "trucks_seen.parquet")

    years = (END - START).days / 365.25
    who = np.repeat(np.arange(n), rng.poisson(trucks * risk * 0.03 * years))
    m = len(who)
    day = days(rng, m, START, END)
    x = pd.DataFrame({
        "crash_id": np.arange(1, m + 1), "company": ids[who], "day": day,
        "known": day + rng.integers(2, 90, m).astype("timedelta64[D]"), "hurt": rng.random(m) < 0.37,
        "death": rng.random(m) < 0.02, "tow": True, "spill": rng.random(m) < 0.005,
        "not_preventable": rng.random(m) < 0.05, "report_state": rng.choice(["TX", "CA", "OH", "TN"], m),
    })
    late = x.day >= np.datetime64("2026-10-01")
    save(x[~late].copy(), folder / "crashes.parquet")
    save(x[late].copy(), folder / "crashes_held_back.parquet")
    return pd.DataFrame({"company": ids, "trucks": trucks, "risk": risk})


def scramble(source, target, as_of, seed=2, companies_filed_later=False):
    """Copy a set of cut-down files with everything dated or recorded on or after as_of replaced by nonsense."""
    import duckdb
    target.mkdir(parents=True, exist_ok=True)
    db = duckdb.connect()
    db.execute("set memory_limit = '2GB'; set threads = 4; set preserve_insertion_order = false")
    db.execute(f"select setseed({1 / (seed + 1)})")
    file = lambda folder, name: f"'{(folder / (name + '.parquet')).as_posix()}'"
    late = f"(day >= date '{as_of}' or known >= date '{as_of}')"
    count = db.execute(f"select max(company) from {file(source, 'companies')}").fetchone()[0]
    changed = {}

    # Later inspections and crashes move to other companies, double up, and change what they found.
    for name, columns in {
        "inspections": """driver_oos: (random() * 3)::int, vehicle_oos: (random() * 3)::int, driver_found: (random() * 9)::int,
                          vehicle_found: (random() * 9)::int, level: 1 + (random() * 5)::int, placarded: random() < 0.5""",
        "crashes": "hurt: random() < 0.5, spill: random() < 0.5, not_preventable: random() < 0.5",
        "crashes_held_back": "hurt: random() < 0.5, spill: random() < 0.5, not_preventable: random() < 0.5",
    }.items():
        replaced = ", ".join(f"case when {late} then {v} else {k} end as {k}"
                             for k, v in (part.split(": ", 1) for part in split_top(columns)))
        changed[name] = db.execute(f"select count(*) from {file(source, name)} where {late}").fetchone()[0]
        db.execute(f"""copy (
            select * replace (case when {late} then 1 + (random() * {count})::bigint else company end as company, {replaced})
            from (select * from {file(source, name)}
                  union all select * from {file(source, name)} where {late} and random() < 0.5)
        ) to {file(target, name)} (format parquet, compression zstd)""")
    db.execute(f"create temp table late_inspections as select inspection_id from {file(source, 'inspections')} where {late}")
    db.execute(f"""copy (
        select v.* replace (case when l.inspection_id is null then v.weight else (random() * 10)::int end as weight,
                            case when l.inspection_id is null then v.oos else random() < 0.5 end as oos,
                            case when court_day >= date '{as_of}' then random() < 0.5 else dismissed end as dismissed,
                            case when court_day >= date '{as_of}' then random() < 0.5 else lesser end as lesser)
        from {file(source, 'violations')} v left join late_inspections l using (inspection_id)
    ) to {file(target, 'violations')} (format parquet, compression zstd)""")
    db.execute(f"""copy (
        select t.* replace (case when l.inspection_id is null then t.vin else (random() * 1e15)::ubigint end as vin)
        from {file(source, 'trucks_seen')} t left join late_inspections l using (inspection_id)
    ) to {file(target, 'trucks_seen')} (format parquet, compression zstd)""")
    if companies_filed_later:
        changed["companies"] = db.execute(f"select count(*) from {file(source, 'companies')} where filed >= date '{as_of}'").fetchone()[0]
        db.execute(f"""copy (
            select * replace (
                case when filed >= date '{as_of}' then 1 + (random() * 500)::int else trucks end as trucks,
                case when filed >= date '{as_of}' then (random() * 500)::int else drivers end as drivers,
                case when filed >= date '{as_of}' then (random() * 500)::int else tractors end as tractors,
                case when filed >= date '{as_of}' then random() * 1e7 else miles end as miles)
            from {file(source, 'companies')}
        ) to {file(target, 'companies')} (format parquet, compression zstd)""")
    else:
        db.execute(f"copy (from {file(source, 'companies')}) to {file(target, 'companies')} (format parquet, compression zstd)")
    db.close()
    return changed


def split_top(text):
    """Split on commas that aren't inside brackets."""
    out, depth, part = [], 0, ""
    for ch in text:
        depth += (ch == "(") - (ch == ")")
        if ch == "," and depth == 0:
            out.append(" ".join(part.split()))
            part = ""
        else:
            part += ch
    return out + [" ".join(part.split())]
