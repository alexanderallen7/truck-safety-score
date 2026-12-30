-- Crash Indicator. SMS Methodology 3.21, p. 3-6 to 3-10.
create or replace temp table measured_crash as
with totals as (
    select company,
           sum((case when hurt then 2 else 1 end        -- p. 3-7, table 3-6: injury or death 2, tow-away 1
                + case when spill then 1 else 0 end)    -- p. 3-7, table 3-6: one more for a hazmat release
               * time_weight)      as total,
           count(*)                as events,
           bool_or(recent)         as any_recent
    from dated_crashes
    where not coalesce(not_preventable, false)          -- p. 3-7: crashes ruled not preventable are left out
    group by all
), measured as (                                        -- p. 3-6: divided by trucks x use factor
    select company, combination, events, any_recent,
           total / nullif(weighted_trucks, 0) as measure
    from totals join exposure using (company)
)
select company, measure, events,
       case when combination then                       -- p. 3-10, tables 3-9 and 3-10
            case when events >= 46 then 5 when events >= 17 then 4
                 when events >= 7  then 3 when events >= 4  then 2 else 1 end
       else case when events >= 27 then 15 when events >= 9 then 14
                 when events >= 5  then 13 when events >= 3 then 12 else 11 end
       end                                   as peer_group,
       events >= 2 and measure is not null   as ranked, -- p. 3-9 step B
       events >= 2 and any_recent            as kept,   -- p. 3-10 step C
       false                                 as sent_to_100
from measured;
