"""Compare the rebuilt score with the measures the agency publishes."""
from tss import score
from tss.stage import saved

# Our category, and the start of its column names in the agency's file.
PUBLISHED = {
    "hours_of_service": "hos_driv", "vehicle_maintenance": "veh_maint", "driver_fitness": "driv_fit",
    "controlled_substances": "contr_subst", "unsafe_driving": "unsafe_driv",
}
CLOSE = 0.01


def published(db, sample=None):
    """The answer key, one row per company and category that has a measure."""
    only = f"where try_cast(dot_number as bigint) % 100 = {sample}" if sample is not None else ""
    parts = []
    for name in ("sms_answers_interstate", "sms_answers_intrastate", "sms_buses_interstate", "sms_buses_intrastate"):
        for category, start in PUBLISHED.items():
            buses = "buses" in name
            parts.append(f"""
                select try_cast(dot_number as bigint) as company, '{category}' as category, '{name}' as source,
                       try_cast({start}_insp_w_viol as int) as with_violation, try_cast({start}_measure as double) as measure,
                       {f"{start}_pct" if buses else "null"} as pct, {f"{start}_rd_alert = 'Y'" if buses else "null"} as alert,
                       {start}_ac = 'Y' as serious
                from {saved(name)} {only}""")
    db.execute("create or replace temp table published as " + " union all ".join(parts))


def compare(db):
    """Every company and category where either side has a measure above zero."""
    db.execute(f"""
        create or replace temp table compared as
        select category, company, p.source, p.with_violation, p.measure as theirs, coalesce(o.measure, 0) as ours,
               abs(coalesce(round(o.measure, 2), 0) - p.measure) <= {CLOSE} + 1e-9 as same,
               o.percentile, o.flagged, p.pct, p.alert, p.serious
        from published p left join flags o using (company, category)
        where p.measure > 0 or coalesce(round(o.measure, 2), 0) > 0""")
    return db.execute("""
        select category, count(*) as companies, count(*) filter (same) as same, count(*) filter (same) / count(*) as rate
        from compared group by category order by category""").df()


def run(db):
    score.current(db)
    return compare(db)
