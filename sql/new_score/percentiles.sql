-- Percentiles without hard group edges. Foundational Document, table 9, p. 12.
create or replace temp table new_measured as
          select 'unsafe_driving'             as category, * from new_measured_unsafe_driving
union all select 'crash',                                  * from new_measured_crash
union all select 'hours_of_service',                       * from new_measured_hours_of_service
union all select 'vehicle_maintenance',                    * from new_measured_vehicle_maintenance
union all select 'vehicle_maintenance_driver',             * from new_measured_vehicle_maintenance_driver
union all select 'driver_fitness',                         * from new_measured_driver_fitness
union all select 'hazardous_materials',                    * from new_measured_hazardous_materials;

create or replace temp table new_field as
select n.* from new_measured n join companies using (company)
where ranked and us_based and interstate_or_hazmat;

-- Step 1: the middle number of inspections or crashes in each group.
create or replace temp table middles as
select category, segment, step, median(events) as middle
from new_field group by all;

-- Step 4: what percentile a measure has in each group.
create or replace temp table new_ladder as
select category, segment, step, measure,
       100 * coalesce((min(place) - 1) / nullif(max(group_size) - 1, 0), 0) as percentile
from (
    select category, segment, step, measure,
           rank() over (partition by category, segment, step order by measure) as place,
           count(*) over (partition by category, segment, step)               as group_size
    from new_field
)
group by all;

-- Step 3: the two middles a company's own count falls between. Past either end there is only one.
create or replace temp table between_middles as
select n.*,
       low.step as low_step, high.step as high_step,
       case when low.step is null or high.step is null or high.middle = low.middle then 0
            else (n.events - low.middle) / (high.middle - low.middle) end as toward_high
from new_measured n
asof left join middles low
  on n.category = low.category and n.segment = low.segment and n.events >= low.middle
asof left join middles high
  on n.category = high.category and n.segment = high.segment and n.events < high.middle;

-- Steps 4 and 5: a percentile against each, averaged by how close the count is to each middle.
create or replace temp table new_percentiles as
select b.category, b.company, b.measure, b.events,
       case when not b.kept then null
            when b.sent_to_100 then 100
            when b.ranked then (1 - b.toward_high) * coalesce(a.percentile, 0) + b.toward_high * coalesce(z.percentile, 0)
       end as percentile
from between_middles b
asof left join new_ladder a
  on b.category = a.category and b.segment = a.segment and coalesce(b.low_step, b.high_step) = a.step and b.measure >= a.measure
asof left join new_ladder z
  on b.category = z.category and b.segment = z.segment and coalesce(b.high_step, b.low_step) = z.step and b.measure >= z.measure;
