# Truck safety score

**With the same number of trucks checked, companies my model picked had {{ n("main.trees.round") }} of later crashes. Companies the government's score picked had {{ n("main.current.round") }}.**

More than half of that gap is mileage. My model's picks drive {{ n("miles.trees.more") }} more miles per truck, and per mile they had fewer crashes than the government's. Among fleets that drive about the same, my model still leads, {{ n("check.same_mileage.trees.round") }} to {{ n("check.same_mileage.current.round") }}.

![Share of later crashes at the companies each method picked](docs/finding.svg)

The U.S. government scores trucking companies from roadside inspections and crash reports, and uses the score to decide which ones to look at. I rebuilt that score in SQL from the public records and checked it against the government's own numbers. Then I tested it on the crashes that came after, next to a simple rule and two models built from the same records.

The pages: **{{ url }}**

## Results

Forecasts made December 1, 2025, and crashes counted from then to September 30, 2026. Every method picks the same number of trucks in each fleet-size band, {{ n("main.picked_part") }} of the {{ n("main.trucks_million") }} trucks in the test.

| Method | Share of later crashes (95% range) | Lead, points (95% range) | Crash records per 100 trucks |
|---|---|---|---|
{% for m, name in methods.items() %}
| {{ name }} | {{ n("main." ~ m ~ ".share") }} ({{ n("main." ~ m ~ ".range") }}) | {% if m != "current" %}{{ n("main." ~ m ~ ".lead") }} ({{ n("main." ~ m ~ ".lead_range") }}){% endif %} | {{ n("main." ~ m ~ ".rate") }} |
{% endfor %}

- A random list would have {{ n("main.chance") }}.
- The approved new version of the score, which isn't in use yet, does about the same as the current one.
- October 2026 was held back until every method was frozen and then scored once: {{ n("october.trees.share") }} for the trees and {{ n("october.current.share") }} for the government's score, a lead of {{ n("october.trees.lead") }} points ({{ n("october.trees.lead_range") }}).
- Among fleets that drive about the same, the lead is {{ n("check.same_mileage.trees.lead") }} points ({{ n("check.same_mileage.trees.lead_range") }}). Per million miles, the trees' picks had {{ n("miles.trees.rate") }} crash records and the government's had {{ n("miles.current.rate") }}.
- The trees lead in {{ n("check.ahead_in") }} of {{ n("check.count") }} checks, by at least {{ n("check.smallest_lead") }} points. With the same miles and the lists in the same order, they trail by {{ n("check.behind") }}.

## Does the rebuilt score match?

From the government's own input files, {{ n("key.input.matched") }} of {{ n("key.input.compared") }} published measures match within 0.01 in four categories. From the public inspection files, which past dates need, {{ n("key.raw.lowest") }} to {{ n("key.raw.highest") }} match, and the method page counts the differences by cause. The government doesn't publish its measures for crash history or Hazardous Materials, so I couldn't check those two.

## The main limits

- A crash record doesn't say who was at fault. This counts crashes at the companies picked, and it doesn't show that a visit prevents one.
- Most companies on any list had no crash afterward, {{ n("main.trees.none_round") }} of them for the trees.
- Fleet sizes are the ones on file today. Among companies that had filed theirs before the test, the lead is {{ n("check.filed.trees.lead") }} points ({{ n("check.filed.trees.lead_range") }}).
- I'd seen a rough version of the main result before writing the plan. October 2026 is the clean test.
- For companies with one to four trucks the simple rule does no better than the government's score. The trees lead there by {{ n("size.s1.trees.lead") }} points.

## Where to look

- [The plan](docs/plan.md), written before any model was fit, with every change since
- [The scoring rules in SQL](sql/README.md), one file per category with page references
- [The model card](docs/model_card.md), one page
- [Everything I tried](docs/tried.md), kept or not
- [Every number](RESULTS.md) used here. The build stops if a page shows one that isn't there

## Run it

You need Python 3.14.

```
pip install -e ".[dev]" -c constraints.txt
python -m pytest
python -m tss site
```

The tests use made-up companies and the pages build from saved totals, so neither needs a download. To rebuild everything, `python -m tss.download 2026-12-29` saves the files and `python -m tss build` makes every table and page. The test that scrambles the future is on its own, `python -m tss.look_ahead`, because it needs more memory and time than the rest. The government drops its oldest inspections as new ones arrive, so a later download won't give exactly these numbers. On my laptop the tables took {{ n("run.minutes") }} minutes and up to {{ n("run.peak_gb") }} GB of memory, and the pages took under a minute more.

No company is named anywhere here. The files with company numbers aren't in the repository, and a test looks for any that slip in.
