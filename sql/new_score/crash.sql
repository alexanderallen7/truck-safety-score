-- Crash Indicator, approved version. Only the use factor and the percentile step change (Guide p. 6 and 8).
create or replace temp table new_measured_crash as
with totals as (
    select company,
           sum((case when hurt then 2 else 1 end + case when spill then 1 else 0 end) * time_weight) as total,
           count(*) as events, bool_or(recent) as any_recent
    from dated_crashes where not coalesce(not_preventable, false)    -- Guide p. 10
    group by all
), measured as (
    select company, combination, events, any_recent, total / nullif(weighted_trucks, 0) as measure
    from totals join new_exposure using (company)
)
select company, measure, events, case when combination then 1 else 2 end as segment,
       case when combination then
            case when events >= 46 then 5 when events >= 17 then 4 when events >= 7 then 3 when events >= 4 then 2 else 1 end
       else case when events >= 27 then 5 when events >= 9 then 4 when events >= 5 then 3 when events >= 3 then 2 else 1 end
       end as step,
       events >= 2 and measure is not null as ranked,
       events >= 2 and any_recent          as kept,
       false                               as sent_to_100
from measured;
