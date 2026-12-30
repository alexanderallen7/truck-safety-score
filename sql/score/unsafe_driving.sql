-- Unsafe Driving. SMS Methodology 3.21, p. 3-1 to 3-6.
create or replace temp table measured_unsafe_driving as
with once as (                      -- p. 3-1: a violation counts once per inspection
    select inspection_id, code, max(weight) as weight
    from violations where category = 'unsafe_driving'
    group by all
), found as (                       -- p. 3-2: capped at 30, and nothing is added for out of service
    select inspection_id, least(sum(weight), 30) as points
    from once group by all
), totals as (
    select company,
           sum(points * time_weight) as total,
           count(*)                  as events,
           bool_or(recent)           as any_recent
    from dated_inspections join found using (inspection_id)
    where level in (1, 2, 3, 6)     -- p. 3-1: driver inspections
    group by all
), measured as (                    -- p. 3-1: divided by trucks x use factor
    select company, combination, events, any_recent,
           total / nullif(weighted_trucks, 0) as measure
    from totals join exposure using (company)
)
select company, measure, events,
       case when combination then   -- p. 3-5, tables 3-3 and 3-4
            case when events >= 150 then 5 when events >= 58 then 4
                 when events >= 22  then 3 when events >= 9  then 2 else 1 end
       else case when events >= 50  then 15 when events >= 19 then 14
                 when events >= 9   then 13 when events >= 5  then 12 else 11 end
       end                             as peer_group,
       events >= 3 and measure is not null and measure < 250 as ranked,   -- p. 3-4 step B, p. 3-5 note 16
       events >= 3 and any_recent      as kept,                           -- p. 3-5 step C
       measure >= 250                  as sent_to_100                     -- p. 3-5 note 16
from measured;
