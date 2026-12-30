"""Every comparison with the government's published figures, saved as totals. python -m tss.check_key"""
from datetime import date

from tss import answer_key, past_fleets, raw_match, stage
from tss.fair_test import save

RUN_DATE = date(2026, 11, 26)       # the newest day in the agency's input


def break_it(db):
    """The match rate with a rule broken on purpose, to show the comparison can fail."""
    breaks = {
        "nothing added for out of service": "update violations set oos = false",
        "the run dated one day late": "update run set as_of = as_of + 1",
        "one violation's weight off by one": "update violations set weight = weight + 1 where code = '39375A3TAOL'",
    }
    out = {}
    for name, sql in breaks.items():
        db.execute("begin")
        db.execute(sql)
        r = answer_key.run(db)
        out[name] = dict(zip(r.category, r.rate))
        db.execute("rollback")
    return out


def buses(db):
    """Percentiles and alerts, which are public only for companies that carry passengers."""
    db.execute("""
        create or replace temp table bus as
        select p.category, p.alert, o.flagged, o.percentile, try_cast(regexp_extract(p.pct, '^([0-9]+)%', 1) as double) as theirs
        from published p left join flags o using (company, category) where source like 'sms_buses%'""")
    return db.execute("""
        select category, count(*) filter (percentile is not null) as ranked, count(*) filter (floor(percentile + 1e-9) = theirs) as same_percent,
               count(*) filter (abs(percentile - theirs) <= 1) as within_1,
               count(*) filter (alert) as alerts, count(*) filter (alert and flagged) as alerts_matched,
               count(*) filter (flagged and not alert) as extra
        from bus group by category order by category""").df().to_dict("records")


def texas(db):
    """The share of truck inspections with a violation that counts, by month, in the agency's input and in the public file."""
    return db.execute(f"""
        with agency as (
            select strftime(strptime(insp_date, '%d-%b-%y'), '%Y-%m') as month, report_state = 'TX' as texas, unique_id in (select unique_id from {stage.saved('sms_violations')}) as found
            from {stage.saved('sms_inspections')} where insp_level_id in ('1', '2')
        ), public as (
            select strftime(day, '%Y-%m') as month, report_state = 'TX' as texas,
                   inspection_id in (select inspection_id from {stage.work('violations')} where category is not null) as found
            from {stage.work('inspections')} where level in (1, 2) and day between date '2024-12-01' and date '{RUN_DATE}'
        )
        select * from (select 'agency' as source, month, texas, count(*) as inspections, avg(found::int) as share from agency group by all
                       union all select 'public', month, texas, count(*), avg(found::int) from public group by all)
        where month >= '2024-12' order by source, texas, month""").df().to_dict("records")


def main():
    db = stage.connect()
    stage.government(db, RUN_DATE)
    answer_key.published(db)
    from_input = answer_key.run(db)
    print(from_input.to_string())
    out = {"from_input": from_input.to_dict("records"), "buses": buses(db), "past_fleets": past_fleets.check(db), "broken": break_it(db)}
    steps, reasons = raw_match.run(db)
    out["from_raw"] = [r for s in steps for r in s.to_dict("records")]
    out["reasons"] = [{**r, "why": raw_match.REASONS.get(r["reason"], "The same in both")} for r in reasons.to_dict("records")]
    out["withheld_companies"] = db.execute("select count(*) from withheld").fetchone()[0]
    out["withheld_placarded"] = db.execute("select avg(placarded::int) from agency_inspections join withheld using (company)").fetchone()[0]
    out["all_placarded"] = db.execute("select avg(placarded::int) from agency_inspections").fetchone()[0]
    out["texas"] = texas(db)
    save("answer_key", out)
    print(steps[0].to_string(), reasons.to_string(), out["buses"], out["past_fleets"], out["broken"], out["withheld_companies"], sep="\n")


if __name__ == "__main__":
    main()
