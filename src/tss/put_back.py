"""Put back the companies the public inspection file leaves out.

The inspection file has no rows for a company once it closes, and none for some hazmat haulers that are missing from
the public company file as well. Their crash records are still public. The agency's own scoring input has both kinds
of company, from November 27, 2024 on, so this adds them to a second copy of the cut-down files for check 5.

What the scoring input doesn't say is left at zero or at its usual value: the time of day, whether it was a traffic
stop or a weigh station, and the day the record arrived, which is set to four days after the inspection.
"""
from tss import stage
from tss.stage import CARGO, INPUTS, WORK, saved, work

FOLDER = WORK / "put_back"
ADD = 10_000_000_000          # keeps the agency's inspection numbers apart from the public ones
ARRIVES = 4                   # days, the usual gap between an inspection and its record


def build(db, folder=FOLDER):
    folder.mkdir(parents=True, exist_ok=True)
    to = lambda name: f"'{(folder / (name + '.parquet')).as_posix()}' (format parquet, compression zstd)"
    day = "strptime(insp_date, '%d-%b-%y')::date"
    db.execute(f"""
        create or replace temp table add_inspections as
        select unique_id + {ADD} as inspection_id, try_cast(dot_number as bigint) as company, {day} as day, {day} + {ARRIVES} as known,
               try_cast(insp_level_id as int) as level, coalesce(hazmat_placard_req = 'true', false) as placarded, false as tank,
               false as after_crash, false as traffic_stop, false as at_station, report_state, 12 as hour,
               coalesce(try_cast(driver_oos_total as int), 0) as driver_oos, coalesce(try_cast(vehicle_oos_total as int), 0) as vehicle_oos,
               coalesce(try_cast(unsafe_viol as int), 0) + coalesce(try_cast(fatigued_viol as int), 0) + coalesce(try_cast(dr_fitness_viol as int), 0)
                 + coalesce(try_cast(subt_alcohol_viol as int), 0) as driver_found,
               coalesce(try_cast(vh_maint_viol as int), 0) + coalesce(try_cast(hm_viol as int), 0) as vehicle_found,
               vin, unit_type_desc
        from {saved('sms_inspections')}
        where try_cast(dot_number as bigint) not in (select distinct company from {work('inspections')});
        create or replace temp table add_companies as
        select distinct company from add_inspections""")
    db.execute(f"""
        copy (select * from {work('inspections')}
              union all by name select * exclude (vin, unit_type_desc) from add_inspections) to {to('inspections')};
        copy (select * from {work('trucks_seen')}
              union all by name select inspection_id, hash(upper(trim(vin))) as vin, null as kind from add_inspections where length(trim(vin)) >= 11) to {to('trucks_seen')};
        copy (select * from {work('crashes')}) to {to('crashes')};
        copy (
            with w as (select * from read_csv('{(INPUTS / "violation_weights.csv").as_posix()}', header = true, all_varchar = true)),
                 g as (select * from read_csv('{(INPUTS / "approved_violation_groups.csv").as_posix()}', header = true, all_varchar = true)),
                 v as (select *, regexp_replace(upper(viol_code), '[^A-Z0-9]', '', 'g') as plain from {saved('sms_violations')}
                       where unique_id + {ADD} in (select inspection_id from add_inspections))
            select * from {work('violations')}
            union all by name
            select v.unique_id + {ADD} as inspection_id, row_number() over () as seq_no, plain as code, w.category, v.severity_weight::int as weight,
                   w.counts_from::date as counts_from, g.category as new_category, g.violation_group, g.disqualifying = 'Y' as disqualifying,
                   v.oos_weight::int > 0 as oos, v.viol_unit as unit
            from v left join w on w.plain_code = plain left join g on g.plain_code = plain
        ) to {to('violations')};
    """)
    # Closed companies are in the public company file. The others get what the scoring input says, with their mix of
    # tractors and straight trucks taken from their inspections.
    db.execute(f"""
        copy (
            with s as (
                select try_cast(dot_number as bigint) as company, carrier_operation as operation, try_cast(nbr_power_unit as double) as trucks,
                       try_cast(driver_total as double) as drivers, try_strptime(mcs150_date, '%d-%b-%y')::date as filed,
                       try_strptime(add_date, '%d-%b-%y')::date as added, try_cast(recent_mileage as double) as miles,
                       try_cast(recent_mileage_year as int) as miles_year, phy_country = 'US' as us_based, phy_state as state,
                       hm_flag = 'true' as hazmat_registered,
                       case when authorized_for_hire = 'true' then 'AUTHORIZED FOR HIRE' else 'PRIVATE PROPERTY' end as classdef
                from {saved('sms_companies')} semi join add_companies on company = try_cast(dot_number as bigint)
            ), mix as (
                select company, avg((unit_type_desc = 'TRUCK TRACTOR')::int) as tractor_share from add_inspections group by all
            )
            select * from {work('companies')} where company not in (select company from s)
            union all by name
            select s.company, s.operation, 'put back' as status, coalesce(s.trucks, c.trucks, 0) as trucks, coalesce(s.drivers, c.drivers, 0) as drivers,
                   coalesce(c.cdl_drivers, s.drivers, 0) as cdl_drivers, s.filed, s.added, s.miles, s.miles_year, s.us_based, s.state,
                   s.hazmat_registered, coalesce(c.classdef, s.classdef) as classdef, coalesce(c.has_authority, false) as has_authority,
                   coalesce(c.drivers_far, s.drivers, 0) as drivers_far, coalesce(c.drivers_near, 0) as drivers_near,
                   coalesce(c.tractors, s.trucks * tractor_share, 0) as tractors, coalesce(c.coaches, 0) as coaches,
                   coalesce(c.straight, s.trucks * (1 - tractor_share), 0) as straight, coalesce(c.seats_9_15, 0) as seats_9_15,
                   coalesce(c.seats_16, 0) as seats_16, coalesce(c.other, 0) as other, coalesce(c.trailers, s.trucks, 0) as trailers,
                   {", ".join(f"coalesce(c.crgo_{x}, false) as crgo_{x}" for x in CARGO)}
            from s left join {work('companies')} c using (company) left join mix using (company)
        ) to {to('companies')}""")
    return dict(zip(("companies", "in_the_public_company_file", "inspections"), db.execute(f"""
        select (select count(*) from add_companies), (select count(*) from add_companies semi join {work('companies')} using (company)),
               (select count(*) from add_inspections)""").fetchone()))


if __name__ == "__main__":
    print(build(stage.connect()))
