-- Who the approved version flags. Guide p. 5 and FD p. 17 and 18. It runs after score/flags.sql.
create or replace temp table new_cutoffs (category varchar, bus double, hazmat double, everyone_else double);
insert into new_cutoffs values
    ('unsafe_driving',             50, 60, 65),
    ('crash',                      50, 60, 65),
    ('hours_of_service',           50, 60, 65),
    ('vehicle_maintenance',        65, 75, 80),
    ('vehicle_maintenance_driver', 65, 75, 80),
    ('driver_fitness',             75, 85, 90),
    ('hazardous_materials',        90, 90, 90);

create or replace temp table new_flags as
select p.category, p.company, p.measure, p.events, p.percentile,
       case when c.passenger then k.bus
            when h.company is not null then k.hazmat
            else k.everyone_else end           as cutoff,
       coalesce(p.percentile >= cutoff, false) as flagged
from new_percentiles p
join companies c using (company)
join new_cutoffs k using (category)
left join hazmat_companies h using (company);
