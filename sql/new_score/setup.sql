-- What the approved version changes for every category. It runs after score/setup.sql.

-- FD p. 20, Guide p. 8: the use factor reaches companies up to 250,000 miles a truck.
create or replace temp table new_exposure as
select company, combination, average_trucks,
       average_trucks * use_factor(combination, miles / nullif(average_trucks, 0), 250000) as weighted_trucks
from exposure join companies using (company, combination);

-- Guide p. 3: violations are put into groups, and a group counts once per inspection.
-- Guide p. 4: it weighs 2 if any of them put the truck or driver out of service, or in Unsafe Driving if any
-- of them can disqualify the driver. Otherwise it weighs 1. There is no cap.
create or replace temp table new_points as
select inspection_id, category, sum(weight) as points
from (
    select inspection_id, category, violation_group,
           case when category = 'unsafe_driving' then case when bool_or(disqualifying) then 2 else 1 end
                else case when bool_or(oos) then 2 else 1 end end as weight
    from new_violations
    group by inspection_id, category, violation_group
)
group by inspection_id, category;
