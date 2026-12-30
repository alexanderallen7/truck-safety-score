# Truck safety score

**With the same number of trucks checked, companies my model picked had 57% of later crashes. Companies the government's score picked had 40%.**

More than half of that gap is mileage. My model's picks drive 49% more miles per truck, and per mile they had fewer crashes than the government's. Among fleets that drive about the same, my model still leads, 47% to 40%.

![Share of later crashes at the companies each method picked](docs/finding.svg)

The U.S. government scores trucking companies from roadside inspections and crash reports to decide which ones to look at. I rebuilt that score in SQL from public records, then tested it on the crashes that came after, next to a simple rule and two models built from the same records.

The pages: **https://alexanderallen7.github.io/truck-safety-score/**

## Results

Forecasts made December 1, 2025, and crashes counted through September 30, 2026. Every method picks the same number of trucks in each fleet-size band, 30% of the 4.7 million trucks in the test. A random list would have 27.0% of the crashes.

| Method | Share of later crashes (95% range) | Lead, points (95% range) | Crash records per 100 trucks |
|---|---|---|---|
| Government's score | 40.4% (38.4 to 42.3%) |  | 2.27 |
| Approved new version | 40.9% (38.3 to 42.9%) | 0.5 (-1.5 to 1.9) | 2.30 |
| Simple rule | 52.6% (50.4 to 54.2%) | 12.2 (10.5 to 13.6) | 2.96 |
| GLM | 55.1% (52.9 to 56.5%) | 14.7 (12.9 to 15.9) | 3.10 |
| Boosted trees | 56.6% (54.5 to 58.0%) | 16.2 (14.5 to 17.5) | 3.18 |

- October 2026 was held back until every method was frozen, then scored once. The trees led by 14.8 points (12.9 to 16.4).
- The trees lead in 21 of 22 checks, by at least 7.4 points. When every list gets the same miles in place of the same trucks, they trail by 2.6.
- From the government's own input files, the rebuilt score matches 698,987 of 698,987 published measures in four categories. Past dates need the public files, where 90% to 97% match.

## The main limits

- A crash record doesn't say who was at fault, and nothing here shows that a visit prevents one.
- 67% of the companies the trees picked had no crash afterward.
- Fleet sizes are the ones on file today. Among companies that filed theirs before the test, the lead is 13.1 points (11.1 to 14.8).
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

To rebuild everything, `python -m tss.download 2026-12-29` saves the files and `python -m tss build` makes every table and page. On my laptop the tables took 13 minutes and up to 5.5 GB of memory, and the pages took under a minute more. `python -m tss.look_ahead` runs the look-ahead test on its own. A later download won't give exactly these numbers, because the government drops old inspections.

No company is named anywhere here, and a test looks for any identifier that slips in.
