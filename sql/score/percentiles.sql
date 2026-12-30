-- Percentiles for all seven categories. SMS Methodology 3.21, p. 2-7.
create or replace temp table measured as
          select 'unsafe_driving'        as category, * from measured_unsafe_driving
union all select 'crash',                             * from measured_crash
union all select 'hours_of_service',                  * from measured_hours_of_service
union all select 'vehicle_maintenance',               * from measured_vehicle_maintenance
union all select 'controlled_substances',             * from measured_controlled_substances
union all select 'driver_fitness',                    * from measured_driver_fitness
union all select 'hazardous_materials',               * from measured_hazardous_materials;

-- p. 2-7: the ranking is made from U.S. companies that cross state lines or carry hazmat.
-- 0 is the lowest measure in the group and 100 is the highest.
create or replace temp table ladder as
select category, peer_group, measure,
       100 * coalesce((min(place) - 1) / nullif(max(group_size) - 1, 0), 0) as percentile
from (
    select category, peer_group, measure,
           rank() over (partition by category, peer_group order by measure) as place,
           count(*) over (partition by category, peer_group)               as group_size
    from measured join companies using (company)
    where ranked and us_based and interstate_or_hazmat
)
group by all;

-- p. 2-7: everyone else gets the percentile that goes with their measure.
create or replace temp table percentiles as
select m.category, m.company, m.measure, m.events, m.peer_group,
       case when not m.kept      then null
            when m.sent_to_100   then 100
            when m.ranked        then coalesce(l.percentile, 0)
       end as percentile
from measured m
asof left join ladder l
  on m.category = l.category and m.peer_group = l.peer_group and m.measure >= l.measure;
