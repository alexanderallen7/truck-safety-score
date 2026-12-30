"""Load the five tables the scoring rules read, from either of two places.

government(db)      the agency's own monthly scoring input, for checking the rules
raw(db, as_of)      the public inspection, violation and crash files, as they stood on a past date
"""
import os
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
STUDY = "2026-12-29"                                # the files the study uses
SAVED = os.environ.get("TSS_SAVED", STUDY)          # the monthly job points this at the files it just fetched
RAW = ROOT / "data" / "raw" / SAVED
WORK = ROOT / "data" / ("work" if SAVED == STUDY else f"work_{SAVED}")
INPUTS = ROOT / "inputs"

BASICS = {
    "Unsafe Driving": "unsafe_driving",
    "Hours-of-Service Compliance": "hours_of_service",
    "Vehicle Maintenance": "vehicle_maintenance",
    "Controlled Substances/&#8203;Alcohol": "controlled_substances",      # that's how the file spells it
    "Hazardous Materials Compliance": "hazardous_materials",
    "Driver Fitness": "driver_fitness",
}


def connect(memory="3GB", threads=4):
    db = duckdb.connect()
    db.execute(f"set memory_limit = '{memory}'; set threads = {threads}; set preserve_insertion_order = false")
    db.execute(f"set temp_directory = '{(WORK / 'spill').as_posix()}'")
    db.execute("set enable_progress_bar = false")
    return db


def saved(name):
    return f"'{(RAW / (name + '.parquet')).as_posix()}'"


def work(name):
    return f"'{(WORK / (name + '.parquet')).as_posix()}'"


# ---------------------------------------------------------------- companies

# Vehicle types on the registration form, owned, leased and trip-leased.
KINDS = {
    "tractors": ["tract"], "coaches": ["coach"], "straight": ["truck"],
    "seats_9_15": ["school_9_15", "van_9_15", "limo_9_15"],
    "seats_16": ["school_16", "bus_16", "limo_16", "coach"],
    "other": ["school_1_8", "school_9_15", "school_16", "bus_16", "van_1_8", "van_9_15",
              "limo_1_8", "limo_9_15", "limo_16"],
    "trailers": ["trail"],
}
CARGO = """genfreight household metalsheet motoveh drivetow logpole bldgmat mobilehome machlrg produce liqgas
intermodal passengers oilfield livestock grainfeed coalcoke meat garbage usmail chem drybulk coldfood beverages
paperprod utility farmsupp construct waterwell cargoothr""".split()


def number(column):
    return f"coalesce(try_cast({column} as double), 0)"


def day(column):
    return f"try_strptime(left({column}, 8), '%Y%m%d')::date"


def stage_companies(db):
    """One row per company from today's registration file, with numbers as numbers."""
    kinds = ",\n".join(
        " + ".join(number(f"{who}{kind}") for who in ("own", "trm", "trp") for kind in names) + f" as {label}"
        for label, names in KINDS.items())
    cargo = ", ".join(f"crgo_{c} is not null as crgo_{c}" for c in CARGO)
    db.execute(f"""
        copy (
            select try_cast(dot_number as bigint) as company,
                   carrier_operation as operation, status_code as status,
                   {number('power_units')} as trucks,
                   {number('total_drivers')} as drivers, {number('total_cdl')} as cdl_drivers,
                   {day('mcs150_date')} as filed, {day('add_date')} as added,
                   try_cast(mcs150_mileage as double) as miles, try_cast(mcs150_mileage_year as int) as miles_year,
                   phy_country = 'US' as us_based, phy_state as state, coalesce(hm_ind = 'Y', false) as hazmat_registered,
                   coalesce(classdef, '') as classdef,
                   (docket1prefix = 'MC' and docket1_status_code = 'A') or (docket2prefix = 'MC' and docket2_status_code = 'A')
                     or (docket3prefix = 'MC' and docket3_status_code = 'A') as has_authority,
                   {number('interstate_beyond_100_miles')} as drivers_far, {number('interstate_within_100_miles')} as drivers_near,
                   {kinds}, {cargo}
            from {saved('companies')}
            where try_cast(dot_number as bigint) is not null
            qualify row_number() over (partition by try_cast(dot_number as bigint) order by mcs150_date desc nulls last) = 1
        ) to {work('companies')} (format parquet, compression zstd)""")


def company_rules():
    """What the scoring rules need to know about each company. Methodology p. 2-8, 2-9 and 3-3."""
    return """
        -- p. 3-3: combination means tractors and motorcoaches are 70% or more of the vehicles
        coalesce((tractors + coaches) / nullif(tractors + coaches + straight + other, 0) >= 0.7, false) as combination,
        -- p. 2-9, table 2-3: which companies get the passenger cutoffs
        coalesce(
            (seats_9_15 + seats_16 >= 0.02 * greatest(trucks, 1) and seats_9_15 + seats_16 > 0
                 and contains(classdef, 'FOR HIRE'))
            or (trucks = 0 and contains(classdef, 'FOR HIRE') and crgo_passengers)
            or (seats_16 >= 0.02 * greatest(trucks, 1) and seats_16 > 0 and contains(classdef, 'PASSENGER')),
            false) as passenger"""


# ---------------------------------------------------------------- the agency's own input

def government(db, as_of):
    basics = "case basic_desc " + " ".join(f"when '{k}' then '{v}'" for k, v in BASICS.items()) + " end"
    date = lambda c: f"strptime({c}, '%d-%b-%y')::date"
    db.execute(f"""
        create or replace table run as select date '{as_of}' as as_of;

        create or replace table inspections as
        select unique_id as inspection_id, try_cast(dot_number as bigint) as company, {date('insp_date')} as day,
               try_cast(insp_level_id as int) as level,
               coalesce(hazmat_placard_req = 'true', false) as placarded, false as tank
        from {saved('sms_inspections')};

        create or replace table violations as
        select unique_id as inspection_id, {basics} as category, viol_code as code,
               try_cast(severity_weight as int) as weight, try_cast(oos_weight as int) > 0 as oos
        from {saved('sms_violations')} where {basics} is not null;

        create or replace table new_violations
            (inspection_id bigint, category varchar, violation_group varchar, oos bool, disqualifying bool);

        create or replace table crashes as
        select try_cast(dot_number as bigint) as company, {date('report_date')} as day,
               try_cast(fatalities as int) + try_cast(injuries as int) > 0 as hurt,
               coalesce(hazmat_released = 'true', false) as spill, coalesce(not_preventable = 'true', false) as not_preventable
        from {saved('sms_crashes')};

        create or replace table companies as
        select try_cast(s.dot_number as bigint) as company,
               coalesce(try_cast(nbr_power_unit as double), 0) as trucks_now, null::double as trucks_6, null::double as trucks_18,
               coalesce(c.combination, false) as combination,
               nullif(try_cast(recent_mileage as double), 0) as miles,
               s.phy_country = 'US' as us_based, s.carrier_operation in ('A', 'B') as interstate_or_hazmat,
               coalesce(c.passenger, false) as passenger, false as hazmat_permit
        from {saved('sms_companies')} s
        left join (select company, {company_rules()} from {work('companies')}) c
          on c.company = try_cast(s.dot_number as bigint);
    """)
