# Model card: which trucking companies to check first

**Purpose.** Rank interstate trucking companies by expected crash records per truck, so a fixed number of checks goes to the companies with the highest crash risk. It was built as a test of the government's safety score.

**Owner and version.** Alex Allen, December 2026. The methods were frozen at commit `{{ n("october.commit") }}`, and `docs/freeze.json` has their fingerprint.

**Data.** Public files from the Federal Motor Carrier Safety Administration, saved December 29, 2026: {{ n("data.inspections_million") }} inspections, {{ n("data.violations_million") }} violations and {{ n("data.crashes_million") }} crash records since 2018. An inspection, violation or crash record counts on a date only if it had arrived by then. Fleet size, mileage and cargo come from today's company file.

**Who's in it.** Companies registered for interstate work with at least one truck and an inspection in the past year. {{ n("main.companies") }} companies in the main test.

**Method.** Boosted trees (LightGBM, Poisson, log trucks as the offset). It learns from records a year before the forecast date and the crash records in the year between. Inputs are fleet size and type, cargo, inspections, violations, past crashes, trucks seen at inspections, miles and company age. Home state, country, names and ownership are left out. A Poisson GLM with {{ n("price.factors") }} banded factors is kept beside it as the version that's easier to explain.

**Performance.** Share of later crashes at the companies picked, with the same trucks in each fleet-size band.

| | Government's score | GLM | Boosted trees | Trees' lead, points |
|---|---|---|---|---|
| Main test, December 2025 to September 2026 | {{ n("main.current.share") }} | {{ n("main.glm.share") }} | {{ n("main.trees.share") }} | {{ n("main.trees.lead") }} ({{ n("main.trees.lead_range") }}) |
| Fleet size filed before the test | {{ n("check.filed.current.share") }} | {{ n("check.filed.glm.share") }} | {{ n("check.filed.trees.share") }} | {{ n("check.filed.trees.lead") }} ({{ n("check.filed.trees.lead_range") }}) |
| October 2026, held back | {{ n("october.current.share") }} | {{ n("october.glm.share") }} | {{ n("october.trees.share") }} | {{ n("october.trees.lead") }} ({{ n("october.trees.lead_range") }}) |

The trees expected {{ n("model.trees.expected") }} crash records in the main test and {{ n("main.crashes") }} happened, so the level was off by {{ n("model.trees.level") }}.

**Checks.** {{ n("check.count") }} repeats of the main comparison, a look-ahead test that moved {{ n("check.ahead.moved") }} forecasts, and a match of the rebuilt score with the published one. All of them are on the method page.

**Limits.**
- Crash records don't show fault.
- More than half of the lead is how far trucks drive. Its picks drive {{ n("miles.trees.more") }} more miles per truck than the government's, and had {{ n("miles.trees.rate") }} crash records per million miles against {{ n("miles.current.rate") }}. Among fleets with about the same miles per truck, the lead is {{ n("check.same_mileage.trees.lead") }} points.
- Fleet sizes are self-reported and only today's are public.
- It leads by the least among companies with one to four trucks, {{ n("size.s1.trees.lead") }} points.
- {{ n("main.trees.none_round") }} of the companies it picks had no crash record in the ten months that followed.
- The public files don't say when a crash was ruled not preventable, so some rulings may be from after the forecast date. Without any of them the lead is {{ n("check.no_rulings.trees.lead") }} points.
- It learned from one year, so it hasn't been tested through a recession or a rule change.

**Don't use it for** deciding fault, hiring or firing a carrier, setting a premium, or publishing a ranking of companies by name. It can say who to look at sooner. It can't say what an inspector will find.
