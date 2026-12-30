-- Who is flagged. SMS Methodology 3.21, p. 2-8 and 2-9.
create or replace temp table cutoffs (category varchar, bus double, hazmat double, everyone_else double);
insert into cutoffs values                      -- p. 2-8, table 2-2
    ('unsafe_driving',        50, 60, 65),
    ('crash',                 50, 60, 65),
    ('hours_of_service',      50, 60, 65),
    ('vehicle_maintenance',   65, 75, 80),
    ('controlled_substances', 65, 75, 80),
    ('driver_fitness',        65, 75, 80),
    ('hazardous_materials',   80, 80, 80);

-- p. 2-9, table 2-4: the hazmat cutoff is for companies with 2 or more inspections of placarded loads,
-- 1 or more of them in the last 12 months, making up at least 5% of their vehicle inspections.
create or replace temp table hazmat_companies as
select company
from dated_inspections
where level in (1, 2, 5, 6)
group by company
having count(*) filter (placarded) >= 2
   and count(*) filter (placarded and recent) >= 1
   and count(*) filter (placarded) >= 0.05 * count(*)
union
select company from companies where hazmat_permit;

create or replace temp table flags as
select p.category, p.company, p.measure, p.events, p.percentile,
       case when c.passenger then k.bus
            when h.company is not null then k.hazmat
            else k.everyone_else end         as cutoff,
       coalesce(p.percentile >= cutoff, false) as flagged
from percentiles p
join companies c using (company)
join cutoffs k using (category)
left join hazmat_companies h using (company);
