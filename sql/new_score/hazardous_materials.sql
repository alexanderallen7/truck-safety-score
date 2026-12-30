-- Hazardous Materials, approved version. Cargo tank companies, with tanks in at least half of these
-- inspections, are ranked apart from the rest (FD p. 21).
create or replace temp table new_measured_hazardous_materials as
with totals as (
    select company,
           sum(coalesce(points, 0) * time_weight) / sum(time_weight)    as measure,
           count(*)                                                     as events,
           count(points)                                                as with_violation,
           coalesce(bool_or(recent) filter (points is not null), false) as any_recent,
           avg(case when tank then 1.0 else 0 end)                      as tank_share
    from dated_inspections
    left join (select * from new_points where category = 'hazardous_materials') using (inspection_id)
    where level in (1, 2, 5, 6) and placarded
    group by all
)
select company, measure, events, case when tank_share >= 0.5 then 1 else 2 end as segment,
       case when events >= 101 then 5 when events >= 41 then 4 when events >= 16 then 3 when events >= 11 then 2 else 1 end as step,
       events >= 5 and with_violation >= 1              as ranked,
       with_violation >= 5 and events >= 5 and any_recent as kept,   -- Guide p. 7: a violation in the last 12 months
       false                                             as sent_to_100
from totals;
