# Analysis plan

Written on December 29, 2026, before any model was fit in this repository. The question, the main measure, the
test dates, the checks and the rules for deciding are fixed here. Anything changed later goes in the log at the
end with its date and reason, and a change made after seeing a result says so.

## 1. The question

The Federal Motor Carrier Safety Administration scores trucking companies from roadside inspections and crash
reports, and uses the score to decide which ones to look at. **Can the same public records point inspectors to
the right companies better than that score does?**

"Better" means this: send inspectors to the same number of trucks, in the same mix of fleet sizes, and count how
many of the crashes that came afterward were at the companies on each list.

A crash record doesn't say who was at fault. Nothing here measures fault, and nothing here shows that a visit
prevents a crash.

## 2. What had already been seen

I ran a rough version of this test twice on December 29, 2026, before writing the plan. It used a forecast date of
December 1, 2025 and crashes from then to September 30, 2026, so **those months aren't a clean test for me.** What
I saw:

| Rough test, same trucks in each fleet-size band | Share of later crashes (95% range) | Per 100 trucks | Per million miles |
|---|---|---|---|
| Current score, rebuilt | 36.8% (34.9 to 38.5) | 2.48 | 0.502 |
| Simple rule | 48.2% (46.7 to 50.2) | 3.27 | 0.597 |
| LightGBM, first settings tried | 51.8% (50.0 to 53.8) | 3.50 | 0.664 |

- 267,324 companies, 4,717,970 trucks and 78,698 crash records. The model's lead was 12.7 to 17.5 points.
- By fleet size (current score, simple rule, model): 1 to 4 trucks 22.8, 22.2 and 27.2%. 5 to 19 trucks 36.5, 38.0
  and 45.4%. 20 to 99 trucks 42.4, 49.9 and 53.9%. 100 to 999 trucks 44.4, 59.6 and 61.8%. 1,000 or more 29.1, 60.1
  and 60.3%.
- In a second run with a looser hazmat rule the lead was about 15 points for everyone, 12.2 where the fleet size was
  filed before the forecast date, 13.1 where it fit the trucks seen at inspections, 12.3 with both, and 14.1 to 16.3
  in each of three stretches of the crash period.
- By category, crashes per 100 trucks at the companies flagged, against 1.62 for all interstate companies: Unsafe
  Driving 4.12, Crash 3.44, Hours of Service 2.93, Vehicle Maintenance 2.18, Controlled Substances 1.72, Driver
  Fitness 0.94.

**Crashes from October 1, 2026 on had not been looked at.** They are locked away in the code (section 6).

## 3. The data

All of it is on data.transportation.gov, where the agency publishes it as public access data. It was saved on
December 29, 2026. `docs/data_manifest.json` has the row counts, date ranges and SHA-256 of every file.

| File | What it gives |
|---|---|
| Vehicle Inspection File | One row per roadside inspection. Three years, and the oldest days drop off as new ones arrive |
| Vehicle Inspections and Violations | Every violation written up at those inspections |
| Inspections Per Unit | The trucks and trailers seen, by VIN |
| Crash File | One row per truck per crash, with the date each record arrived |
| Company Census File | Fleet size, vehicle types, drivers, cargo and mileage, as of today only |
| SMS input files | The government's own scoring input for the last 24 months |
| SMS AB PassProperty | The government's published measures. The answer key |
| SMS AB Pass | The same for bus companies, with percentiles and alerts, which are still public for them |

Names, addresses, phone numbers and plates were never downloaded. Company numbers and VINs were, and they stay on my
laptop. No result is shown for a group with fewer than 20 companies or 5 crashes.

I looked for past copies of the monthly files, which would show fleet sizes as they stood at the time. The government
site only keeps the current month, and the Internet Archive refuses automated requests, so I didn't get any.

## 4. Who is in the test

On each forecast date: companies registered for interstate work, with at least one truck on file, and at least one
inspection in the year before the date that had been recorded by the date. Entries reporting more than 60,000 trucks
are left out of the main result and put back in a check, because one of them can move it alone.

A company that has since closed is missing from the inspection file. That is a flaw in the main group, and check 5
deals with it.

## 5. Main measure

**The share of later crashes at the companies a method picks, when every method picks the same number of trucks in
each fleet-size band as the current score flags.**

- *Later crashes:* crash records dated on or after the forecast date, counted once per truck in the crash.
- *Bands* end at 1, 2, 3, 5, 8, 12, 20, 35, 60, 100, 200, 500, 1,000 and 2,500 trucks, with one more above that.
- *Flagged* means at or over the government's cutoff in any of the seven categories.
- *Picking:* inside a band, each method ranks companies by expected crashes per truck and goes down its list until
  it has the trucks the current score flagged. The last company on a list counts in part, so the totals are equal.
- *The approved version* ranks companies by how far their worst category is over its cutoff, which gives back its
  own flagged companies first. Its own flagged list, at its own size, is reported too.
- *Second measure:* the same contest with miles in place of trucks, for companies with a usable mileage report.
  Crashes per 100 trucks and per million miles are shown for every method.
- *Ranges* are 95%, from 1,000 resamples of whole companies with the picks made again each time. They don't include
  the luck in fitting a model.

## 6. Dates

| | Forecast date | Crashes counted | Use |
|---|---|---|---|
| Earlier period | December 1, 2024 | December 2024 to November 2025 | All choices about methods |
| Main test | December 1, 2025 | December 2025 to September 2026 | Scored once, after the choices |
| Second date | March 1, 2026 | March to September 2026 | Spread |
| Third date | June 1, 2026 | June to September 2026 | Spread |
| **Held back** | October 1, 2026 | October 2026 | Scored once, after everything is frozen |

A model for a forecast date learns from a snapshot one year earlier and the crashes in the year between, using only
crash records that had arrived by the forecast date.

The code refuses to load crashes dated October 1, 2026 or later until `docs/freeze.json` exists. That file records
the commit and the fingerprint of the method settings.

## 7. Methods

1. **Current score.** Version 3.21, rebuilt in SQL from the government's document. Violation codes count only from
   the monthly run they were added in. Results of investigations aren't public for past dates, so they're left out.
2. **Approved version.** From the November 2024 Federal Register notice and its supporting document.
3. **Simple rule.** Past crashes per truck, pulled toward the average: (past crashes + k x average rate) / (trucks +
   k).
4. **GLM.** Poisson or negative binomial with log trucks as the offset. This is the form insurers file.
5. **Boosted trees.** LightGBM with a Poisson objective and the same offset.

Models never see the company's home state, its country, or anything that hints at who owns it.

**Choosing.** All choices use the earlier period, with companies kept whole across five folds. A change to a model is
kept only if it raises the main measure there and the 95% range of the gain stays above zero. `docs/tried.md` lists
everything tried, kept or not.

**Which method leads.** The simplest one within 1 point of the best on the main measure, in the order simple rule,
GLM, boosted trees.

## 8. Checks

Each one repeats the main comparison.

1. Only companies whose fleet size on file was filed before the forecast date. The census shows today's fleet, so for
   the rest the fleet size comes from the future. **Reported beside the main result everywhere.**
2. Only companies whose fleet size fits the number of different trucks seen at inspections: no more than 25% more
   trucks seen than reported, and not 200 or more trucks with fewer than one in 50 seen.
3. Both.
4. Crashes in each part of the period on their own.
5. Closed companies put back, from the government's scoring input, which still has them.
6. The entries over 60,000 trucks put back.
7. Crashes later ruled not preventable taken out.
8. Crashes with an injury or a death only.
9. The same trucks in each state as well as each band, since states inspect and report at different rates.
10. Models with nothing about how often a company is inspected, because that partly measures miles.
11. **Look-ahead.** Everything dated on or after the forecast date is scrambled and the forecasts are made again. None
    may move. For the companies in check 1, census rows filed since then are scrambled too.

**Stopping rule.** If the lead over the current score is under 5 points in checks 1 to 3, or its range reaches zero, I
stop before building pages and change the title and the framing.

## 9. The answer key

Rebuilding is checked before any past date is run.

1. From the government's input files, measures within 0.01 of the published ones for at least 99.9% of companies in
   Hours of Service, Vehicle Maintenance, Driver Fitness and Controlled Substances.
2. The same from the raw inspection and violation files, with each kind of mismatch explained and counted.
3. Unsafe Driving both ways. It divides by the average of three past fleet sizes, and only today's is published.
4. Percentiles and alerts against the published ones for bus companies, which are ranked together with everyone else.

## 10. The planner and the pricing example

The planner picks which companies to visit with a fixed amount of inspector time, a limit in each state, and a floor
for every fleet-size group. It maximizes expected crashes at the companies visited. Visit times and state limits come
from published figures where there are any and are labeled as assumptions where there aren't. The pricing example shows
the GLM as a table of relativities on invented fleets, with no premiums, because there is no claims data here.

## 11. Changes to this plan

| # | Date | Before or after a result | What changed and why |
|---|---|---|---|
| 1 | December 29, 2026 | Before | The rules file for this project listed no public percentiles. Bus companies' percentiles are public, so check 4 of section 9 was added |
| 2 | December 29, 2026 | Before | The server drops long downloads, so big files are read in pieces by month and each piece is checked against the server's count. The site answers from two copies, one a day behind the other, so a few pieces can be a day older than the rest |
| 3 | December 29, 2026 | Before | Crash records before 2018 were left on the server. Nothing here looks back further than five years |
| 4 | December 29, 2026 | Before | Court results on tickets were added to the files saved, because the score drops a violation when its ticket was dismissed |
| 5 | December 29, 2026 | Before | Inspections start on December 29, 2023, which is 338 days before the first forecast date. Models look back 338 days on every date, so a count means the same thing when a model learns and when it's used. The current score still uses everything it can, up to its own 24 months. On the earlier period that is only 11 months, so the current score is weaker there than it would be in practice. That period is used only for choices about the other methods |
| 6 | December 29, 2026 | Before | For check 1, the models also learn only from companies whose fleet size was filed before the forecast date. With that, nothing in the forecast comes from later, and check 11 scrambles the later fleet sizes too |
| 7 | December 29, 2026 | Before | The approved version's list of violation groups is from June 2022. 91 codes added since then aren't in it. 82 get the group of the code most like theirs and 9 were placed by hand. `inputs/approved_violation_groups.csv` marks each one |
| 8 | December 29, 2026 | Before | Earlier public tests of older versions exist: the agency's own (2014, on version 3.0) and one inside a GAO report (GAO-14-114, 2014). What wasn't found is a public test of the version in use now |
| 9 | December 29, 2026 | After comparing with the answer key, before any forecast | The agency rounds average trucks to two decimals before dividing, and a company registered in the past 18 months averages only the dates it existed for. The methodology mentions neither. Both came out of the published measures |
| 10 | December 29, 2026 | After comparing with the answer key, before any forecast | The public file doesn't say which violations a crash caused. The agency leaves out 73% of vehicle violations found right after a crash and keeps 90% or more of driver ones, so the version built from raw files leaves out the vehicle and hazmat ones and keeps the rest |
| 11 | December 29, 2026 | After comparing with the answer key, before any forecast | Ticket results are applied from the day they were recorded: dismissed drops the violation, and a lesser conviction sets its weight to 1 |
| 12 | December 29, 2026 | After comparing with the answer key, before any forecast | 4,108 companies have none of their scored inspections in the public file, though their crashes are there. About 3,400 have closed since. The other 707 are missing from the public company file too, and are mostly hazmat haulers. Check 5 puts both kinds back from the agency's scoring input |
| 13 | December 29, 2026 | After comparing with the answer key, before any forecast | From mid-August 2026 almost no Texas violations reach the agency's score, while the inspections do. The main test ends its look back on November 30, 2025, so it isn't touched. The October 2026 forecast uses the public file, which has them, so the current score there is a little better informed than the one the agency published |
| 14 | December 29, 2026 | Before any forecast | The scoring input doesn't have the time of day, traffic stops, weigh stations or arrival dates for the companies check 5 puts back. Those are set to zero, and records are taken to arrive four days after the inspection |
| 15 | December 29, 2026 | After the main test | Two inputs add up decimals, and the order they were added in changed the last digit from run to run. They're now rounded to six decimals so a rerun gives the same numbers. Results from before this fix have to be run again |
| 16 | December 29, 2026 | After the main test | With the two sums rounded, the tuning on the earlier period was run again and kept a different second input for the boosted trees: how inspections changed lately, in place of reported miles per truck. The main test was then scored a second time with that version, which gave the trees 56.8% where the first run gave 56.6%. That's a second look at the main period. The settings committed before the first main test stay, so the choice can't lean on what the main test showed |
| 17 | December 29, 2026 | After the checks | In the check that keeps trucks equal inside each state and fleet-size band, the 95% range didn't contain the lead (11.0 points, 8.9 to 10.9). On made-up companies, making the picks again in each resample pulls the lead down when a cell has few companies. That check now leaves the picks as they are when it resamples. The leads don't change, only that check's ranges, and every other check still makes the picks again |
| 18 | December 29, 2026 | After the main test | Jobs now use 4 threads and less memory, and `tss.guard` stops one if free disk reaches 20 GB, because free space on the laptop dipped under the 18 GB limit. No method or setting changed |
| 19 | December 29, 2026 | Before any planner result was used | The planner's floor for each fleet-size group was a share of the visits. Only 394 companies in the test have 1,000 or more trucks, so a 10% floor capped the whole plan at about 3,900 visits and left hours unused. It's now a share of the hours, or half of the group's companies if that takes less. The planner is also solved in two steps, because one solve over every company found no plan in 60 seconds |
| 20 | December 29, 2026 | After seeing the planner's first results | The planner reached about twice what the government's list did, taken in order of how far over the cutoffs a company is. Most of that was fleet size, since one visit to a big fleet covers more trucks. Two lists were added: the biggest fleets with no score, and the government's flagged companies taken biggest first. The page leads with the second one. The solver now stops at a number of steps and not a number of seconds, so the same inputs always give the same plan |
| 21 | December 29, 2026 | After every result, from a review | The main test's own lists turn around per mile. The trees' picks drive about 49% more miles per truck than the government's, and have fewer crashes per mile. The per-mile test I'd planned hid that, because it puts each model's list in a new order by crashes per mile. Three things were added: miles per truck and crashes per mile for the main lists, the same miles with the lists in their own order (the trees trail), and the same trucks among fleets that drive about the same miles per truck (the trees lead by less than half as much) |
| 22 | December 29, 2026 | After every result, from a review | The check that puts back three large entries published counts that, next to the main test's, described one company. It keeps rounded shares only |
| 23 | December 29, 2026 | After every result, from a review | The planner gave every investigation the 16.88 hours a full visit takes. Under half were full visits. The same field test has 11.75 hours for a focused one and 8.50 for one done off site, and with those the year comes to 137,937 hours and not 169,863. The plan went from 41.5% of later crashes to 37.9%, and the government's flagged companies taken biggest first went from 30.0% to 26.2% |
| 24 | December 29, 2026 | After every result, from a review | Three checks were added. One uses only companies with usable mileage, so the lead with and without similar mileage can be compared on the same companies (16.1 points and 7.4). One repeats the similar-mileage check with fleet sizes and mileage filed before the date (7.5 points). One treats every not-preventable ruling as unknown, because the public files don't date them (15.9 points) |
| 25 | December 29, 2026 | After every result | The home page keeps the per-truck headline, with the mileage finding right under it. Inspectors visit companies, and trucks were the measure fixed before any result. This was decided after seeing both |
| 26 | December 29, 2026 | After every result | The build uses less memory and time: one snapshot is shared by the steps that need the same one, and the categories share their resamples. Every total came out the same |
| 27 | December 29, 2026 | After every result, before anything was public | The counts in entry 22 were also in older commits. I took them out of the history, which gave those commits new ids. `docs/freeze.json` names the same commit by its new id, and its time and fingerprint are the ones written at the freeze |
| 28 | December 30, 2026 | After every result, and after the site was public | The method page now says what counts as usable mileage: reported for 2023 or later, and 1,000 to 200,000 miles per truck. Those limits were already in the code. It also shows the rates with no limits on miles per truck, which come out about equal (0.363 for the trees' picks and 0.362 for the government's). 944 companies that report more than a million miles per truck are why. No earlier number changed |
| 29 | December 30, 2026 | After every result, and after the site was public | The score that's approved and not in use yet had a few different names. It's "the approved version" everywhere now, including in sections 5 and 7 of this plan. Nothing else in those sections changed |
