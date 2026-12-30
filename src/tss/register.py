"""Give every number a name, from the committed totals. Writes results/results.json and RESULTS.md.

    python -m tss.register
"""
import json

from tss import planner, score
from tss.models import BASE
from tss.fair_test import DATES, SIZES, TOTALS
from tss.october import FREEZE
from tss.parts import GRID
from tss.results import Registry, millions, number, percent, points, whole
from tss.stage import ROOT

SLUG = {"1 to 4": "s1", "5 to 19": "s5", "20 to 99": "s20", "100 to 999": "s100", "1,000 or more": "s1000", "1 truck": "one", "2 to 4": "s2"}
WHO = {"current": "the government's score", "approved": "the approved version", "simple": "the simple rule", "glm": "the GLM", "trees": "boosted trees"}
# Invented fleets for the pricing page. Anything not listed is at the level every factor is measured from.
EXAMPLES = {
    "Fleet A": {"Trucks": "20 to 99", "Years since registering": "20 or more", "Past crashes, against the average": "under 0.6", "Inspections per truck": "0.25 to 0.5"},
    "Fleet B": {"Trucks": "20 to 99", "Years since registering": "under 2", "Past crashes, against the average": "1.8 to 2.5", "Inspections per truck": "2 to 4",
                "Unsafe driving violations per truck": "0.3 to 0.8"},
}
MONTHS = "January February March April May June July August September October November December".split()


def totals(name):
    path = TOTALS / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def day(d):
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def contest(r, key, res, what):
    """One table: each method's share, range, lead and rates."""
    if "companies" not in res:          # only the shares are kept for a check that a few companies decide
        for m, v in res["methods"].items():
            r.add(f"{key}.{m}.share", v["share"], percent(v["share"]), f"{what}, {WHO[m]}: share of later crashes")
            if m != "current":
                r.add(f"{key}.{m}.lead", v["lead"], points(v["lead"]), f"{what}, {WHO[m]}: lead over the government's score, in points")
                r.add(f"{key}.{m}.lead_range", v["lead_range"], f"{points(v['lead_range'][0])} to {points(v['lead_range'][1])}", "95% range of the lead")
        return
    r.add(f"{key}.companies", res["companies"], whole(res["companies"]), f"{what}: companies")
    r.add(f"{key}.trucks", res["trucks"], whole(res["trucks"]), f"{what}: trucks")
    r.add(f"{key}.crashes", res["crashes"], whole(res["crashes"]), f"{what}: later crash records")
    r.add(f"{key}.chance", res["by_chance"], percent(res["by_chance"]), f"{what}: share a random list with the same trucks would have")
    r.add(f"{key}.chance_round", res["by_chance"], percent(res["by_chance"], 0), f"{what}: the same, rounded")
    part = res["picked_size"] / res["size"]
    r.add(f"{key}.picked_part", part, percent(part, 0), f"{what}: part of all trucks or miles on each list")
    for m, v in res["methods"].items():
        who, k = f"{what}, {WHO[m]}", f"{key}.{m}"
        r.add(f"{k}.share", v["share"], percent(v["share"]), f"{who}: share of later crashes")
        r.add(f"{k}.round", v["share"], percent(v["share"], 0), f"{who}: the same, rounded")
        r.add(f"{k}.range", v["share_range"], f"{points(v['share_range'][0])} to {percent(v['share_range'][1])}", f"{who}: 95% range")
        r.add(f"{k}.companies", v["companies"], whole(v["companies"]), f"{who}: companies on the list")
        r.add(f"{k}.any", v["with_a_crash"], percent(v["with_a_crash"]), f"{who}: companies on the list with a later crash")
        r.add(f"{k}.none_round", 1 - v["with_a_crash"], percent(1 - v["with_a_crash"], 0), f"{who}: companies on the list with none, rounded")
        scale, digits = (1e6, 3) if res["size"] > 1e9 else (100, 2)
        r.add(f"{k}.rate", v["rate"] * scale, number(v["rate"] * scale, digits), f"{who}: later crash records per {'million miles' if scale > 100 else '100 trucks'} on the list")
        if m != "current":
            low, high = v["lead_range"]
            r.add(f"{k}.lead", v["lead"], points(v["lead"]), f"{who}: lead over the government's score, in points")
            r.add(f"{k}.lead_range", [low, high], f"{points(low)} to {points(high)}", f"{who}: 95% range of the lead")


CHECKS = {
    "filed": "Only fleet sizes filed before the forecast date", "fits": "Only fleet sizes that fit the trucks seen at inspections",
    "corrected": "Fleet sizes corrected from the trucks seen", "filed_and_fits": "Filed before the date, and fits the trucks seen",
    "put_back": "Closed and missing companies put back", "big_entries": "The three entries over 60,000 trucks put back",
    "preventable": "Crashes ruled not preventable taken out", "hurt": "Only crashes with an injury or a death",
    "same_state": "The same trucks in each state too", "no_activity": "Models that can't see how often a company is inspected",
    "no_rulings": "Nobody knows which crashes were ruled not preventable",
    "with_miles": "Only companies with usable mileage, picked as in the main test",
    "same_mileage": "The same trucks among fleets that drive about the same miles per truck",
    "same_mileage_filed": "The same, with only fleet sizes and mileage filed before the forecast date",
    "miles": "The same miles, with each list put in order of crashes per mile", "miles_same_order": "The same miles, with each list in the main test's order",
}


def contests(r):
    main = totals("main")
    contest(r, "main", main, "Main test")
    r.add("main.picked", main["picked_size"], whole(main["picked_size"]), "Main test: trucks on each list")
    r.add("main.picked_million", main["picked_size"], millions(main["picked_size"], 1), "Main test: trucks on each list")
    r.add("main.trucks_million", main["trucks"], millions(main["trucks"], 1), "Main test: trucks")
    c = totals("checks")
    for name, what in CHECKS.items():
        contest(r, f"check.{name}", c[name], what)
    for i, (label, res) in enumerate(c["parts"].items(), 1):
        a, b = label.split(" to ")
        name = f"{MONTHS[int(a[5:]) - 1]} {a[:4]} to {MONTHS[int(b[5:]) - 1]} {b[:4]}"
        contest(r, f"check.part{i}", res, f"Crashes from {name}")
        r.add(f"check.part{i}.name", name, name, "The months in this part")
    for name in SIZES:
        contest(r, f"size.{SLUG[name]}", c["sizes"][name], f"{name} trucks")
        contest(r, f"size.{SLUG[name]}_filed", c["sizes_filed"][name], f"{name} trucks, fleet size filed before the date")
    drive = totals("lists_per_mile")
    r.add("miles.companies", drive["companies"], whole(drive["companies"]), "Companies with usable mileage")
    r.add("miles.everyone", drive["everyone"]["per_mile"] * 1e6, number(drive["everyone"]["per_mile"] * 1e6, 3), "Later crash records per million miles, everyone with usable mileage")
    for m, v in drive["methods"].items():
        who = f"The main test's list, {WHO[m]}"
        r.add(f"miles.{m}.rate", v["per_mile"] * 1e6, number(v["per_mile"] * 1e6, 3), f"{who}: later crash records per million miles")
        r.add(f"miles.{m}.range", v["per_mile_range"], " to ".join(number(x * 1e6, 3) for x in v["per_mile_range"]), "95% range")
        r.add(f"miles.{m}.per_truck", v["miles_per_truck"], whole(v["miles_per_truck"]), f"{who}: miles per truck a year")
        r.add(f"miles.{m}.more", v["miles_per_truck"] / drive["methods"]["current"]["miles_per_truck"] - 1,
              percent(v["miles_per_truck"] / drive["methods"]["current"]["miles_per_truck"] - 1, 0), f"{who}: more miles per truck than the government's list")
    limits, free, million = drive["limits"], drive["no_limits"], drive["over_a_million"]
    r.add("miles.from_year", limits["from_year"], str(limits["from_year"]), "Usable mileage: the earliest year it can be reported for")
    r.add("miles.least", limits["least"], whole(limits["least"]), "Usable mileage: fewest miles per truck")
    r.add("miles.most", limits["most"], whole(limits["most"]), "Usable mileage: most miles per truck")
    r.add("miles.no_limits.companies", free["companies"], whole(free["companies"]), "No limits on miles per truck: companies")
    for m, v in free["methods"].items():
        who = f"No limits on miles per truck, {WHO[m]}"
        r.add(f"miles.no_limits.{m}.rate", v["per_mile"] * 1e6, number(v["per_mile"] * 1e6, 3), f"{who}: later crash records per million miles")
        if m != "current":
            r.add(f"miles.no_limits.{m}.against", [x * 1e6 for x in v["against_current"]], " to ".join(number(x * 1e6, 3) for x in v["against_current"]),
                  f"{who}: 95% range of the difference from the government's score")
    r.add("miles.million.companies", million["companies"], whole(million["companies"]), "Companies that report more than a million miles per truck")
    r.add("miles.million.part", million["part_of_miles"], percent(million["part_of_miles"], 0), "Their part of all the miles reported")
    r.add("miles.million.speed", million["miles_an_hour"], whole(million["miles_an_hour"]), "Miles an hour, all year, that a million miles takes")
    added = c["put_back"]["added"]
    for k, what in (("companies", "companies put back"), ("inspections", "inspections put back"), ("in_test", "put back and in the test"),
                    ("in_the_public_company_file", "put back that have closed"), ("crashes", "later crash records at those in the test")):
        r.add(f"check.put_back.added_{k}", added[k], whole(added[k]), f"Check 5: {what}")
    r.add("check.put_back.held_back", added["companies"] - added["in_the_public_company_file"], whole(added["companies"] - added["in_the_public_company_file"]),
          "Check 5: put back and missing from the public company file too")
    leads = [res["methods"]["trees"] for k, res in c.items() if k in CHECKS] + [res["methods"]["trees"] for res in c["parts"].values()]
    leads += [totals("dates")[when]["methods"]["trees"] for when in ("march", "june")] + ([totals("october")["all"]["methods"]["trees"]] if FREEZE.exists() else [])
    ahead = [m for m in leads if m["lead_range"][0] > 0]
    low = min(ahead, key=lambda m: m["lead"])
    r.add("check.count", len(leads), whole(len(leads)), "Checks that repeat the main comparison")
    r.add("check.ahead_in", len(ahead), whole(len(ahead)), "Checks where boosted trees lead and the range stays above zero")
    r.add("check.smallest_lead", low["lead"], points(low["lead"]), "The smallest lead of boosted trees among those, in points")
    gone = 1 - c["same_mileage"]["methods"]["trees"]["lead"] / c["with_miles"]["methods"]["trees"]["lead"]
    r.add("miles.part_of_lead", gone, percent(gone, 0), "How much of the trees' lead goes away among fleets that drive about the same, same companies")
    behind = c["miles_same_order"]["methods"]["trees"]
    r.add("check.behind", -behind["lead"], points(-behind["lead"]), "Same miles, main test's order: how far boosted trees trail, in points")
    r.add("check.behind_range", behind["lead_range"], f"{points(-behind['lead_range'][1])} to {points(-behind['lead_range'][0])}", "95% range")
    d = totals("dates")
    for when in ("march", "june"):
        contest(r, f"dates.{when}", d[when], f"Forecast date {day(DATES[when][0])}")
        contest(r, f"dates.{when}_filed", d[when + "_filed"], f"Forecast date {day(DATES[when][0])}, fleet size filed before it")
    o = totals("october")
    if o:
        contest(r, "october", o["all"], "October 2026, held back")
        contest(r, "october.filed", o["filed"], "October 2026, held back, fleet size filed before it")
        f = json.loads(FREEZE.read_text())
        r.add("october.commit", f["commit"][:7], f["commit"][:7], "The commit the methods were frozen at")
    t = totals("tried")
    r.add("model.tried", len(t), whole(len(t)), "Versions of the methods tried on the earlier period, with the starting points")
    r.add("model.kept", sum(x["kept"] and x["gain"] is not None for x in t), whole(sum(x["kept"] and x["gain"] is not None for x in t)), "Changes kept")


def answer_key(r):
    a = totals("answer_key")
    names = {c: c.replace("_", " ") for c in score.CATEGORIES}
    ratio = [x for x in a["from_input"] if x["category"] != "unsafe_driving"]
    for x in a["from_input"]:
        k = f"key.input.{x['category']}"
        r.add(f"{k}.companies", x["companies"], whole(x["companies"]), f"From the government's input, {names[x['category']]}: companies compared")
        r.add(f"{k}.same", x["same"], whole(x["same"]), "Of those, within 0.01")
        r.add(f"{k}.rate", x["rate"], percent(x["rate"], 1 if x["rate"] < 0.999 else 0), "The same as a share")
    r.add("key.input.compared", sum(x["companies"] for x in ratio), whole(sum(x["companies"] for x in ratio)), "Published measures compared in the four categories")
    r.add("key.input.matched", sum(x["same"] for x in ratio), whole(sum(x["same"] for x in ratio)), "Of those, within 0.01")
    r.add("key.input.matched_rate", 1.0, percent(sum(x["same"] for x in ratio) / sum(x["companies"] for x in ratio), 0), "The same as a share")
    for x in a["from_raw"]:
        r.add(f"key.raw.{x['category']}.step{x['step']}", x["rate"], percent(x["rate"]), f"From the public files, {names[x['category']]}: match after repairing reasons 1 to {x['step']}" if x["step"] else f"From the public files as they are, {names[x['category']]}")
    raw0 = [x["rate"] for x in a["from_raw"] if x["step"] == 0 and x["category"] != "unsafe_driving"]
    r.add("key.raw.lowest", min(raw0), percent(min(raw0), 0), "Lowest match of the four from the public files as they are")
    r.add("key.raw.highest", max(raw0), percent(max(raw0), 0), "Highest match of the four from the public files as they are")
    for x in a["reasons"]:
        r.add(f"key.reason{x['reason']}", x["inspections"], whole(x["inspections"]), f"Inspections: {x['why'][0].lower() + x['why'][1:]}")
    p = a["past_fleets"]
    r.add("key.fleets.same", p["same"] / p["companies"], percent(p["same"] / p["companies"], 0), "Unsafe Driving: match with today's fleet size only")
    r.add("key.fleets.explained", p["explained"] / p["tested"], percent(p["explained"] / p["tested"]), "Unsafe Driving: the rest that some whole number of trucks explains")
    r.add("key.fleets.luck", p["by_luck"] / p["tested"], percent(p["by_luck"] / p["tested"], 0), "The same search with another company's violations")
    four = [b for b in a["buses"] if b["category"] != "unsafe_driving"]
    r.add("key.buses.ranked", sum(b["ranked"] for b in four), whole(sum(b["ranked"] for b in four)), "Bus company percentiles compared, four categories")
    r.add("key.buses.close", sum(b["within_1"] for b in four), whole(sum(b["within_1"] for b in four)), "Of those, within one point")
    r.add("key.buses.alerts", sum(b["alerts"] for b in four), whole(sum(b["alerts"] for b in four)), "Bus company alerts, four categories")
    r.add("key.buses.alerts_matched", sum(b["alerts_matched"] for b in four), whole(sum(b["alerts_matched"] for b in four)), "Of those, flagged by the rebuilt score")
    for i, (name, v) in enumerate(a["broken"].items(), 1):
        r.add(f"key.broken{i}", v["vehicle_maintenance"], percent(v["vehicle_maintenance"], 0), f"Vehicle Maintenance match with a rule broken on purpose: {name}")
    tx = {(x["source"], x["texas"], x["month"]): x["share"] for x in a["texas"]}
    n = sum(x["inspections"] for x in a["texas"] if x["source"] == "agency" and x["texas"] and x["month"] >= "2026-09")
    for key, source, texas, month, what in (
        ("before", "agency", True, "2026-07", "July 2026, Texas, in the score's input"), ("after", "agency", True, "2026-10", "October 2026, Texas, in the score's input"),
        ("public", "public", True, "2026-10", "October 2026, Texas, in the public file"), ("others", "agency", False, "2026-10", "October 2026, other states, in the score's input")):
        r.add(f"key.texas.{key}", tx[source, texas, month], percent(tx[source, texas, month], 0), f"Truck inspections with a violation that counts: {what}")
    r.add("key.texas.inspections", n, whole(n), "Texas truck inspections in the score's input, September to November 26, 2026")
    r.add("key.withheld.placarded", a["withheld_placarded"], percent(a["withheld_placarded"], 0), "Inspections with a placarded load at companies the public inspection file leaves out")
    r.add("key.all.placarded", a["all_placarded"], percent(a["all_placarded"], 0), "The same for everyone")


def look_ahead(r):
    a = totals("look_ahead")
    s = a["scrambled"]
    r.add("check.ahead.inspections", s["inspections"], whole(s["inspections"]), "Look-ahead test: inspections scrambled")
    r.add("check.ahead.crashes", s["crashes"] + s["crashes_held_back"], whole(s["crashes"] + s["crashes_held_back"]), "Look-ahead test: crash records scrambled")
    r.add("check.ahead.fleets", a["scrambled_with_fleets"]["companies"], whole(a["scrambled_with_fleets"]["companies"]), "Look-ahead test: later fleet sizes scrambled, for the companies in check 1")
    moved = sum(v for part in ("forecasts_moved", "scores_moved", "filed_forecasts_moved") for k, v in a[part].items() if k not in ("companies", "in_both"))
    r.add("check.ahead.moved", moved, whole(moved), "Look-ahead test: forecasts or scores that moved")
    b = a["moved_when_the_past_is_scrambled"]
    r.add("check.ahead.past", b["trees"], whole(b["trees"]), "Forecasts that moved when the six months before the date were scrambled too")
    r.add("check.ahead.past_of", b["in_both"], whole(b["in_both"]), "Companies forecast both times in that version")


def parts(r):
    c = totals("categories")
    r.add("category.everyone", c["everyone"] * 100, number(c["everyone"] * 100), "Later crash records per 100 trucks, everyone in the main test")
    for x in c["rows"]:
        k = f"category.{x['category']}"
        r.add(f"{k}.companies", x["companies"], whole(x["companies"]), f"Flagged in {x['category'].replace('_', ' ')}: companies")
        r.add(f"{k}.rate", x["rate"] * 100, number(x["rate"] * 100), "Later crash records per 100 trucks")
        r.add(f"{k}.times", x["against_same_size"], number(x["against_same_size"]), "Crash rate over that of companies the same size")
        r.add(f"{k}.times_range", x["range"], f"{number(x['range'][0])} to {number(x['range'][1])}", "95% range")
        r.add(f"{k}.any", x["share_with_a_crash"], percent(x["share_with_a_crash"], 0), "Companies with a later crash")
    for x in c["filed"]["rows"]:
        r.add(f"category.{x['category']}.times_filed", x["against_same_size"], number(x["against_same_size"]), f"The same for {x['category'].replace('_', ' ')}, fleet size filed before the date")
    for x in c["fitness_by_size"]:
        k = f"category.fitness.{SLUG[x['fleet']]}"
        what = f"Flagged for Driver Fitness, {x['fleet']}{'' if x['fleet'] == '1 truck' else ' trucks'}"
        r.add(f"{k}.companies", x["companies"], whole(x["companies"]), f"{what}: companies")
        r.add(f"{k}.times", x["rate"] / x["everyone"], number(x["rate"] / x["everyone"]), f"{what}: crash rate over everyone that size")
    o = c["approved_own_list"]
    r.add("category.approved.companies", o["companies"], whole(o["companies"]), "Flagged by the approved version: companies")
    r.add("category.approved.both", o["both"] / o["companies"], percent(o["both"] / o["companies"], 0), "Of those, also flagged by the current one")
    r.add("category.approved.share", o["share"], percent(o["share"]), "Share of later crashes at its own flagged list, at its own size")
    r.add("category.approved.rate", o["rate"] * 100, number(o["rate"] * 100), "Later crash records per 100 trucks on that list")
    r.add("category.approved.trucks", o["trucks"], whole(o["trucks"]), "Trucks on that list")
    w = totals("wrong")
    for m, v in w["methods"].items():
        r.add(f"wrong.{m}.all", v["all"]["no_crash"], percent(v["all"]["no_crash"], 0), f"Companies picked by {WHO[m]} with no crash afterward")
        r.add(f"wrong.{m}.one_picks", v["all"]["one_truck_share_of_picks"], percent(v["all"]["one_truck_share_of_picks"], 0), "Picks that are one-truck companies")
        r.add(f"wrong.{m}.one_wrong", v["all"]["one_truck_share_of_wrong"], percent(v["all"]["one_truck_share_of_wrong"], 0), "Picks with no crash that are one-truck companies")
        for name, x in v["by_fleet"].items():
            r.add(f"wrong.{m}.{SLUG[name]}", x["no_crash"], percent(x["no_crash"], 0), f"The same among companies with {name}{'' if name == '1 truck' else ' trucks'}")
    for name, x in w["fleets"].items():
        r.add(f"wrong.everyone.{SLUG[name]}", x["no_crash"], percent(x["no_crash"], 0), f"Everyone with {name}{'' if name == '1 truck' else ' trucks'}: no crash afterward")
        r.add(f"wrong.everyone.{SLUG[name]}_companies", x["companies"], whole(x["companies"]), "Companies of that size")
    k = totals("calibration")
    for m in ("glm", "trees"):
        for x in k[m]:
            r.add(f"model.{m}.tenth{x['tenth']}.expected", x["expected"] * 100, number(x["expected"] * 100), f"{WHO[m]}, group {x['tenth']} of 10: crash records expected per 100 trucks")
            r.add(f"model.{m}.tenth{x['tenth']}.happened", x["happened"] * 100, number(x["happened"] * 100), "What happened")
        t = k[m + "_total"]
        r.add(f"model.{m}.expected", t["expected"], whole(t["expected"]), f"{WHO[m]}: crash records expected in the main test")
        r.add(f"model.{m}.level", t["expected"] / t["happened"] - 1, percent(abs(t["expected"] / t["happened"] - 1)), "How far that is from what happened")


def pricing(r):
    p = totals("relativities")
    r.add("price.base", p["base_rate"] * 100, number(p["base_rate"] * 100), "Crash records per 100 trucks a year for a fleet at every 1.00")
    r.add("price.average", p["average_rate"] * 100, number(p["average_rate"] * 100), "The average company in the year the GLM learned from")
    r.add("price.spread", p["spread"], number(p["spread"], 1), "Spread of crash counts over a Poisson's, used to widen the ranges")
    r.add("price.factors", len(p["factors"]), whole(len(p["factors"])), "Factors in the GLM")
    r.add("price.companies", p["companies"], whole(p["companies"]), "Companies the GLM learned from")
    r.add("price.crashes", p["crashes"], whole(p["crashes"]), "Crash records it learned from")
    for name, fleet in EXAMPLES.items():
        rate = p["base_rate"]
        for f in p["factors"]:
            rate *= {x["level"]: x["relativity"] for x in f["levels"]}[{**BASE, **fleet}[f["factor"]]]
        slug = name.split()[1]
        r.add(f"price.example.{slug}", rate * 100, number(rate * 100), f"{name}, an invented fleet: expected crash records per 100 trucks a year")
        r.add(f"price.example.{slug}_times", rate / p["average_rate"], number(rate / p["average_rate"], 1), "The same against the average company")
    for i, f in enumerate(p["factors"], 1):
        r.add(f"price.f{i}.name", f["factor"], f["factor"], "The factor's name")
        for j, x in enumerate(f["levels"], 1):
            k = f"price.f{i}.l{j}"
            r.add(f"{k}.relativity", x["relativity"], number(x["relativity"]), f"{f['factor']}, {x['level']}")
            r.add(f"{k}.range", [x["low"], x["high"]], "" if x["base"] else f"{number(x['low'])} to {number(x['high'])}", "95% range")
            r.add(f"{k}.trucks", x["trucks"], percent(x["trucks"], 0) if x["trucks"] >= 0.005 else "under 1%", "Share of all trucks")
            r.add(f"{k}.level", x["level"], x["level"], "The level's name")


def plan_rows(r):
    p = totals("planner")
    r.add("planner.hours", p["total_hours"], whole(p["total_hours"]), "Inspector hours in the starting plan")
    r.add("planner.states", p["states"], whole(p["states"]), "States with a limit, counting D.C.")
    r.add("planner.median_hours", planner.MEDIAN_HOURS, str(planner.MEDIAN_HOURS), "Median hours for a full visit on site, 2008-09 field test")
    r.add("planner.focused_hours", planner.BY_KIND["focused_on_site"], number(planner.BY_KIND["focused_on_site"]), "Median hours for a focused visit on site, same test")
    r.add("planner.off_site_hours", planner.BY_KIND["off_site"], number(planner.BY_KIND["off_site"]), "Median hours for an investigation done off site, same test")
    states = planner.last_year().values()
    for k, column, what in (("done", "investigations", "Investigations finished in fiscal 2026"), ("done_full", "full_on_site", "Of those, full visits on site"),
                            ("done_focused", "focused_on_site", "Of those, focused visits on site"), ("done_off_site", "off_site", "Of those, done off site")):
        r.add(f"planner.{k}", sum(x[column] for x in states), whole(sum(x[column] for x in states)), what)

    def one(k, d, what):
        r.add(f"planner.{k}.visits", d["visits"], whole(d["visits"]), f"{what}: visits")
        r.add(f"planner.{k}.expected", d["expected"], whole(d["expected"]), f"{what}: crash records expected at companies visited")
        r.add(f"planner.{k}.crashes", d["crashes"], whole(d["crashes"]), f"{what}: crash records that happened there")
        r.add(f"planner.{k}.share", d["share"], percent(d["share"]), f"{what}: the same as a share of all later crash records")
        r.add(f"planner.{k}.against", d["expected"] / p["best"]["expected"] - 1, percent(abs(d["expected"] / p["best"]["expected"] - 1)), f"{what}: expected crashes against the starting plan")
        by_fleet(f"planner.{k}", d, what)

    def by_fleet(k, d, what):
        for g, slug in zip(d["groups"], ("s1", "s5", "s20", "s100", "s1000")):
            r.add(f"{k}.{slug}", g["visits"], "too few to show" if g["visits"] is None else whole(g["visits"]), f"{what}: visits to companies with {g['fleet']} trucks")

    one("best", p["best"], "The starting plan")
    r.add("planner.best.states_full", p["best"]["states_full"], whole(p["best"]["states_full"]), "States at their limit in the starting plan")
    for name, d in p["lists"].items():
        one(f"list_{name}", d, {"current": "Down the government's list", "approved": "Down the approved version's list", "biggest": "The biggest fleets, by trucks per hour, with no score",
                                "current_biggest": "Companies the government's score flags, by trucks per hour", "simple": "Down the simple rule's list, by crashes per hour",
                                "trees_rate": "Down the model's list, by crashes per truck", "trees_total": "Down the model's list, by crashes per company",
                                "trees_per_hour": "Down the model's list, by crashes per hour"}[name])
    for name, d in p["limits"].items():
        one("without_" + {"no state limits": "states", "no fleet-size floor": "floor", "neither": "either"}[name], d, f"With {name if name != 'neither' else 'neither limit'}")
    for i, d in enumerate(p["grid"]):
        s = d["setting"]
        what = f"Visit time {s['hours']}, {s['total']:.0%} of the hours, room {'any' if s['room'] is None else format(s['room'], '.0%')}, floor {s['floor']:.0%}"
        r.add(f"planner.grid{i}.crashes", d["crashes"], whole(d["crashes"]), f"{what}: crash records that happened at companies visited")
        r.add(f"planner.grid{i}.share", d["share"], percent(d["share"]), f"{what}: as a share of all of them")
        r.add(f"planner.grid{i}.visits", d["visits"], whole(d["visits"]), f"{what}: visits")
        by_fleet(f"planner.grid{i}", d, what)
    r.add("planner.settings", len(p["grid"]), whole(len(p["grid"])), "Settings the planner page can show")
    assert all(d["finished"] for d in p["grid"])
    worst = max(d["gap"] for d in p["grid"])
    r.add("planner.worst_gap", worst, percent(max(worst, 0), 2), "The most any plan could still be improved, as proved by the solver")


def data(r):
    m = {f["file"]: f for f in json.loads((ROOT / "docs" / "data_manifest.json").read_text())["files"]}
    for name in ("inspections", "violations", "crashes", "companies", "units", "sms_inspections"):
        r.add(f"data.{name}", m[name]["rows"], whole(m[name]["rows"]), f"Rows saved: {name.replace('_', ' ')}")
        r.add(f"data.{name}_million", m[name]["rows"], millions(m[name]["rows"], 1), f"Rows saved: {name.replace('_', ' ')}")
    total = sum(f["rows"] for f in m.values())
    r.add("data.rows_million", total, millions(total, 1), "Rows saved in all files")


def rules(r):
    """Settings that were fixed, and figures from other people's work. Each one is typed here once."""
    for key, text, note in (
        ("rule.version", "3.21", "Version of the score in use, June 2026"), ("rule.close", "0.01", "How close a measure has to be to count as a match"),
        ("rule.bands", "15", "Fleet-size bands"), ("rule.draws", "1,000", "Resamples behind each range"),
        ("rule.big", "60,000", "Entries over this many trucks are left out of the main result"),
        ("rule.few", "20 companies or 5 crashes", "Smaller groups aren't shown"), ("rule.python", "3.14", "Python version"),
        ("rule.learned", "2024 to 2025", "Years the pricing table learned from"),
        ("rule.dates", "2018, 2025, 2026, December 1, December 29, 2026, September 30, March 1, June 1", "Dates of the files, forecasts and counts"),
        ("rule.sizes", "1 to 4, 5 to 19, 20 to 99, 100 to 999, 1,000 or more, 2 to 4", "Fleet-size groups"),
        ("rule.texas", "August 6, September 1", "Dates in the Texas records"),
        ("source.gao", "2014, GAO-14-114", "The Government Accountability Office's report"), ("source.atri", "2012", "The American Transportation Research Institute's study"),
        ("source.academies", "2017", "The National Academies' review"), ("source.visits", "2008, 2009", "Years of the field test the visit time comes from"),
        ("source.range", "95%", "Every range is a 95% one"), ("price.example_step", "1.20, 20%", "How to read a factor"), ("price.one", "1.00", "The level a factor is measured from"),
    ):
        r.add(key, text, text, note)
    for name, what in (("total", "total hours against last year"), ("room", "how far a state can go over last year"), ("floor", "least share of hours for each fleet size")):
        text = ", ".join("no limit" if x is None else f"{x:.0%}" for x in GRID[name])
        r.add(f"rule.planner_{name}", text, text, f"Planner settings: {what}")
    run = totals("run")
    r.add("run.minutes", run["seconds"] / 60, number(run["seconds"] / 60, 0), "Minutes to rebuild everything from the saved files")
    r.add("run.peak_gb", run["peak_gb"], number(run["peak_gb"], 1), "Most memory any step used, GB")


def build():
    r = Registry()
    rules(r)
    data(r)
    answer_key(r)
    contests(r)
    look_ahead(r)
    parts(r)
    plan_rows(r)
    pricing(r)
    return r


def main():
    r = build()
    r.save()
    print(len(r.rows), "numbers registered")


if __name__ == "__main__":
    main()
