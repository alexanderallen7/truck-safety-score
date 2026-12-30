-- Hazardous Materials. SMS Methodology 3.21, p. 3-19 to 3-22.
create or replace temp table measured_hazardous_materials as
with relevant as (                  -- p. 3-20: vehicle inspections with a load that needs placards
    select inspection_id, company, day, time_weight, recent
    from dated_inspections where level in (1, 2, 5, 6) and placarded
), once as (                        -- p. 3-20: a violation counts once per inspection,
    select inspection_id, code,     -- and an out-of-service one adds 2
           max(weight) + case when bool_or(oos) then 2 else 0 end as weight
    from violations where category = 'hazardous_materials'
    group by all
), found as (                       -- p. 3-20: capped at 30 before the time weight
    select inspection_id, least(sum(weight), 30) as points
    from once group by all
), latest as (
    select company, max(day) as last_day from relevant group by all
), totals as (
    select company,
           sum(coalesce(points, 0) * time_weight) / sum(time_weight) as measure,
           count(*)                                                  as events,
           count(points)                                             as with_violation,
           coalesce(bool_or(recent) filter (points is not null), false)       as any_recent,
           coalesce(bool_or(day = last_day) filter (points is not null), false) as on_latest
    from relevant join latest using (company) left join found using (inspection_id)
    group by all
)
select company, measure, events,
       case when events >= 101 then 5 when events >= 41 then 4 when events >= 16 then 3 when events >= 11 then 2 else 1 end as peer_group,   -- p. 3-21, table 3-18
       events >= 5 and with_violation >= 1                           as ranked, -- p. 3-21 step A
       with_violation >= 5 and events >= 5 and (any_recent or on_latest) as kept,   -- p. 3-21 step B
       false                                                          as sent_to_100
from totals;
