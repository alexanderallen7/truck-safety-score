"""The public inspection, violation and crash files, cut down once and then read as of any past date.

prepare(db)            writes the cut-down files to data/work
score_tables(db, ...)  the five tables the scoring rules read, as they stood on a date
later_crashes(db, ...) crash records after a date, refusing anything still held back

A record counts on a date only if the agency's system had it by then: mcmis_add_date for inspections and add_date
for crashes.
"""
from datetime import date

from tss.stage import INPUTS, ROOT, WORK, company_rules, connect, number, saved, stage_companies, work

HELD_BACK_FROM = date(2026, 10, 1)
FREEZE = ROOT / "docs" / "freeze.json"
FIRST_DAY = date(2023, 12, 29)      # the oldest day in the inspection file


def prepare(db, parts=("companies", "inspections", "violations", "trucks_seen", "crashes")):
    (WORK / "spill").mkdir(parents=True, exist_ok=True)
    make = {"companies": stage_companies, "inspections": prepare_inspections, "violations": prepare_violations,
            "trucks_seen": prepare_trucks_seen, "crashes": prepare_crashes}
    for name in parts:
        make[name](db)


def prepare_inspections(db):
    db.execute(f"""
        copy (
            select inspection_id, try_cast(dot_number as bigint) as company,
                   strptime(insp_date, '%Y%m%d')::date as day,
                   coalesce(try_strptime(left(mcmis_add_date, 8), '%Y%m%d')::date, strptime(insp_date, '%Y%m%d')::date) as known,
                   try_cast(insp_level_id as int) as level,
                   coalesce(hazmat_placard_req = 'Y', false) as placarded, cargo_tank is not null as tank,
                   coalesce(post_acc_ind = 'Y', false) as after_crash, coalesce(traffic_enf = 'Y', false) as traffic_stop,
                   coalesce(insp_facility = 'F', false) as at_station, report_state,
                   try_cast(insp_start_time as int) // 100 as hour,
                   {number('driver_oos_total')}::int as driver_oos, {number('vehicle_oos_total')}::int as vehicle_oos,
                   {number('driver_viol_total')}::int as driver_found, {number('vehicle_viol_total')}::int as vehicle_found
            from {saved('inspections')}
            where try_cast(dot_number as bigint) > 0
        ) to {work('inspections')} (format parquet, compression zstd)""")


def prepare_violations(db):
    db.execute(f"""
        create or replace temp table weights as select * from read_csv('{(INPUTS / "violation_weights.csv").as_posix()}', header = true,
            columns = {{category: varchar, plain_code: varchar, code: varchar, weight: int, violation_group: varchar, counts_from: date, description: varchar}});
        create or replace temp table groups as select * from read_csv('{(INPUTS / "approved_violation_groups.csv").as_posix()}', header = true, all_varchar = true)""")
    db.execute(f"""
        copy (
            with codes as (
                select distinct viol_code, regexp_replace(upper(viol_code), '[^A-Z0-9]', '', 'g') as plain
                from {saved('violations')}
            ), known as (
                select viol_code, plain, w.category, w.weight, w.counts_from, g.category as new_category, g.violation_group,
                       g.disqualifying = 'Y' as disqualifying
                from codes left join weights w on w.plain_code = plain left join groups g on g.plain_code = plain
            ), court as (           -- what became of the ticket, if it went to court
                select inspection_id, vioseqnum as seq_no,
                       bool_or(citation_code = '3') as dismissed, bool_or(citation_code = '2') as lesser,
                       min(strptime(left(change_date, 8), '%Y%m%d')::date) as court_day
                from {saved('citations')} group by all
            )
            select v.inspection_id, v.seq_no, k.plain as code, k.category, k.weight, k.counts_from, k.new_category, k.violation_group,
                   k.disqualifying, v.out_of_service_indicator = 'Y' as oos, v.insp_viol_unit as unit,
                   v.defect_verification_id as verification, court.dismissed, court.lesser, court.court_day
            from {saved('violations')} v join known k using (viol_code) left join court using (inspection_id, seq_no)
        ) to {work('violations')} (format parquet, compression zstd)""")


def prepare_trucks_seen(db):
    db.execute(f"""
        copy (
            select inspection_id, hash(upper(trim(insp_unit_vehicle_id_number))) as vin,
                   insp_unit_type_id as kind
            from {saved('units')}
            where insp_unit_number = '1' and length(trim(insp_unit_vehicle_id_number)) >= 11
        ) to {work('trucks_seen')} (format parquet, compression zstd)""")


def prepare_crashes(db):
    """Crash records, with the held-back months in a file of their own."""
    slim = f"""
        select c.crash_id, try_cast(c.dot_number as bigint) as company,
               strptime(c.report_date, '%Y%m%d')::date as day,
               coalesce(try_strptime(left(c.add_date, 8), '%Y%m%d')::date, strptime(c.report_date, '%Y%m%d')::date) as known,
               {number('c.fatalities')} + {number('c.injuries')} > 0 as hurt, {number('c.fatalities')} > 0 as death,
               coalesce(c.tow_away = 'Y', false) as tow, coalesce(c.hazmat_released = 'Y', false) as spill,
               coalesce(s.not_preventable = 'true', false) as not_preventable, c.report_state
        from {saved('crashes')} c
        left join (select distinct report_state, report_number, report_seq_no, dot_number, not_preventable
                   from {saved('sms_crashes')} where not_preventable = 'true') s
          on s.report_state = c.report_state and s.report_number = c.report_number
         and s.report_seq_no = c.report_seq_no and s.dot_number = c.dot_number
        where try_cast(c.dot_number as bigint) > 0 and c.report_date >= '20180101'"""
    db.execute(f"copy (select * from ({slim}) where day < date '{HELD_BACK_FROM}') to {work('crashes')} (format parquet, compression zstd)")
    db.execute(f"copy (select * from ({slim}) where day >= date '{HELD_BACK_FROM}') to {work('crashes_held_back')} (format parquet, compression zstd)")


def folder_file(folder, name):
    return f"'{(folder / (name + '.parquet')).as_posix()}'"


def before_crash(category):
    """The score leaves out violations a crash caused, and the public file doesn't say which those are. In the agency's
    own input, 73% of vehicle violations found right after a crash are left out and 90% or more of driver ones stay."""
    return f"not (after_crash and {category} in ('vehicle_maintenance', 'vehicle_maintenance_driver', 'hazardous_materials'))"


def score_tables(db, as_of, folder=WORK, extra=""):
    """What the agency's system held on a date, in the shape the scoring rules read."""
    f = lambda name: folder_file(folder, name)
    db.execute(f"""
        create or replace temp table run as select date '{as_of}' - 1 as as_of;
        create or replace temp table inspections as
        select inspection_id, company, day, level, placarded, tank, after_crash
        from {f('inspections')}
        where day < date '{as_of}' and known < date '{as_of}' and day >= date '{as_of}' - interval 24 month;
        create or replace temp table counted as             -- methodology p. 2-3 and footnote 8
        select v.*, coalesce(lesser and court_day < date '{as_of}', false) as reduced
        from {f('violations')} v join inspections using (inspection_id)
        where not coalesce(dismissed and court_day < date '{as_of}', false);
        create or replace temp table violations as
        select inspection_id, v.category, code, case when reduced then 1 else weight end as weight, oos and not reduced as oos
        from counted v join inspections using (inspection_id)
        where v.category is not null and (counts_from is null or counts_from < date '{as_of}') and {before_crash('v.category')};
        create or replace temp table new_violations as
        select inspection_id, new_category as category, violation_group, oos and not reduced as oos, disqualifying
        from counted join inspections using (inspection_id)
        where new_category is not null and {before_crash('new_category')};
        create or replace temp table crashes as
        select company, day, hurt, spill, not_preventable
        from {f('crashes')} where day < date '{as_of}' and known < date '{as_of}' and day >= date '{as_of}' - interval 24 month;
        create or replace temp table companies as
        select company, trucks as trucks_now, null::double as trucks_6, null::double as trucks_18,
               case when miles > 0 and miles_year >= year(date '{as_of}') - 2 then miles end as miles,
               us_based, operation in ('A', 'B') as interstate_or_hazmat, false as hazmat_permit, {company_rules()}
        from {f('companies')}
    """)
    if extra:
        db.execute(extra)


def later_crashes(db, start, end, folder=WORK):
    """Crash records from start up to, not including, end."""
    if end > HELD_BACK_FROM and not FREEZE.exists():
        raise PermissionError("Crashes from October 1, 2026 on are held back until docs/freeze.json exists")
    files = f"[{folder_file(folder, 'crashes')}" + (f", {folder_file(folder, 'crashes_held_back')}" if end > HELD_BACK_FROM else "") + "]"
    return db.execute(f"""select * from read_parquet({files}) where day >= date '{start}' and day < date '{end}'""")


if __name__ == "__main__":
    prepare(connect())
