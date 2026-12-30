-- What a model may know about a company on a forecast date. One row per company in the test.
-- look has one row: as_of (the forecast date) and since (how far back the inspection history goes).
-- src_* are views on the cut-down files.

create or replace temp table seen as                     -- only what had been recorded by the forecast date
select i.*, l.as_of - i.day as days_ago
from src_inspections i, look l
where i.day < l.as_of and i.known < l.as_of and i.day >= l.since;

create or replace temp table field as                    -- plan section 4
select c.*
from src_companies c
where c.operation = 'A' and c.trucks >= 1
  and c.company in (select company from src_inspections i, look l
                    where i.day < l.as_of and i.known < l.as_of and i.day >= l.as_of - 365);

create or replace temp table inspection_facts as
select company,
       count(*)                                           as inspections,
       round(sum(exp(-days_ago * ln(2) / 120)), 6)        as inspections_recent,   -- rounded so the order of adding can't matter
       count(*) filter (days_ago <= 90)                   as inspections_90,
       count(*) filter (level = 1)                        as level_1,
       count(*) filter (level = 2)                        as level_2,
       count(*) filter (level = 3)                        as level_3,
       count(*) filter (level in (1, 2, 5, 6))            as vehicle_inspections,
       count(*) filter (level in (1, 2, 3, 6))            as driver_inspections,
       count(*) filter (at_station)                       as at_station,
       count(*) filter (traffic_stop)                     as traffic_stops,
       count(*) filter (placarded)                        as placarded_inspections,
       count(*) filter (after_crash)                      as after_crash,
       count(*) filter (hour >= 20 or hour < 5)           as at_night,
       count(distinct report_state)                       as states_seen,
       count(*) filter (driver_oos > 0)                   as driver_oos_inspections,
       count(*) filter (vehicle_oos > 0)                  as vehicle_oos_inspections,
       count(*) filter (driver_found = 0 and vehicle_found = 0) as clean_inspections,
       sum(driver_found)                                  as driver_violations,
       sum(vehicle_found)                                 as vehicle_violations
from seen group by company;

create or replace temp table violation_facts as          -- points use the agency's own weights
select company,
       sum(points) filter (category = 'unsafe_driving')        as points_unsafe_driving,
       sum(points) filter (category = 'hours_of_service')      as points_hours_of_service,
       sum(points) filter (category = 'vehicle_maintenance')   as points_vehicle_maintenance,
       sum(points) filter (category = 'driver_fitness')        as points_driver_fitness,
       sum(points) filter (category = 'controlled_substances') as points_controlled_substances,
       sum(points) filter (category = 'hazardous_materials')   as points_hazardous_materials,
       count(*) filter (category = 'unsafe_driving')           as with_unsafe_driving,
       count(*) filter (category = 'hours_of_service')         as with_hours_of_service,
       count(*) filter (category = 'vehicle_maintenance')      as with_vehicle_maintenance,
       count(*) filter (category = 'driver_fitness')           as with_driver_fitness,
       count(*) filter (category = 'controlled_substances')    as with_controlled_substances
from (
    select company, inspection_id, category, least(sum(weight), 30) as points
    from (
        select s.company, v.inspection_id, v.category, v.code, max(v.weight) as weight
        from src_violations v join seen s using (inspection_id)
        where v.category is not null
        group by all
    ) group by all
) group by company;

create or replace temp table truck_facts as
select s.company, count(distinct t.vin) as trucks_seen
from src_trucks_seen t join seen s using (inspection_id)
group by s.company;

create or replace temp table crash_facts as              -- the crash file goes back further than the inspections
select company,
       count(*) filter (days_ago <= 365)                               as crashes_1,
       count(*) filter (days_ago > 365 and days_ago <= 730)            as crashes_2,
       count(*) filter (days_ago > 730 and days_ago <= 1095)           as crashes_3,
       count(*) filter (days_ago > 1095 and days_ago <= 1826)          as crashes_4_5,
       count(*) filter (days_ago <= 730 and hurt)                      as crashes_hurt,
       count(*) filter (days_ago <= 730 and not_preventable)           as crashes_not_preventable,
       round(sum(exp(-days_ago * ln(2) / 365)), 6)                     as crashes_recent
from (select c.*, l.as_of - c.day as days_ago from src_crashes c, look l
      where c.day < l.as_of and c.known < l.as_of and c.day >= l.as_of - 1826)
group by company;

create or replace temp table features as
select f.*, (l.as_of - f.added) / 365.25 as age, coalesce(f.filed < l.as_of, false) as filed_before,
       i.* exclude (company), v.* exclude (company), t.trucks_seen, c.* exclude (company)
from field f cross join look l
left join inspection_facts i using (company)
left join violation_facts v using (company)
left join truck_facts t using (company)
left join crash_facts c using (company)
order by f.company;
