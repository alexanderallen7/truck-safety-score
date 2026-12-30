-- Rules every category shares.

-- p. 3-12: six months back counts 3 times, up to 12 months twice, up to 24 months once.
-- p. 2-5: anything older than 24 months is dropped.
create or replace macro time_weight(day) as (
    case when day >  (select as_of - interval 6 month  from run) then 3
         when day >  (select as_of - interval 12 month from run) then 2
         when day >  (select as_of - interval 24 month from run) then 1
    end
);

create or replace temp table dated_inspections as
select *, time_weight(day) as time_weight, time_weight(day) >= 2 as recent
from inspections
where day <= (select as_of from run) and time_weight(day) is not null;

create or replace temp table dated_crashes as
select *, time_weight(day) as time_weight, time_weight(day) >= 2 as recent
from crashes
where day <= (select as_of from run) and time_weight(day) is not null;

-- p. 3-4 and 3-9: miles per average truck set how much a truck counts for.
create or replace macro use_factor(combination, miles_per_truck, top) as (
    case when miles_per_truck is null       then 1
         when miles_per_truck > top         then 1
         when combination then
              case when miles_per_truck < 80000   then 1
                   when miles_per_truck <= 160000 then 1 + (miles_per_truck - 80000) / 133333.0
                   else 1.6 end
         else case when miles_per_truck < 20000  then 1
                   when miles_per_truck <= 60000 then miles_per_truck / 20000.0
                   else 3 end
    end
);

-- p. 3-2: average trucks is now, six months ago and 18 months ago, divided by three. The published measures only come
-- out right if it's rounded to two decimals, which the methodology doesn't mention.
create or replace temp table exposure as
select company, combination, average_trucks,
       average_trucks * use_factor(combination, miles / nullif(average_trucks, 0), 200000) as weighted_trucks
from (
    select *, round((trucks_now + coalesce(trucks_6, trucks_now) + coalesce(trucks_18, trucks_now)) / 3.0, 2) as average_trucks
    from companies
);
