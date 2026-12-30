-- Unsafe Driving, approved version. It takes in Controlled Substances and driving while out of service (Guide p. 2).
create or replace temp table new_measured_unsafe_driving as
with totals as (
    select company, sum(points * time_weight) as total, count(*) as events, bool_or(recent) as any_recent
    from dated_inspections join new_points using (inspection_id)
    where category = 'unsafe_driving' and level in (1, 2, 3, 6)
    group by all
), measured as (
    select company, combination, events, any_recent, total / nullif(weighted_trucks, 0) as measure
    from totals join new_exposure using (company)
)
select company, measure, events, case when combination then 1 else 2 end as segment,
       case when combination then   -- the edges are still used to find each group's median (FD p. 12)
            case when events >= 150 then 5 when events >= 58 then 4 when events >= 22 then 3 when events >= 9 then 2 else 1 end
       else case when events >= 50 then 5 when events >= 19 then 4 when events >= 9 then 3 when events >= 5 then 2 else 1 end
       end as step,
       events >= 3 and measure < 250  as ranked,
       events >= 3 and any_recent     as kept,
       measure >= 250                 as sent_to_100
from measured;
