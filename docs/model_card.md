# Model card: which trucking companies to check first

**Purpose.** Rank interstate trucking companies by expected crash records per truck, so a fixed number of checks goes to the companies with the highest crash risk. It was built as a test of the government's safety score.

**Owner and version.** Alex Allen, December 2026. The methods were frozen at commit `5220d55`, and `docs/freeze.json` has their fingerprint.

**Data.** Public files from the Federal Motor Carrier Safety Administration, saved December 29, 2026: 8.3 million inspections, 13.7 million violations and 1.7 million crash records since 2018. An inspection, violation or crash record counts on a date only if it had arrived by then. Fleet size, mileage and cargo come from today's company file.

**Who's in it.** Companies registered for interstate work with at least one truck and an inspection in the past year. 266,348 companies in the main test.

**Method.** Boosted trees (LightGBM, Poisson, log trucks as the offset). It learns from records a year before the forecast date and the crash records in the year between. Inputs are fleet size and type, cargo, inspections, violations, past crashes, trucks seen at inspections, miles and company age. Home state, country, names and ownership are left out. A Poisson GLM with 14 banded factors is kept beside it as the version that's easier to explain.

**Performance.** Share of later crashes at the companies picked, with the same trucks in each fleet-size band.

| | Government's score | GLM | Boosted trees | Trees' lead, points |
|---|---|---|---|---|
| Main test, December 2025 to September 2026 | 40.4% | 55.1% | 56.6% | 16.2 (14.5 to 17.5) |
| Fleet size filed before the test | 37.5% | 49.0% | 50.5% | 13.1 (11.1 to 14.8) |
| October 2026, held back | 39.9% | 53.0% | 54.8% | 14.8 (12.9 to 16.4) |

The trees expected 72,692 crash records in the main test and 78,724 happened, so the level was off by 7.7%.

**Checks.** 22 repeats of the main comparison, a look-ahead test that moved 0 forecasts, and a match of the rebuilt score with the published one. All of them are on the method page.

**Limits.**
- Crash records don't show fault.
- More than half of the lead is how far trucks drive. Its picks drive 49% more miles per truck than the government's, and had 0.438 crash records per million miles against 0.479. Among fleets with about the same miles per truck, the lead is 7.4 points.
- Fleet sizes are self-reported and only today's are public.
- It leads by the least among companies with one to four trucks, 5.9 points.
- 67% of the companies it picks had no crash record in the ten months that followed.
- The public files don't say when a crash was ruled not preventable, so some rulings may be from after the forecast date. Without any of them the lead is 15.9 points.
- It learned from one year, so it hasn't been tested through a recession or a rule change.

**Don't use it for** deciding fault, hiring or firing a carrier, setting a premium, or publishing a ranking of companies by name. It can say who to look at sooner. It can't say what an inspector will find.
