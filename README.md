# Truck safety score

**With the same number of trucks checked, companies my model picked had 57% of later crashes. Companies the government's score picked had 40%.**

More than half of that gap is mileage. My model's picks drive 49% more miles per truck, and per mile they had fewer crashes than the government's. Among fleets that drive about the same, my model still leads, 47% to 40%.

![Share of later crashes at the companies each method picked](docs/finding.svg)

The U.S. government scores trucking companies from roadside inspections and crash reports, and uses the score to decide which ones to look at. I rebuilt that score in SQL from the public records and checked it against the government's own numbers. Then I tested it on the crashes that came after, next to a simple rule and two models built from the same records.

The pages: **https://alexanderallen7.github.io/truck-safety-score/**

## Results

Forecasts made December 1, 2025, and crashes counted from then to September 30, 2026. Every method picks the same number of trucks in each fleet-size band, 30% of the 4.7 million trucks in the test.

| Method | Share of later crashes (95% range) | Lead, points (95% range) | Crash records per 100 trucks |
|---|---|---|---|
| Government's score | 40.4% (38.4 to 42.3%) |  | 2.27 |
| Approved new version | 40.9% (38.3 to 42.9%) | 0.5 (-1.5 to 1.9) | 2.30 |
| Simple rule | 52.6% (50.4 to 54.2%) | 12.2 (10.5 to 13.6) | 2.96 |
| GLM | 55.1% (52.9 to 56.5%) | 14.7 (12.9 to 15.9) | 3.10 |
| Boosted trees | 56.6% (54.5 to 58.0%) | 16.2 (14.5 to 17.5) | 3.18 |

- A random list would have 27.0%.
- The approved new version of the score, which isn't in use yet, does about the same as the current one.
- October 2026 was held back until every method was frozen and then scored once: 54.8% for the trees and 39.9% for the government's score, a lead of 14.8 points (12.9 to 16.4).
- Among fleets that drive about the same, the lead is 7.4 points (6.6 to 8.0). Per million miles, the trees' picks had 0.438 crash records and the government's had 0.479.
- The trees lead in 21 of 22 checks, by at least 7.4 points. With the same miles and the lists in the same order, they trail by 2.6.

## Does the rebuilt score match?

From the government's own input files, 698,987 of 698,987 published measures match within 0.01 in four categories. From the public inspection files, which past dates need, 90% to 97% match, and the method page counts the differences by cause. The government doesn't publish its measures for crash history or Hazardous Materials, so I couldn't check those two.

## The main limits

- A crash record doesn't say who was at fault. This counts crashes at the companies picked, and it doesn't show that a visit prevents one.
- Most companies on any list had no crash afterward, 67% of them for the trees.
- Fleet sizes are the ones on file today. Among companies that had filed theirs before the test, the lead is 13.1 points (11.1 to 14.8).
- I'd seen a rough version of the main result before writing the plan. October 2026 is the clean test.
- For companies with one to four trucks the simple rule does no better than the government's score. The trees lead there by 5.9 points.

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

The tests use made-up companies and the pages build from saved totals, so neither needs a download. To rebuild everything, `python -m tss.download 2026-12-29` saves the files and `python -m tss build` makes every table and page. The test that scrambles the future is on its own, `python -m tss.look_ahead`, because it needs more memory and time than the rest. The government drops its oldest inspections as new ones arrive, so a later download won't give exactly these numbers. On my laptop the tables took 13 minutes and up to 5.5 GB of memory, and the pages took under a minute more.

No company is named anywhere here. The files with company numbers aren't in the repository, and a test looks for any that slip in.
