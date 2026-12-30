# Truck safety score

**With the same number of trucks checked, companies my model picked had {{ n("main.trees.round") }} of later crashes. Companies the government's score picked had {{ n("main.current.round") }}.**

More than half of that gap is mileage. My model's picks drive {{ n("miles.trees.more") }} more miles per truck, and per mile they had fewer crashes than the government's. Among fleets that drive about the same, my model still leads, {{ n("check.same_mileage.trees.round") }} to {{ n("check.same_mileage.current.round") }}.

![Share of later crashes at the companies each method picked](docs/finding.svg)

The U.S. government scores trucking companies from roadside inspections and crash reports to decide which ones to look at. I rebuilt that score in SQL from public records, then tested it on the crashes that came after, next to a simple rule and two models built from the same records.

The pages: **{{ url }}**

## Results

Forecasts made December 1, 2025, and crashes counted through September 30, 2026. Every method picks the same number of trucks in each fleet-size band, {{ n("main.picked_part") }} of the {{ n("main.trucks_million") }} trucks in the test. A random list would have {{ n("main.chance") }} of the crashes.

| Method | Share of later crashes (95% range) | Lead, points (95% range) | Crash records per 100 trucks |
|---|---|---|---|
{% for m, name in methods.items() %}
| {{ name }} | {{ n("main." ~ m ~ ".share") }} ({{ n("main." ~ m ~ ".range") }}) | {% if m != "current" %}{{ n("main." ~ m ~ ".lead") }} ({{ n("main." ~ m ~ ".lead_range") }}){% endif %} | {{ n("main." ~ m ~ ".rate") }} |
{% endfor %}

- October 2026 was held back until every method was frozen, then scored once. The trees led by {{ n("october.trees.lead") }} points ({{ n("october.trees.lead_range") }}).
- The trees lead in {{ n("check.ahead_in") }} of {{ n("check.count") }} checks, by at least {{ n("check.smallest_lead") }} points. When every list gets the same miles in place of the same trucks, they trail by {{ n("check.behind") }}.
- From the government's own input files, the rebuilt score matches {{ n("key.input.matched") }} of {{ n("key.input.compared") }} published measures in four categories. Past dates need the public files, where {{ n("key.raw.lowest") }} to {{ n("key.raw.highest") }} match.

## The main limits

- A crash record doesn't say who was at fault, and nothing here shows that a visit prevents one.
- {{ n("main.trees.none_round") }} of the companies the trees picked had no crash afterward.
- Fleet sizes are the ones on file today. Among companies that filed theirs before the test, the lead is {{ n("check.filed.trees.lead") }} points ({{ n("check.filed.trees.lead_range") }}).
- I'd seen a rough version of the main result before writing the plan. October is the clean test.
- The government doesn't publish its measures for crash history or Hazardous Materials, so I couldn't check those two.

## Where to look

[The plan](docs/plan.md) and every change to it, [the scoring rules](sql/README.md), [the model card](docs/model_card.md), [everything I tried](docs/tried.md), and [every number](RESULTS.md) used here.

## Run it

You need Python 3.14. The tests use made-up companies and the pages build from saved totals, so neither needs a download.

```
pip install -e ".[dev]" -c constraints.txt
python -m pytest
python -m tss site
```

To rebuild everything, `python -m tss.download 2026-12-29` saves the files and `python -m tss build` makes every table and page. On my laptop the tables took {{ n("run.minutes") }} minutes and up to {{ n("run.peak_gb") }} GB of memory, and the pages took under a minute more. `python -m tss.look_ahead` runs the look-ahead test on its own. A later download won't give exactly these numbers, because the government drops old inspections.

No company is named anywhere here, and a test looks for any identifier that slips in.
