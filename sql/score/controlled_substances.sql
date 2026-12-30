-- Controlled Substances and Alcohol. SMS Methodology 3.21, p. 3-16 to 3-19.
create or replace temp table measured_controlled_substances as
with once as (                      -- p. 3-17: a violation counts once per inspection
    select inspection_id, code, max(weight) as weight
    from violations where category = 'controlled_substances'
    group by all
), found as (                       -- p. 3-18: capped at 30, and nothing is added for out of service
    select inspection_id, least(sum(weight), 30) as points
    from once group by all
), totals as (
    select company,
           sum(coalesce(points, 0) * time_weight) / sum(time_weight)    as measure,
           count(points)                                                as events,
           coalesce(bool_or(recent) filter (points is not null), false) as any_recent
    from dated_inspections left join found using (inspection_id)
    where level in (1, 2, 3, 6)     -- p. 3-17: driver inspections,
       or points is not null        -- and any other inspection that found one of these
    group by all
)
select company, measure, events,
       least(events, 4)            as peer_group,   -- p. 3-18, table 3-16
       events >= 1                 as ranked,       -- p. 3-18 step A
       events >= 1 and any_recent  as kept,         -- p. 3-19 step B
       false                       as sent_to_100
from totals;
