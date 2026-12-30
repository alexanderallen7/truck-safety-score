-- Driver Fitness, approved version. Straight and combination fleets are ranked apart (Guide p. 9).
create or replace temp table new_measured_driver_fitness as
with totals as (
    select company,
           sum(coalesce(points, 0) * time_weight) / sum(time_weight)    as measure,
           count(*)                                                     as events,
           count(points)                                                as with_violation,
           coalesce(bool_or(recent) filter (points is not null), false) as any_recent
    from dated_inspections
    left join (select * from new_points where category = 'driver_fitness') using (inspection_id)
    where level in (1, 2, 3, 6)
    group by all
)
select company, measure, events, case when combination then 1 else 2 end as segment,
       case when events >= 501 then 5 when events >= 101 then 4 when events >= 21 then 3 when events >= 11 then 2 else 1 end as step,
       events >= 5 and with_violation >= 1              as ranked,
       with_violation >= 5 and events >= 5 and any_recent as kept,   -- Guide p. 7: a violation in the last 12 months
       false                                             as sent_to_100
from totals join new_exposure using (company);
