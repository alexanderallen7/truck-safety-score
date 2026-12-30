"""Rebuild the score from the public inspection and violation files, and count why it differs from the published one.

The agency publishes its own scoring input next to the raw files, so every inspection can be looked up in both. Each
one that differs gets one reason. The reasons are then repaired in order, using the agency's version of only those
inspections, and the match is measured again after each.
"""
from datetime import date

from tss import answer_key, stage
from tss.raw import score_tables
from tss.stage import saved

AS_OF = date(2026, 11, 27)          # the agency's run covers everything recorded through November 26, 2026
TEXAS_FROM = date(2026, 8, 6)       # Texas violations stop reaching the score between this day and August 13
REASONS = {
    1: "The company has closed, or is held back from every public company file, so none of its inspections are public",
    2: "Texas violations since August 6, 2026 that never reached the score",
    3: "Violations found right after a crash",
    4: "Other violations in one file and not the other",
    5: "Inspections in one file and not the other, or under another company, level or date",
}


def what_counts(source):
    """The violations in each inspection that can move one of the five published measures."""
    return f"""
        select inspection_id, list(distinct line order by line) as found
        from (select inspection_id, category || ' ' || code || ' ' || weight ||
                     (case when oos and category not in ('unsafe_driving', 'controlled_substances') then ' oos' else '' end) as line
              from {source}_violations join {source}_inspections using (inspection_id)
              where (category = 'vehicle_maintenance' and level in (1, 2, 5, 6))
                 or (category in ('hours_of_service', 'driver_fitness', 'unsafe_driving', 'controlled_substances') and level in (1, 2, 3, 6)))
        group by inspection_id"""


def link(db):
    """Line up both sources by state, report number and day, and give each difference its reason."""
    stage.government(db, AS_OF)
    for t in ("inspections", "violations", "companies"):
        db.execute(f"create or replace temp table agency_{t} as select * from {t}")
    score_tables(db, AS_OF)
    for t in ("inspections", "violations"):
        db.execute(f"create or replace temp table raw_{t} as select * from {t}")
    db.execute("create or replace temp table companies as select * from agency_companies")
    db.execute(f"""
        create or replace temp table agency_key as
        select unique_id as agency_id, report_state as st, report_number as rn, strptime(insp_date, '%d-%b-%y')::date as day
        from {saved('sms_inspections')}
        qualify count(*) over (partition by st, rn, day) = 1;
        create or replace temp table raw_key as
        select inspection_id as raw_id, report_state as st, report_number as rn, strptime(insp_date, '%Y%m%d')::date as day
        from {saved('inspections')} semi join raw_inspections using (inspection_id)
        qualify count(*) over (partition by st, rn, day) = 1;
        create or replace temp table agency_sum as {what_counts('agency')};
        create or replace temp table raw_sum as {what_counts('raw')};
        create or replace temp table withheld as
        select distinct company from agency_inspections anti join raw_inspections using (company);
        create or replace temp table differs as
        with pairs as (
            select a.inspection_id as agency_id, r.inspection_id as raw_id, a.company as ac, r.company as rc,
                   a.level is distinct from r.level or a.company is distinct from r.company or a.placarded is distinct from r.placarded as moved,
                   r.after_crash, k.st, k.day
            from agency_inspections a
            left join agency_key k on k.agency_id = a.inspection_id
            left join raw_key rk on rk.st = k.st and rk.rn = k.rn and rk.day = k.day
            full join raw_inspections r on r.inspection_id = rk.raw_id
        )
        select agency_id, raw_id,
               case when raw_id is null and ac in (from withheld) then 1
                    when raw_id is null or agency_id is null or moved then 5
                    when s.found is not distinct from w.found then 0
                    when st = 'TX' and day >= date '{TEXAS_FROM}' then 2
                    when after_crash then 3
                    else 4 end as reason
        from pairs left join agency_sum s on s.inspection_id = agency_id left join raw_sum w on w.inspection_id = raw_id
    """)


def repaired(db, up_to):
    """The public files, with the agency's version of the inspections whose reason is up_to or lower."""
    db.execute(f"""
        create or replace temp table theirs as select agency_id from differs where reason between 1 and {up_to} and agency_id is not null;
        create or replace temp table ours as select raw_id from differs where (reason = 0 or reason > {up_to}) and raw_id is not null;
        create or replace temp table inspections as
        select 2 * inspection_id as inspection_id, company, day, level, placarded, tank from raw_inspections join ours on raw_id = inspection_id
        union all select 2 * inspection_id + 1, company, day, level, placarded, tank from agency_inspections join theirs on agency_id = inspection_id;
        create or replace temp table violations as
        select 2 * inspection_id as inspection_id, category, code, weight, oos from raw_violations join ours on raw_id = inspection_id
        union all select 2 * inspection_id + 1, category, code, weight, oos from agency_violations join theirs on agency_id = inspection_id
    """)


def run(db):
    """The match by category as the public files stand, then after each reason is repaired."""
    link(db)
    answer_key.published(db)
    rows = []
    for step in range(len(REASONS) + 1):
        repaired(db, step)
        r = answer_key.run(db)
        r["step"], r["repaired"] = step, REASONS.get(step, "None: the public files as they are")
        rows.append(r)
    counts = db.execute("select reason, count(*) as inspections from differs group by all order by reason").df()
    return rows, counts


if __name__ == "__main__":
    import pandas as pd

    db = stage.connect()
    rows, counts = run(db)
    print(counts.assign(why=counts.reason.map(REASONS)).to_string())
    print(pd.concat(rows).pivot(index="step", columns="category", values="rate").round(4).to_string())
    print(rows[0].to_string())
