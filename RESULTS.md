# Results

Every number on the site and in the README. The code writes this file, and the site build stops if a page
shows a number that isn't here. Exact values are in [results/results.json](results/results.json).

## data

What was downloaded.

| Name | Shown as | What it is |
|---|---|---|
| `data.inspections` | 8,308,121 | Rows saved: inspections |
| `data.inspections_million` | 8.3 million | Rows saved: inspections |
| `data.violations` | 13,675,344 | Rows saved: violations |
| `data.violations_million` | 13.7 million | Rows saved: violations |
| `data.crashes` | 1,665,275 | Rows saved: crashes |
| `data.crashes_million` | 1.7 million | Rows saved: crashes |
| `data.companies` | 4,548,058 | Rows saved: companies |
| `data.companies_million` | 4.5 million | Rows saved: companies |
| `data.units` | 13,857,067 | Rows saved: units |
| `data.units_million` | 13.9 million | Rows saved: units |
| `data.sms_inspections` | 5,839,206 | Rows saved: sms inspections |
| `data.sms_inspections_million` | 5.8 million | Rows saved: sms inspections |
| `data.rows_million` | 59.5 million | Rows saved in all files |

## key

The rebuilt score against the published one.

| Name | Shown as | What it is |
|---|---|---|
| `key.input.controlled_substances.companies` | 9,912 | From the government's input, controlled substances: companies compared |
| `key.input.controlled_substances.same` | 9,912 | Of those, within 0.01 |
| `key.input.controlled_substances.rate` | 100% | The same as a share |
| `key.input.driver_fitness.companies` | 158,093 | From the government's input, driver fitness: companies compared |
| `key.input.driver_fitness.same` | 158,093 | Of those, within 0.01 |
| `key.input.driver_fitness.rate` | 100% | The same as a share |
| `key.input.hours_of_service.companies` | 138,020 | From the government's input, hours of service: companies compared |
| `key.input.hours_of_service.same` | 138,020 | Of those, within 0.01 |
| `key.input.hours_of_service.rate` | 100% | The same as a share |
| `key.input.unsafe_driving.companies` | 200,063 | From the government's input, unsafe driving: companies compared |
| `key.input.unsafe_driving.same` | 141,712 | Of those, within 0.01 |
| `key.input.unsafe_driving.rate` | 70.8% | The same as a share |
| `key.input.vehicle_maintenance.companies` | 392,962 | From the government's input, vehicle maintenance: companies compared |
| `key.input.vehicle_maintenance.same` | 392,962 | Of those, within 0.01 |
| `key.input.vehicle_maintenance.rate` | 100% | The same as a share |
| `key.input.compared` | 698,987 | Published measures compared in the four categories |
| `key.input.matched` | 698,987 | Of those, within 0.01 |
| `key.input.matched_rate` | 100% | The same as a share |
| `key.raw.controlled_substances.step0` | 96.8% | From the public files as they are, controlled substances |
| `key.raw.driver_fitness.step0` | 95.8% | From the public files as they are, driver fitness |
| `key.raw.hours_of_service.step0` | 94.8% | From the public files as they are, hours of service |
| `key.raw.unsafe_driving.step0` | 69.7% | From the public files as they are, unsafe driving |
| `key.raw.vehicle_maintenance.step0` | 89.7% | From the public files as they are, vehicle maintenance |
| `key.raw.controlled_substances.step1` | 98.2% | From the public files, controlled substances: match after repairing reasons 1 to 1 |
| `key.raw.driver_fitness.step1` | 96.6% | From the public files, driver fitness: match after repairing reasons 1 to 1 |
| `key.raw.hours_of_service.step1` | 96.3% | From the public files, hours of service: match after repairing reasons 1 to 1 |
| `key.raw.unsafe_driving.step1` | 70.2% | From the public files, unsafe driving: match after repairing reasons 1 to 1 |
| `key.raw.vehicle_maintenance.step1` | 90.5% | From the public files, vehicle maintenance: match after repairing reasons 1 to 1 |
| `key.raw.controlled_substances.step2` | 99.2% | From the public files, controlled substances: match after repairing reasons 1 to 2 |
| `key.raw.driver_fitness.step2` | 99.5% | From the public files, driver fitness: match after repairing reasons 1 to 2 |
| `key.raw.hours_of_service.step2` | 99.3% | From the public files, hours of service: match after repairing reasons 1 to 2 |
| `key.raw.unsafe_driving.step2` | 70.6% | From the public files, unsafe driving: match after repairing reasons 1 to 2 |
| `key.raw.vehicle_maintenance.step2` | 96.7% | From the public files, vehicle maintenance: match after repairing reasons 1 to 2 |
| `key.raw.controlled_substances.step3` | 99.4% | From the public files, controlled substances: match after repairing reasons 1 to 3 |
| `key.raw.driver_fitness.step3` | 99.6% | From the public files, driver fitness: match after repairing reasons 1 to 3 |
| `key.raw.hours_of_service.step3` | 99.4% | From the public files, hours of service: match after repairing reasons 1 to 3 |
| `key.raw.unsafe_driving.step3` | 70.8% | From the public files, unsafe driving: match after repairing reasons 1 to 3 |
| `key.raw.vehicle_maintenance.step3` | 99.2% | From the public files, vehicle maintenance: match after repairing reasons 1 to 3 |
| `key.raw.controlled_substances.step4` | 99.5% | From the public files, controlled substances: match after repairing reasons 1 to 4 |
| `key.raw.driver_fitness.step4` | 99.7% | From the public files, driver fitness: match after repairing reasons 1 to 4 |
| `key.raw.hours_of_service.step4` | 99.6% | From the public files, hours of service: match after repairing reasons 1 to 4 |
| `key.raw.unsafe_driving.step4` | 70.8% | From the public files, unsafe driving: match after repairing reasons 1 to 4 |
| `key.raw.vehicle_maintenance.step4` | 99.8% | From the public files, vehicle maintenance: match after repairing reasons 1 to 4 |
| `key.raw.controlled_substances.step5` | 100.0% | From the public files, controlled substances: match after repairing reasons 1 to 5 |
| `key.raw.driver_fitness.step5` | 100.0% | From the public files, driver fitness: match after repairing reasons 1 to 5 |
| `key.raw.hours_of_service.step5` | 100.0% | From the public files, hours of service: match after repairing reasons 1 to 5 |
| `key.raw.unsafe_driving.step5` | 70.8% | From the public files, unsafe driving: match after repairing reasons 1 to 5 |
| `key.raw.vehicle_maintenance.step5` | 100.0% | From the public files, vehicle maintenance: match after repairing reasons 1 to 5 |
| `key.raw.lowest` | 90% | Lowest match of the four from the public files as they are |
| `key.raw.highest` | 97% | Highest match of the four from the public files as they are |
| `key.reason0` | 5,553,751 | Inspections: the same in both |
| `key.reason1` | 153,091 | Inspections: the company has closed, or is held back from every public company file, so none of its inspections are public |
| `key.reason2` | 80,901 | Inspections: texas violations since August 6, 2026 that never reached the score |
| `key.reason3` | 12,979 | Inspections: violations found right after a crash |
| `key.reason4` | 35,929 | Inspections: other violations in one file and not the other |
| `key.reason5` | 17,039 | Inspections: inspections in one file and not the other, or under another company, level or date |
| `key.fleets.same` | 71% | Unsafe Driving: match with today's fleet size only |
| `key.fleets.explained` | 98.7% | Unsafe Driving: the rest that some whole number of trucks explains |
| `key.fleets.luck` | 27% | The same search with another company's violations |
| `key.buses.ranked` | 716 | Bus company percentiles compared, four categories |
| `key.buses.close` | 716 | Of those, within one point |
| `key.buses.alerts` | 139 | Bus company alerts, four categories |
| `key.buses.alerts_matched` | 139 | Of those, flagged by the rebuilt score |
| `key.broken1` | 39% | Vehicle Maintenance match with a rule broken on purpose: nothing added for out of service |
| `key.broken2` | 98% | Vehicle Maintenance match with a rule broken on purpose: the run dated one day late |
| `key.broken3` | 83% | Vehicle Maintenance match with a rule broken on purpose: one violation's weight off by one |
| `key.texas.before` | 69% | Truck inspections with a violation that counts: July 2026, Texas, in the score's input |
| `key.texas.after` | 4% | Truck inspections with a violation that counts: October 2026, Texas, in the score's input |
| `key.texas.public` | 73% | Truck inspections with a violation that counts: October 2026, Texas, in the public file |
| `key.texas.others` | 55% | Truck inspections with a violation that counts: October 2026, other states, in the score's input |
| `key.texas.inspections` | 99,010 | Texas truck inspections in the score's input, September to November 26, 2026 |
| `key.withheld.placarded` | 34% | Inspections with a placarded load at companies the public inspection file leaves out |
| `key.all.placarded` | 4% | The same for everyone |

## main

The main test.

| Name | Shown as | What it is |
|---|---|---|
| `main.companies` | 266,348 | Main test: companies |
| `main.trucks` | 4,719,961 | Main test: trucks |
| `main.crashes` | 78,724 | Main test: later crash records |
| `main.chance` | 27.0% | Main test: share a random list with the same trucks would have |
| `main.chance_round` | 27% | Main test: the same, rounded |
| `main.picked_part` | 30% | Main test: part of all trucks or miles on each list |
| `main.current.share` | 40.4% | Main test, the government's score: share of later crashes |
| `main.current.round` | 40% | Main test, the government's score: the same, rounded |
| `main.current.range` | 38.4 to 42.3% | Main test, the government's score: 95% range |
| `main.current.companies` | 42,522 | Main test, the government's score: companies on the list |
| `main.current.any` | 26.2% | Main test, the government's score: companies on the list with a later crash |
| `main.current.none_round` | 74% | Main test, the government's score: companies on the list with none, rounded |
| `main.current.rate` | 2.27 | Main test, the government's score: later crash records per 100 trucks on the list |
| `main.approved.share` | 40.9% | Main test, the approved version: share of later crashes |
| `main.approved.round` | 41% | Main test, the approved version: the same, rounded |
| `main.approved.range` | 38.3 to 42.9% | Main test, the approved version: 95% range |
| `main.approved.companies` | 42,559 | Main test, the approved version: companies on the list |
| `main.approved.any` | 26.1% | Main test, the approved version: companies on the list with a later crash |
| `main.approved.none_round` | 74% | Main test, the approved version: companies on the list with none, rounded |
| `main.approved.rate` | 2.30 | Main test, the approved version: later crash records per 100 trucks on the list |
| `main.approved.lead` | 0.5 | Main test, the approved version: lead over the government's score, in points |
| `main.approved.lead_range` | -1.5 to 1.9 | Main test, the approved version: 95% range of the lead |
| `main.simple.share` | 52.6% | Main test, the simple rule: share of later crashes |
| `main.simple.round` | 53% | Main test, the simple rule: the same, rounded |
| `main.simple.range` | 50.4 to 54.2% | Main test, the simple rule: 95% range |
| `main.simple.companies` | 42,584 | Main test, the simple rule: companies on the list |
| `main.simple.any` | 29.0% | Main test, the simple rule: companies on the list with a later crash |
| `main.simple.none_round` | 71% | Main test, the simple rule: companies on the list with none, rounded |
| `main.simple.rate` | 2.96 | Main test, the simple rule: later crash records per 100 trucks on the list |
| `main.simple.lead` | 12.2 | Main test, the simple rule: lead over the government's score, in points |
| `main.simple.lead_range` | 10.5 to 13.6 | Main test, the simple rule: 95% range of the lead |
| `main.glm.share` | 55.1% | Main test, the GLM: share of later crashes |
| `main.glm.round` | 55% | Main test, the GLM: the same, rounded |
| `main.glm.range` | 52.9 to 56.5% | Main test, the GLM: 95% range |
| `main.glm.companies` | 42,734 | Main test, the GLM: companies on the list |
| `main.glm.any` | 31.3% | Main test, the GLM: companies on the list with a later crash |
| `main.glm.none_round` | 69% | Main test, the GLM: companies on the list with none, rounded |
| `main.glm.rate` | 3.10 | Main test, the GLM: later crash records per 100 trucks on the list |
| `main.glm.lead` | 14.7 | Main test, the GLM: lead over the government's score, in points |
| `main.glm.lead_range` | 12.9 to 15.9 | Main test, the GLM: 95% range of the lead |
| `main.trees.share` | 56.6% | Main test, boosted trees: share of later crashes |
| `main.trees.round` | 57% | Main test, boosted trees: the same, rounded |
| `main.trees.range` | 54.5 to 58.0% | Main test, boosted trees: 95% range |
| `main.trees.companies` | 42,725 | Main test, boosted trees: companies on the list |
| `main.trees.any` | 32.5% | Main test, boosted trees: companies on the list with a later crash |
| `main.trees.none_round` | 67% | Main test, boosted trees: companies on the list with none, rounded |
| `main.trees.rate` | 3.18 | Main test, boosted trees: later crash records per 100 trucks on the list |
| `main.trees.lead` | 16.2 | Main test, boosted trees: lead over the government's score, in points |
| `main.trees.lead_range` | 14.5 to 17.5 | Main test, boosted trees: 95% range of the lead |
| `main.picked` | 1,398,906 | Main test: trucks on each list |
| `main.picked_million` | 1.4 million | Main test: trucks on each list |
| `main.trucks_million` | 4.7 million | Main test: trucks |

## dates

The other forecast dates.

| Name | Shown as | What it is |
|---|---|---|
| `dates.march.companies` | 269,575 | Forecast date March 1, 2026: companies |
| `dates.march.trucks` | 4,755,453 | Forecast date March 1, 2026: trucks |
| `dates.march.crashes` | 54,503 | Forecast date March 1, 2026: later crash records |
| `dates.march.chance` | 26.5% | Forecast date March 1, 2026: share a random list with the same trucks would have |
| `dates.march.chance_round` | 26% | Forecast date March 1, 2026: the same, rounded |
| `dates.march.picked_part` | 29% | Forecast date March 1, 2026: part of all trucks or miles on each list |
| `dates.march.current.share` | 40.1% | Forecast date March 1, 2026, the government's score: share of later crashes |
| `dates.march.current.round` | 40% | Forecast date March 1, 2026, the government's score: the same, rounded |
| `dates.march.current.range` | 38.4 to 42.1% | Forecast date March 1, 2026, the government's score: 95% range |
| `dates.march.current.companies` | 43,722 | Forecast date March 1, 2026, the government's score: companies on the list |
| `dates.march.current.any` | 20.9% | Forecast date March 1, 2026, the government's score: companies on the list with a later crash |
| `dates.march.current.none_round` | 79% | Forecast date March 1, 2026, the government's score: companies on the list with none, rounded |
| `dates.march.current.rate` | 1.60 | Forecast date March 1, 2026, the government's score: later crash records per 100 trucks on the list |
| `dates.march.approved.share` | 40.5% | Forecast date March 1, 2026, the approved version: share of later crashes |
| `dates.march.approved.round` | 41% | Forecast date March 1, 2026, the approved version: the same, rounded |
| `dates.march.approved.range` | 38.4 to 42.1% | Forecast date March 1, 2026, the approved version: 95% range |
| `dates.march.approved.companies` | 43,732 | Forecast date March 1, 2026, the approved version: companies on the list |
| `dates.march.approved.any` | 20.9% | Forecast date March 1, 2026, the approved version: companies on the list with a later crash |
| `dates.march.approved.none_round` | 79% | Forecast date March 1, 2026, the approved version: companies on the list with none, rounded |
| `dates.march.approved.rate` | 1.62 | Forecast date March 1, 2026, the approved version: later crash records per 100 trucks on the list |
| `dates.march.approved.lead` | 0.4 | Forecast date March 1, 2026, the approved version: lead over the government's score, in points |
| `dates.march.approved.lead_range` | -0.9 to 1.3 | Forecast date March 1, 2026, the approved version: 95% range of the lead |
| `dates.march.simple.share` | 52.1% | Forecast date March 1, 2026, the simple rule: share of later crashes |
| `dates.march.simple.round` | 52% | Forecast date March 1, 2026, the simple rule: the same, rounded |
| `dates.march.simple.range` | 50.0 to 53.8% | Forecast date March 1, 2026, the simple rule: 95% range |
| `dates.march.simple.companies` | 43,730 | Forecast date March 1, 2026, the simple rule: companies on the list |
| `dates.march.simple.any` | 23.3% | Forecast date March 1, 2026, the simple rule: companies on the list with a later crash |
| `dates.march.simple.none_round` | 77% | Forecast date March 1, 2026, the simple rule: companies on the list with none, rounded |
| `dates.march.simple.rate` | 2.08 | Forecast date March 1, 2026, the simple rule: later crash records per 100 trucks on the list |
| `dates.march.simple.lead` | 11.9 | Forecast date March 1, 2026, the simple rule: lead over the government's score, in points |
| `dates.march.simple.lead_range` | 10.1 to 13.6 | Forecast date March 1, 2026, the simple rule: 95% range of the lead |
| `dates.march.glm.share` | 54.4% | Forecast date March 1, 2026, the GLM: share of later crashes |
| `dates.march.glm.round` | 54% | Forecast date March 1, 2026, the GLM: the same, rounded |
| `dates.march.glm.range` | 52.2 to 55.9% | Forecast date March 1, 2026, the GLM: 95% range |
| `dates.march.glm.companies` | 43,907 | Forecast date March 1, 2026, the GLM: companies on the list |
| `dates.march.glm.any` | 25.0% | Forecast date March 1, 2026, the GLM: companies on the list with a later crash |
| `dates.march.glm.none_round` | 75% | Forecast date March 1, 2026, the GLM: companies on the list with none, rounded |
| `dates.march.glm.rate` | 2.17 | Forecast date March 1, 2026, the GLM: later crash records per 100 trucks on the list |
| `dates.march.glm.lead` | 14.2 | Forecast date March 1, 2026, the GLM: lead over the government's score, in points |
| `dates.march.glm.lead_range` | 12.4 to 15.7 | Forecast date March 1, 2026, the GLM: 95% range of the lead |
| `dates.march.trees.share` | 55.7% | Forecast date March 1, 2026, boosted trees: share of later crashes |
| `dates.march.trees.round` | 56% | Forecast date March 1, 2026, boosted trees: the same, rounded |
| `dates.march.trees.range` | 53.7 to 57.4% | Forecast date March 1, 2026, boosted trees: 95% range |
| `dates.march.trees.companies` | 43,894 | Forecast date March 1, 2026, boosted trees: companies on the list |
| `dates.march.trees.any` | 26.0% | Forecast date March 1, 2026, boosted trees: companies on the list with a later crash |
| `dates.march.trees.none_round` | 74% | Forecast date March 1, 2026, boosted trees: companies on the list with none, rounded |
| `dates.march.trees.rate` | 2.22 | Forecast date March 1, 2026, boosted trees: later crash records per 100 trucks on the list |
| `dates.march.trees.lead` | 15.5 | Forecast date March 1, 2026, boosted trees: lead over the government's score, in points |
| `dates.march.trees.lead_range` | 13.8 to 17.1 | Forecast date March 1, 2026, boosted trees: 95% range of the lead |
| `dates.march_filed.companies` | 165,120 | Forecast date March 1, 2026, fleet size filed before it: companies |
| `dates.march_filed.trucks` | 2,410,960 | Forecast date March 1, 2026, fleet size filed before it: trucks |
| `dates.march_filed.crashes` | 26,189 | Forecast date March 1, 2026, fleet size filed before it: later crash records |
| `dates.march_filed.chance` | 24.3% | Forecast date March 1, 2026, fleet size filed before it: share a random list with the same trucks would have |
| `dates.march_filed.chance_round` | 24% | Forecast date March 1, 2026, fleet size filed before it: the same, rounded |
| `dates.march_filed.picked_part` | 26% | Forecast date March 1, 2026, fleet size filed before it: part of all trucks or miles on each list |
| `dates.march_filed.current.share` | 38.3% | Forecast date March 1, 2026, fleet size filed before it, the government's score: share of later crashes |
| `dates.march_filed.current.round` | 38% | Forecast date March 1, 2026, fleet size filed before it, the government's score: the same, rounded |
| `dates.march_filed.current.range` | 35.1 to 41.3% | Forecast date March 1, 2026, fleet size filed before it, the government's score: 95% range |
| `dates.march_filed.current.companies` | 25,872 | Forecast date March 1, 2026, fleet size filed before it, the government's score: companies on the list |
| `dates.march_filed.current.any` | 17.0% | Forecast date March 1, 2026, fleet size filed before it, the government's score: companies on the list with a later crash |
| `dates.march_filed.current.none_round` | 83% | Forecast date March 1, 2026, fleet size filed before it, the government's score: companies on the list with none, rounded |
| `dates.march_filed.current.rate` | 1.61 | Forecast date March 1, 2026, fleet size filed before it, the government's score: later crash records per 100 trucks on the list |
| `dates.march_filed.approved.share` | 38.8% | Forecast date March 1, 2026, fleet size filed before it, the approved version: share of later crashes |
| `dates.march_filed.approved.round` | 39% | Forecast date March 1, 2026, fleet size filed before it, the approved version: the same, rounded |
| `dates.march_filed.approved.range` | 35.5 to 41.6% | Forecast date March 1, 2026, fleet size filed before it, the approved version: 95% range |
| `dates.march_filed.approved.companies` | 25,888 | Forecast date March 1, 2026, fleet size filed before it, the approved version: companies on the list |
| `dates.march_filed.approved.any` | 16.9% | Forecast date March 1, 2026, fleet size filed before it, the approved version: companies on the list with a later crash |
| `dates.march_filed.approved.none_round` | 83% | Forecast date March 1, 2026, fleet size filed before it, the approved version: companies on the list with none, rounded |
| `dates.march_filed.approved.rate` | 1.63 | Forecast date March 1, 2026, fleet size filed before it, the approved version: later crash records per 100 trucks on the list |
| `dates.march_filed.approved.lead` | 0.5 | Forecast date March 1, 2026, fleet size filed before it, the approved version: lead over the government's score, in points |
| `dates.march_filed.approved.lead_range` | -0.9 to 1.8 | Forecast date March 1, 2026, fleet size filed before it, the approved version: 95% range of the lead |
| `dates.march_filed.simple.share` | 48.4% | Forecast date March 1, 2026, fleet size filed before it, the simple rule: share of later crashes |
| `dates.march_filed.simple.round` | 48% | Forecast date March 1, 2026, fleet size filed before it, the simple rule: the same, rounded |
| `dates.march_filed.simple.range` | 45.1 to 51.1% | Forecast date March 1, 2026, fleet size filed before it, the simple rule: 95% range |
| `dates.march_filed.simple.companies` | 25,855 | Forecast date March 1, 2026, fleet size filed before it, the simple rule: companies on the list |
| `dates.march_filed.simple.any` | 19.6% | Forecast date March 1, 2026, fleet size filed before it, the simple rule: companies on the list with a later crash |
| `dates.march_filed.simple.none_round` | 80% | Forecast date March 1, 2026, fleet size filed before it, the simple rule: companies on the list with none, rounded |
| `dates.march_filed.simple.rate` | 2.03 | Forecast date March 1, 2026, fleet size filed before it, the simple rule: later crash records per 100 trucks on the list |
| `dates.march_filed.simple.lead` | 10.1 | Forecast date March 1, 2026, fleet size filed before it, the simple rule: lead over the government's score, in points |
| `dates.march_filed.simple.lead_range` | 8.4 to 11.7 | Forecast date March 1, 2026, fleet size filed before it, the simple rule: 95% range of the lead |
| `dates.march_filed.glm.share` | 50.1% | Forecast date March 1, 2026, fleet size filed before it, the GLM: share of later crashes |
| `dates.march_filed.glm.round` | 50% | Forecast date March 1, 2026, fleet size filed before it, the GLM: the same, rounded |
| `dates.march_filed.glm.range` | 46.8 to 52.8% | Forecast date March 1, 2026, fleet size filed before it, the GLM: 95% range |
| `dates.march_filed.glm.companies` | 25,978 | Forecast date March 1, 2026, fleet size filed before it, the GLM: companies on the list |
| `dates.march_filed.glm.any` | 20.8% | Forecast date March 1, 2026, fleet size filed before it, the GLM: companies on the list with a later crash |
| `dates.march_filed.glm.none_round` | 79% | Forecast date March 1, 2026, fleet size filed before it, the GLM: companies on the list with none, rounded |
| `dates.march_filed.glm.rate` | 2.10 | Forecast date March 1, 2026, fleet size filed before it, the GLM: later crash records per 100 trucks on the list |
| `dates.march_filed.glm.lead` | 11.8 | Forecast date March 1, 2026, fleet size filed before it, the GLM: lead over the government's score, in points |
| `dates.march_filed.glm.lead_range` | 10.1 to 13.4 | Forecast date March 1, 2026, fleet size filed before it, the GLM: 95% range of the lead |
| `dates.march_filed.trees.share` | 51.6% | Forecast date March 1, 2026, fleet size filed before it, boosted trees: share of later crashes |
| `dates.march_filed.trees.round` | 52% | Forecast date March 1, 2026, fleet size filed before it, boosted trees: the same, rounded |
| `dates.march_filed.trees.range` | 48.1 to 54.3% | Forecast date March 1, 2026, fleet size filed before it, boosted trees: 95% range |
| `dates.march_filed.trees.companies` | 25,971 | Forecast date March 1, 2026, fleet size filed before it, boosted trees: companies on the list |
| `dates.march_filed.trees.any` | 21.8% | Forecast date March 1, 2026, fleet size filed before it, boosted trees: companies on the list with a later crash |
| `dates.march_filed.trees.none_round` | 78% | Forecast date March 1, 2026, fleet size filed before it, boosted trees: companies on the list with none, rounded |
| `dates.march_filed.trees.rate` | 2.17 | Forecast date March 1, 2026, fleet size filed before it, boosted trees: later crash records per 100 trucks on the list |
| `dates.march_filed.trees.lead` | 13.4 | Forecast date March 1, 2026, fleet size filed before it, boosted trees: lead over the government's score, in points |
| `dates.march_filed.trees.lead_range` | 11.5 to 14.8 | Forecast date March 1, 2026, fleet size filed before it, boosted trees: 95% range of the lead |
| `dates.june.companies` | 273,332 | Forecast date June 1, 2026: companies |
| `dates.june.trucks` | 4,739,701 | Forecast date June 1, 2026: trucks |
| `dates.june.crashes` | 31,063 | Forecast date June 1, 2026: later crash records |
| `dates.june.chance` | 26.2% | Forecast date June 1, 2026: share a random list with the same trucks would have |
| `dates.june.chance_round` | 26% | Forecast date June 1, 2026: the same, rounded |
| `dates.june.picked_part` | 28% | Forecast date June 1, 2026: part of all trucks or miles on each list |
| `dates.june.current.share` | 40.0% | Forecast date June 1, 2026, the government's score: share of later crashes |
| `dates.june.current.round` | 40% | Forecast date June 1, 2026, the government's score: the same, rounded |
| `dates.june.current.range` | 38.1 to 42.0% | Forecast date June 1, 2026, the government's score: 95% range |
| `dates.june.current.companies` | 44,390 | Forecast date June 1, 2026, the government's score: companies on the list |
| `dates.june.current.any` | 14.5% | Forecast date June 1, 2026, the government's score: companies on the list with a later crash |
| `dates.june.current.none_round` | 85% | Forecast date June 1, 2026, the government's score: companies on the list with none, rounded |
| `dates.june.current.rate` | 0.92 | Forecast date June 1, 2026, the government's score: later crash records per 100 trucks on the list |
| `dates.june.approved.share` | 39.6% | Forecast date June 1, 2026, the approved version: share of later crashes |
| `dates.june.approved.round` | 40% | Forecast date June 1, 2026, the approved version: the same, rounded |
| `dates.june.approved.range` | 37.8 to 41.7% | Forecast date June 1, 2026, the approved version: 95% range |
| `dates.june.approved.companies` | 44,385 | Forecast date June 1, 2026, the approved version: companies on the list |
| `dates.june.approved.any` | 14.5% | Forecast date June 1, 2026, the approved version: companies on the list with a later crash |
| `dates.june.approved.none_round` | 85% | Forecast date June 1, 2026, the approved version: companies on the list with none, rounded |
| `dates.june.approved.rate` | 0.91 | Forecast date June 1, 2026, the approved version: later crash records per 100 trucks on the list |
| `dates.june.approved.lead` | -0.4 | Forecast date June 1, 2026, the approved version: lead over the government's score, in points |
| `dates.june.approved.lead_range` | -1.4 to 0.9 | Forecast date June 1, 2026, the approved version: 95% range of the lead |
| `dates.june.simple.share` | 51.6% | Forecast date June 1, 2026, the simple rule: share of later crashes |
| `dates.june.simple.round` | 52% | Forecast date June 1, 2026, the simple rule: the same, rounded |
| `dates.june.simple.range` | 49.6 to 53.1% | Forecast date June 1, 2026, the simple rule: 95% range |
| `dates.june.simple.companies` | 44,392 | Forecast date June 1, 2026, the simple rule: companies on the list |
| `dates.june.simple.any` | 16.4% | Forecast date June 1, 2026, the simple rule: companies on the list with a later crash |
| `dates.june.simple.none_round` | 84% | Forecast date June 1, 2026, the simple rule: companies on the list with none, rounded |
| `dates.june.simple.rate` | 1.19 | Forecast date June 1, 2026, the simple rule: later crash records per 100 trucks on the list |
| `dates.june.simple.lead` | 11.6 | Forecast date June 1, 2026, the simple rule: lead over the government's score, in points |
| `dates.june.simple.lead_range` | 9.8 to 13.2 | Forecast date June 1, 2026, the simple rule: 95% range of the lead |
| `dates.june.glm.share` | 53.6% | Forecast date June 1, 2026, the GLM: share of later crashes |
| `dates.june.glm.round` | 54% | Forecast date June 1, 2026, the GLM: the same, rounded |
| `dates.june.glm.range` | 51.6 to 55.2% | Forecast date June 1, 2026, the GLM: 95% range |
| `dates.june.glm.companies` | 44,551 | Forecast date June 1, 2026, the GLM: companies on the list |
| `dates.june.glm.any` | 17.5% | Forecast date June 1, 2026, the GLM: companies on the list with a later crash |
| `dates.june.glm.none_round` | 82% | Forecast date June 1, 2026, the GLM: companies on the list with none, rounded |
| `dates.june.glm.rate` | 1.24 | Forecast date June 1, 2026, the GLM: later crash records per 100 trucks on the list |
| `dates.june.glm.lead` | 13.6 | Forecast date June 1, 2026, the GLM: lead over the government's score, in points |
| `dates.june.glm.lead_range` | 11.9 to 15.2 | Forecast date June 1, 2026, the GLM: 95% range of the lead |
| `dates.june.trees.share` | 55.1% | Forecast date June 1, 2026, boosted trees: share of later crashes |
| `dates.june.trees.round` | 55% | Forecast date June 1, 2026, boosted trees: the same, rounded |
| `dates.june.trees.range` | 53.2 to 56.7% | Forecast date June 1, 2026, boosted trees: 95% range |
| `dates.june.trees.companies` | 44,529 | Forecast date June 1, 2026, boosted trees: companies on the list |
| `dates.june.trees.any` | 18.1% | Forecast date June 1, 2026, boosted trees: companies on the list with a later crash |
| `dates.june.trees.none_round` | 82% | Forecast date June 1, 2026, boosted trees: companies on the list with none, rounded |
| `dates.june.trees.rate` | 1.27 | Forecast date June 1, 2026, boosted trees: later crash records per 100 trucks on the list |
| `dates.june.trees.lead` | 15.2 | Forecast date June 1, 2026, boosted trees: lead over the government's score, in points |
| `dates.june.trees.lead_range` | 13.4 to 16.8 | Forecast date June 1, 2026, boosted trees: 95% range of the lead |
| `dates.june_filed.companies` | 221,925 | Forecast date June 1, 2026, fleet size filed before it: companies |
| `dates.june_filed.trucks` | 3,445,187 | Forecast date June 1, 2026, fleet size filed before it: trucks |
| `dates.june_filed.crashes` | 22,108 | Forecast date June 1, 2026, fleet size filed before it: later crash records |
| `dates.june_filed.chance` | 25.9% | Forecast date June 1, 2026, fleet size filed before it: share a random list with the same trucks would have |
| `dates.june_filed.chance_round` | 26% | Forecast date June 1, 2026, fleet size filed before it: the same, rounded |
| `dates.june_filed.picked_part` | 28% | Forecast date June 1, 2026, fleet size filed before it: part of all trucks or miles on each list |
| `dates.june_filed.current.share` | 38.2% | Forecast date June 1, 2026, fleet size filed before it, the government's score: share of later crashes |
| `dates.june_filed.current.round` | 38% | Forecast date June 1, 2026, fleet size filed before it, the government's score: the same, rounded |
| `dates.june_filed.current.range` | 35.9 to 40.6% | Forecast date June 1, 2026, fleet size filed before it, the government's score: 95% range |
| `dates.june_filed.current.companies` | 34,869 | Forecast date June 1, 2026, fleet size filed before it, the government's score: companies on the list |
| `dates.june_filed.current.any` | 12.7% | Forecast date June 1, 2026, fleet size filed before it, the government's score: companies on the list with a later crash |
| `dates.june_filed.current.none_round` | 87% | Forecast date June 1, 2026, fleet size filed before it, the government's score: companies on the list with none, rounded |
| `dates.june_filed.current.rate` | 0.87 | Forecast date June 1, 2026, fleet size filed before it, the government's score: later crash records per 100 trucks on the list |
| `dates.june_filed.approved.share` | 38.8% | Forecast date June 1, 2026, fleet size filed before it, the approved version: share of later crashes |
| `dates.june_filed.approved.round` | 39% | Forecast date June 1, 2026, fleet size filed before it, the approved version: the same, rounded |
| `dates.june_filed.approved.range` | 36.4 to 41.1% | Forecast date June 1, 2026, fleet size filed before it, the approved version: 95% range |
| `dates.june_filed.approved.companies` | 34,873 | Forecast date June 1, 2026, fleet size filed before it, the approved version: companies on the list |
| `dates.june_filed.approved.any` | 12.7% | Forecast date June 1, 2026, fleet size filed before it, the approved version: companies on the list with a later crash |
| `dates.june_filed.approved.none_round` | 87% | Forecast date June 1, 2026, fleet size filed before it, the approved version: companies on the list with none, rounded |
| `dates.june_filed.approved.rate` | 0.88 | Forecast date June 1, 2026, fleet size filed before it, the approved version: later crash records per 100 trucks on the list |
| `dates.june_filed.approved.lead` | 0.6 | Forecast date June 1, 2026, fleet size filed before it, the approved version: lead over the government's score, in points |
| `dates.june_filed.approved.lead_range` | -0.3 to 1.6 | Forecast date June 1, 2026, fleet size filed before it, the approved version: 95% range of the lead |
| `dates.june_filed.simple.share` | 50.7% | Forecast date June 1, 2026, fleet size filed before it, the simple rule: share of later crashes |
| `dates.june_filed.simple.round` | 51% | Forecast date June 1, 2026, fleet size filed before it, the simple rule: the same, rounded |
| `dates.june_filed.simple.range` | 48.1 to 52.8% | Forecast date June 1, 2026, fleet size filed before it, the simple rule: 95% range |
| `dates.june_filed.simple.companies` | 34,868 | Forecast date June 1, 2026, fleet size filed before it, the simple rule: companies on the list |
| `dates.june_filed.simple.any` | 14.6% | Forecast date June 1, 2026, fleet size filed before it, the simple rule: companies on the list with a later crash |
| `dates.june_filed.simple.none_round` | 85% | Forecast date June 1, 2026, fleet size filed before it, the simple rule: companies on the list with none, rounded |
| `dates.june_filed.simple.rate` | 1.15 | Forecast date June 1, 2026, fleet size filed before it, the simple rule: later crash records per 100 trucks on the list |
| `dates.june_filed.simple.lead` | 12.5 | Forecast date June 1, 2026, fleet size filed before it, the simple rule: lead over the government's score, in points |
| `dates.june_filed.simple.lead_range` | 10.4 to 14.5 | Forecast date June 1, 2026, fleet size filed before it, the simple rule: 95% range of the lead |
| `dates.june_filed.glm.share` | 52.5% | Forecast date June 1, 2026, fleet size filed before it, the GLM: share of later crashes |
| `dates.june_filed.glm.round` | 52% | Forecast date June 1, 2026, fleet size filed before it, the GLM: the same, rounded |
| `dates.june_filed.glm.range` | 49.7 to 54.4% | Forecast date June 1, 2026, fleet size filed before it, the GLM: 95% range |
| `dates.june_filed.glm.companies` | 35,044 | Forecast date June 1, 2026, fleet size filed before it, the GLM: companies on the list |
| `dates.june_filed.glm.any` | 15.6% | Forecast date June 1, 2026, fleet size filed before it, the GLM: companies on the list with a later crash |
| `dates.june_filed.glm.none_round` | 84% | Forecast date June 1, 2026, fleet size filed before it, the GLM: companies on the list with none, rounded |
| `dates.june_filed.glm.rate` | 1.19 | Forecast date June 1, 2026, fleet size filed before it, the GLM: later crash records per 100 trucks on the list |
| `dates.june_filed.glm.lead` | 14.3 | Forecast date June 1, 2026, fleet size filed before it, the GLM: lead over the government's score, in points |
| `dates.june_filed.glm.lead_range` | 12.0 to 16.1 | Forecast date June 1, 2026, fleet size filed before it, the GLM: 95% range of the lead |
| `dates.june_filed.trees.share` | 53.9% | Forecast date June 1, 2026, fleet size filed before it, boosted trees: share of later crashes |
| `dates.june_filed.trees.round` | 54% | Forecast date June 1, 2026, fleet size filed before it, boosted trees: the same, rounded |
| `dates.june_filed.trees.range` | 51.2 to 55.8% | Forecast date June 1, 2026, fleet size filed before it, boosted trees: 95% range |
| `dates.june_filed.trees.companies` | 35,001 | Forecast date June 1, 2026, fleet size filed before it, boosted trees: companies on the list |
| `dates.june_filed.trees.any` | 16.1% | Forecast date June 1, 2026, fleet size filed before it, boosted trees: companies on the list with a later crash |
| `dates.june_filed.trees.none_round` | 84% | Forecast date June 1, 2026, fleet size filed before it, boosted trees: companies on the list with none, rounded |
| `dates.june_filed.trees.rate` | 1.22 | Forecast date June 1, 2026, fleet size filed before it, boosted trees: later crash records per 100 trucks on the list |
| `dates.june_filed.trees.lead` | 15.7 | Forecast date June 1, 2026, fleet size filed before it, boosted trees: lead over the government's score, in points |
| `dates.june_filed.trees.lead_range` | 13.6 to 17.6 | Forecast date June 1, 2026, fleet size filed before it, boosted trees: 95% range of the lead |

## october

October 2026, held back until the methods were frozen.

| Name | Shown as | What it is |
|---|---|---|
| `october.companies` | 276,085 | October 2026, held back: companies |
| `october.trucks` | 4,719,053 | October 2026, held back: trucks |
| `october.crashes` | 8,493 | October 2026, held back: later crash records |
| `october.chance` | 26.0% | October 2026, held back: share a random list with the same trucks would have |
| `october.chance_round` | 26% | October 2026, held back: the same, rounded |
| `october.picked_part` | 28% | October 2026, held back: part of all trucks or miles on each list |
| `october.current.share` | 39.9% | October 2026, held back, the government's score: share of later crashes |
| `october.current.round` | 40% | October 2026, held back, the government's score: the same, rounded |
| `october.current.range` | 37.9 to 41.8% | October 2026, held back, the government's score: 95% range |
| `october.current.companies` | 45,291 | October 2026, held back, the government's score: companies on the list |
| `october.current.any` | 5.2% | October 2026, held back, the government's score: companies on the list with a later crash |
| `october.current.none_round` | 95% | October 2026, held back, the government's score: companies on the list with none, rounded |
| `october.current.rate` | 0.25 | October 2026, held back, the government's score: later crash records per 100 trucks on the list |
| `october.approved.share` | 40.6% | October 2026, held back, the approved version: share of later crashes |
| `october.approved.round` | 41% | October 2026, held back, the approved version: the same, rounded |
| `october.approved.range` | 38.1 to 42.7% | October 2026, held back, the approved version: 95% range |
| `october.approved.companies` | 45,303 | October 2026, held back, the approved version: companies on the list |
| `october.approved.any` | 5.2% | October 2026, held back, the approved version: companies on the list with a later crash |
| `october.approved.none_round` | 95% | October 2026, held back, the approved version: companies on the list with none, rounded |
| `october.approved.rate` | 0.26 | October 2026, held back, the approved version: later crash records per 100 trucks on the list |
| `october.approved.lead` | 0.7 | October 2026, held back, the approved version: lead over the government's score, in points |
| `october.approved.lead_range` | -0.7 to 1.9 | October 2026, held back, the approved version: 95% range of the lead |
| `october.simple.share` | 51.5% | October 2026, held back, the simple rule: share of later crashes |
| `october.simple.round` | 52% | October 2026, held back, the simple rule: the same, rounded |
| `october.simple.range` | 49.2 to 53.3% | October 2026, held back, the simple rule: 95% range |
| `october.simple.companies` | 45,293 | October 2026, held back, the simple rule: companies on the list |
| `october.simple.any` | 6.1% | October 2026, held back, the simple rule: companies on the list with a later crash |
| `october.simple.none_round` | 94% | October 2026, held back, the simple rule: companies on the list with none, rounded |
| `october.simple.rate` | 0.33 | October 2026, held back, the simple rule: later crash records per 100 trucks on the list |
| `october.simple.lead` | 11.6 | October 2026, held back, the simple rule: lead over the government's score, in points |
| `october.simple.lead_range` | 9.6 to 13.3 | October 2026, held back, the simple rule: 95% range of the lead |
| `october.glm.share` | 53.0% | October 2026, held back, the GLM: share of later crashes |
| `october.glm.round` | 53% | October 2026, held back, the GLM: the same, rounded |
| `october.glm.range` | 50.9 to 55.0% | October 2026, held back, the GLM: 95% range |
| `october.glm.companies` | 45,491 | October 2026, held back, the GLM: companies on the list |
| `october.glm.any` | 6.4% | October 2026, held back, the GLM: companies on the list with a later crash |
| `october.glm.none_round` | 94% | October 2026, held back, the GLM: companies on the list with none, rounded |
| `october.glm.rate` | 0.34 | October 2026, held back, the GLM: later crash records per 100 trucks on the list |
| `october.glm.lead` | 13.1 | October 2026, held back, the GLM: lead over the government's score, in points |
| `october.glm.lead_range` | 11.4 to 15.0 | October 2026, held back, the GLM: 95% range of the lead |
| `october.trees.share` | 54.8% | October 2026, held back, boosted trees: share of later crashes |
| `october.trees.round` | 55% | October 2026, held back, boosted trees: the same, rounded |
| `october.trees.range` | 52.5 to 56.5% | October 2026, held back, boosted trees: 95% range |
| `october.trees.companies` | 45,439 | October 2026, held back, boosted trees: companies on the list |
| `october.trees.any` | 6.6% | October 2026, held back, boosted trees: companies on the list with a later crash |
| `october.trees.none_round` | 93% | October 2026, held back, boosted trees: companies on the list with none, rounded |
| `october.trees.rate` | 0.35 | October 2026, held back, boosted trees: later crash records per 100 trucks on the list |
| `october.trees.lead` | 14.8 | October 2026, held back, boosted trees: lead over the government's score, in points |
| `october.trees.lead_range` | 12.9 to 16.4 | October 2026, held back, boosted trees: 95% range of the lead |
| `october.filed.companies` | 238,017 | October 2026, held back, fleet size filed before it: companies |
| `october.filed.trucks` | 3,888,053 | October 2026, held back, fleet size filed before it: trucks |
| `october.filed.crashes` | 6,827 | October 2026, held back, fleet size filed before it: later crash records |
| `october.filed.chance` | 25.4% | October 2026, held back, fleet size filed before it: share a random list with the same trucks would have |
| `october.filed.chance_round` | 25% | October 2026, held back, fleet size filed before it: the same, rounded |
| `october.filed.picked_part` | 28% | October 2026, held back, fleet size filed before it: part of all trucks or miles on each list |
| `october.filed.current.share` | 38.2% | October 2026, held back, fleet size filed before it, the government's score: share of later crashes |
| `october.filed.current.round` | 38% | October 2026, held back, fleet size filed before it, the government's score: the same, rounded |
| `october.filed.current.range` | 35.9 to 40.8% | October 2026, held back, fleet size filed before it, the government's score: 95% range |
| `october.filed.current.companies` | 37,846 | October 2026, held back, fleet size filed before it, the government's score: companies on the list |
| `october.filed.current.any` | 4.7% | October 2026, held back, fleet size filed before it, the government's score: companies on the list with a later crash |
| `october.filed.current.none_round` | 95% | October 2026, held back, fleet size filed before it, the government's score: companies on the list with none, rounded |
| `october.filed.current.rate` | 0.24 | October 2026, held back, fleet size filed before it, the government's score: later crash records per 100 trucks on the list |
| `october.filed.approved.share` | 39.0% | October 2026, held back, fleet size filed before it, the approved version: share of later crashes |
| `october.filed.approved.round` | 39% | October 2026, held back, fleet size filed before it, the approved version: the same, rounded |
| `october.filed.approved.range` | 36.3 to 41.8% | October 2026, held back, fleet size filed before it, the approved version: 95% range |
| `october.filed.approved.companies` | 37,862 | October 2026, held back, fleet size filed before it, the approved version: companies on the list |
| `october.filed.approved.any` | 4.8% | October 2026, held back, fleet size filed before it, the approved version: companies on the list with a later crash |
| `october.filed.approved.none_round` | 95% | October 2026, held back, fleet size filed before it, the approved version: companies on the list with none, rounded |
| `october.filed.approved.rate` | 0.25 | October 2026, held back, fleet size filed before it, the approved version: later crash records per 100 trucks on the list |
| `october.filed.approved.lead` | 0.7 | October 2026, held back, fleet size filed before it, the approved version: lead over the government's score, in points |
| `october.filed.approved.lead_range` | -0.9 to 2.4 | October 2026, held back, fleet size filed before it, the approved version: 95% range of the lead |
| `october.filed.simple.share` | 51.0% | October 2026, held back, fleet size filed before it, the simple rule: share of later crashes |
| `october.filed.simple.round` | 51% | October 2026, held back, fleet size filed before it, the simple rule: the same, rounded |
| `october.filed.simple.range` | 48.0 to 53.1% | October 2026, held back, fleet size filed before it, the simple rule: 95% range |
| `october.filed.simple.companies` | 37,827 | October 2026, held back, fleet size filed before it, the simple rule: companies on the list |
| `october.filed.simple.any` | 5.7% | October 2026, held back, fleet size filed before it, the simple rule: companies on the list with a later crash |
| `october.filed.simple.none_round` | 94% | October 2026, held back, fleet size filed before it, the simple rule: companies on the list with none, rounded |
| `october.filed.simple.rate` | 0.32 | October 2026, held back, fleet size filed before it, the simple rule: later crash records per 100 trucks on the list |
| `october.filed.simple.lead` | 12.7 | October 2026, held back, fleet size filed before it, the simple rule: lead over the government's score, in points |
| `october.filed.simple.lead_range` | 10.2 to 14.7 | October 2026, held back, fleet size filed before it, the simple rule: 95% range of the lead |
| `october.filed.glm.share` | 52.0% | October 2026, held back, fleet size filed before it, the GLM: share of later crashes |
| `october.filed.glm.round` | 52% | October 2026, held back, fleet size filed before it, the GLM: the same, rounded |
| `october.filed.glm.range` | 48.9 to 54.1% | October 2026, held back, fleet size filed before it, the GLM: 95% range |
| `october.filed.glm.companies` | 37,971 | October 2026, held back, fleet size filed before it, the GLM: companies on the list |
| `october.filed.glm.any` | 5.9% | October 2026, held back, fleet size filed before it, the GLM: companies on the list with a later crash |
| `october.filed.glm.none_round` | 94% | October 2026, held back, fleet size filed before it, the GLM: companies on the list with none, rounded |
| `october.filed.glm.rate` | 0.33 | October 2026, held back, fleet size filed before it, the GLM: later crash records per 100 trucks on the list |
| `october.filed.glm.lead` | 13.8 | October 2026, held back, fleet size filed before it, the GLM: lead over the government's score, in points |
| `october.filed.glm.lead_range` | 11.3 to 15.5 | October 2026, held back, fleet size filed before it, the GLM: 95% range of the lead |
| `october.filed.trees.share` | 53.6% | October 2026, held back, fleet size filed before it, boosted trees: share of later crashes |
| `october.filed.trees.round` | 54% | October 2026, held back, fleet size filed before it, boosted trees: the same, rounded |
| `october.filed.trees.range` | 50.6 to 55.7% | October 2026, held back, fleet size filed before it, boosted trees: 95% range |
| `october.filed.trees.companies` | 37,980 | October 2026, held back, fleet size filed before it, boosted trees: companies on the list |
| `october.filed.trees.any` | 6.1% | October 2026, held back, fleet size filed before it, boosted trees: companies on the list with a later crash |
| `october.filed.trees.none_round` | 94% | October 2026, held back, fleet size filed before it, boosted trees: companies on the list with none, rounded |
| `october.filed.trees.rate` | 0.34 | October 2026, held back, fleet size filed before it, boosted trees: later crash records per 100 trucks on the list |
| `october.filed.trees.lead` | 15.3 | October 2026, held back, fleet size filed before it, boosted trees: lead over the government's score, in points |
| `october.filed.trees.lead_range` | 12.8 to 17.2 | October 2026, held back, fleet size filed before it, boosted trees: 95% range of the lead |
| `october.commit` | 5220d55 | The commit the methods were frozen at |

## size

The main test by fleet size.

| Name | Shown as | What it is |
|---|---|---|
| `size.s1.companies` | 169,832 | 1 to 4 trucks: companies |
| `size.s1.trucks` | 309,444 | 1 to 4 trucks: trucks |
| `size.s1.crashes` | 10,465 | 1 to 4 trucks: later crash records |
| `size.s1.chance` | 13.0% | 1 to 4 trucks: share a random list with the same trucks would have |
| `size.s1.chance_round` | 13% | 1 to 4 trucks: the same, rounded |
| `size.s1.picked_part` | 14% | 1 to 4 trucks: part of all trucks or miles on each list |
| `size.s1.current.share` | 21.9% | 1 to 4 trucks, the government's score: share of later crashes |
| `size.s1.current.round` | 22% | 1 to 4 trucks, the government's score: the same, rounded |
| `size.s1.current.range` | 20.9 to 22.8% | 1 to 4 trucks, the government's score: 95% range |
| `size.s1.current.companies` | 19,735 | 1 to 4 trucks, the government's score: companies on the list |
| `size.s1.current.any` | 9.9% | 1 to 4 trucks, the government's score: companies on the list with a later crash |
| `size.s1.current.none_round` | 90% | 1 to 4 trucks, the government's score: companies on the list with none, rounded |
| `size.s1.current.rate` | 5.46 | 1 to 4 trucks, the government's score: later crash records per 100 trucks on the list |
| `size.s1.approved.share` | 21.9% | 1 to 4 trucks, the approved version: share of later crashes |
| `size.s1.approved.round` | 22% | 1 to 4 trucks, the approved version: the same, rounded |
| `size.s1.approved.range` | 21.0 to 22.8% | 1 to 4 trucks, the approved version: 95% range |
| `size.s1.approved.companies` | 19,735 | 1 to 4 trucks, the approved version: companies on the list |
| `size.s1.approved.any` | 9.9% | 1 to 4 trucks, the approved version: companies on the list with a later crash |
| `size.s1.approved.none_round` | 90% | 1 to 4 trucks, the approved version: companies on the list with none, rounded |
| `size.s1.approved.rate` | 5.46 | 1 to 4 trucks, the approved version: later crash records per 100 trucks on the list |
| `size.s1.approved.lead` | 0.0 | 1 to 4 trucks, the approved version: lead over the government's score, in points |
| `size.s1.approved.lead_range` | -0.3 to 0.4 | 1 to 4 trucks, the approved version: 95% range of the lead |
| `size.s1.simple.share` | 21.8% | 1 to 4 trucks, the simple rule: share of later crashes |
| `size.s1.simple.round` | 22% | 1 to 4 trucks, the simple rule: the same, rounded |
| `size.s1.simple.range` | 20.9 to 22.8% | 1 to 4 trucks, the simple rule: 95% range |
| `size.s1.simple.companies` | 19,735 | 1 to 4 trucks, the simple rule: companies on the list |
| `size.s1.simple.any` | 10.0% | 1 to 4 trucks, the simple rule: companies on the list with a later crash |
| `size.s1.simple.none_round` | 90% | 1 to 4 trucks, the simple rule: companies on the list with none, rounded |
| `size.s1.simple.rate` | 5.45 | 1 to 4 trucks, the simple rule: later crash records per 100 trucks on the list |
| `size.s1.simple.lead` | -0.1 | 1 to 4 trucks, the simple rule: lead over the government's score, in points |
| `size.s1.simple.lead_range` | -1.0 to 0.9 | 1 to 4 trucks, the simple rule: 95% range of the lead |
| `size.s1.glm.share` | 25.9% | 1 to 4 trucks, the GLM: share of later crashes |
| `size.s1.glm.round` | 26% | 1 to 4 trucks, the GLM: the same, rounded |
| `size.s1.glm.range` | 25.0 to 27.0% | 1 to 4 trucks, the GLM: 95% range |
| `size.s1.glm.companies` | 19,735 | 1 to 4 trucks, the GLM: companies on the list |
| `size.s1.glm.any` | 11.8% | 1 to 4 trucks, the GLM: companies on the list with a later crash |
| `size.s1.glm.none_round` | 88% | 1 to 4 trucks, the GLM: companies on the list with none, rounded |
| `size.s1.glm.rate` | 6.48 | 1 to 4 trucks, the GLM: later crash records per 100 trucks on the list |
| `size.s1.glm.lead` | 4.1 | 1 to 4 trucks, the GLM: lead over the government's score, in points |
| `size.s1.glm.lead_range` | 3.3 to 4.9 | 1 to 4 trucks, the GLM: 95% range of the lead |
| `size.s1.trees.share` | 27.8% | 1 to 4 trucks, boosted trees: share of later crashes |
| `size.s1.trees.round` | 28% | 1 to 4 trucks, boosted trees: the same, rounded |
| `size.s1.trees.range` | 26.9 to 28.8% | 1 to 4 trucks, boosted trees: 95% range |
| `size.s1.trees.companies` | 19,735 | 1 to 4 trucks, boosted trees: companies on the list |
| `size.s1.trees.any` | 12.7% | 1 to 4 trucks, boosted trees: companies on the list with a later crash |
| `size.s1.trees.none_round` | 87% | 1 to 4 trucks, boosted trees: companies on the list with none, rounded |
| `size.s1.trees.rate` | 6.94 | 1 to 4 trucks, boosted trees: later crash records per 100 trucks on the list |
| `size.s1.trees.lead` | 5.9 | 1 to 4 trucks, boosted trees: lead over the government's score, in points |
| `size.s1.trees.lead_range` | 5.1 to 6.9 | 1 to 4 trucks, boosted trees: 95% range of the lead |
| `size.s1_filed.companies` | 82,418 | 1 to 4 trucks, fleet size filed before the date: companies |
| `size.s1_filed.trucks` | 146,616 | 1 to 4 trucks, fleet size filed before the date: trucks |
| `size.s1_filed.crashes` | 4,366 | 1 to 4 trucks, fleet size filed before the date: later crash records |
| `size.s1_filed.chance` | 13.3% | 1 to 4 trucks, fleet size filed before the date: share a random list with the same trucks would have |
| `size.s1_filed.chance_round` | 13% | 1 to 4 trucks, fleet size filed before the date: the same, rounded |
| `size.s1_filed.picked_part` | 14% | 1 to 4 trucks, fleet size filed before the date: part of all trucks or miles on each list |
| `size.s1_filed.current.share` | 19.6% | 1 to 4 trucks, fleet size filed before the date, the government's score: share of later crashes |
| `size.s1_filed.current.round` | 20% | 1 to 4 trucks, fleet size filed before the date, the government's score: the same, rounded |
| `size.s1_filed.current.range` | 18.4 to 20.9% | 1 to 4 trucks, fleet size filed before the date, the government's score: 95% range |
| `size.s1_filed.current.companies` | 9,837 | 1 to 4 trucks, fleet size filed before the date, the government's score: companies on the list |
| `size.s1_filed.current.any` | 7.8% | 1 to 4 trucks, fleet size filed before the date, the government's score: companies on the list with a later crash |
| `size.s1_filed.current.none_round` | 92% | 1 to 4 trucks, fleet size filed before the date, the government's score: companies on the list with none, rounded |
| `size.s1_filed.current.rate` | 4.19 | 1 to 4 trucks, fleet size filed before the date, the government's score: later crash records per 100 trucks on the list |
| `size.s1_filed.approved.share` | 19.9% | 1 to 4 trucks, fleet size filed before the date, the approved version: share of later crashes |
| `size.s1_filed.approved.round` | 20% | 1 to 4 trucks, fleet size filed before the date, the approved version: the same, rounded |
| `size.s1_filed.approved.range` | 18.8 to 21.3% | 1 to 4 trucks, fleet size filed before the date, the approved version: 95% range |
| `size.s1_filed.approved.companies` | 9,837 | 1 to 4 trucks, fleet size filed before the date, the approved version: companies on the list |
| `size.s1_filed.approved.any` | 7.9% | 1 to 4 trucks, fleet size filed before the date, the approved version: companies on the list with a later crash |
| `size.s1_filed.approved.none_round` | 92% | 1 to 4 trucks, fleet size filed before the date, the approved version: companies on the list with none, rounded |
| `size.s1_filed.approved.rate` | 4.25 | 1 to 4 trucks, fleet size filed before the date, the approved version: later crash records per 100 trucks on the list |
| `size.s1_filed.approved.lead` | 0.3 | 1 to 4 trucks, fleet size filed before the date, the approved version: lead over the government's score, in points |
| `size.s1_filed.approved.lead_range` | -0.1 to 0.9 | 1 to 4 trucks, fleet size filed before the date, the approved version: 95% range of the lead |
| `size.s1_filed.simple.share` | 20.7% | 1 to 4 trucks, fleet size filed before the date, the simple rule: share of later crashes |
| `size.s1_filed.simple.round` | 21% | 1 to 4 trucks, fleet size filed before the date, the simple rule: the same, rounded |
| `size.s1_filed.simple.range` | 19.4 to 22.1% | 1 to 4 trucks, fleet size filed before the date, the simple rule: 95% range |
| `size.s1_filed.simple.companies` | 9,837 | 1 to 4 trucks, fleet size filed before the date, the simple rule: companies on the list |
| `size.s1_filed.simple.any` | 8.2% | 1 to 4 trucks, fleet size filed before the date, the simple rule: companies on the list with a later crash |
| `size.s1_filed.simple.none_round` | 92% | 1 to 4 trucks, fleet size filed before the date, the simple rule: companies on the list with none, rounded |
| `size.s1_filed.simple.rate` | 4.43 | 1 to 4 trucks, fleet size filed before the date, the simple rule: later crash records per 100 trucks on the list |
| `size.s1_filed.simple.lead` | 1.1 | 1 to 4 trucks, fleet size filed before the date, the simple rule: lead over the government's score, in points |
| `size.s1_filed.simple.lead_range` | -0.4 to 2.6 | 1 to 4 trucks, fleet size filed before the date, the simple rule: 95% range of the lead |
| `size.s1_filed.glm.share` | 23.8% | 1 to 4 trucks, fleet size filed before the date, the GLM: share of later crashes |
| `size.s1_filed.glm.round` | 24% | 1 to 4 trucks, fleet size filed before the date, the GLM: the same, rounded |
| `size.s1_filed.glm.range` | 22.4 to 25.3% | 1 to 4 trucks, fleet size filed before the date, the GLM: 95% range |
| `size.s1_filed.glm.companies` | 9,837 | 1 to 4 trucks, fleet size filed before the date, the GLM: companies on the list |
| `size.s1_filed.glm.any` | 9.4% | 1 to 4 trucks, fleet size filed before the date, the GLM: companies on the list with a later crash |
| `size.s1_filed.glm.none_round` | 91% | 1 to 4 trucks, fleet size filed before the date, the GLM: companies on the list with none, rounded |
| `size.s1_filed.glm.rate` | 5.11 | 1 to 4 trucks, fleet size filed before the date, the GLM: later crash records per 100 trucks on the list |
| `size.s1_filed.glm.lead` | 4.3 | 1 to 4 trucks, fleet size filed before the date, the GLM: lead over the government's score, in points |
| `size.s1_filed.glm.lead_range` | 3.0 to 5.7 | 1 to 4 trucks, fleet size filed before the date, the GLM: 95% range of the lead |
| `size.s1_filed.trees.share` | 26.1% | 1 to 4 trucks, fleet size filed before the date, boosted trees: share of later crashes |
| `size.s1_filed.trees.round` | 26% | 1 to 4 trucks, fleet size filed before the date, boosted trees: the same, rounded |
| `size.s1_filed.trees.range` | 24.9 to 27.7% | 1 to 4 trucks, fleet size filed before the date, boosted trees: 95% range |
| `size.s1_filed.trees.companies` | 9,837 | 1 to 4 trucks, fleet size filed before the date, boosted trees: companies on the list |
| `size.s1_filed.trees.any` | 10.3% | 1 to 4 trucks, fleet size filed before the date, boosted trees: companies on the list with a later crash |
| `size.s1_filed.trees.none_round` | 90% | 1 to 4 trucks, fleet size filed before the date, boosted trees: companies on the list with none, rounded |
| `size.s1_filed.trees.rate` | 5.59 | 1 to 4 trucks, fleet size filed before the date, boosted trees: later crash records per 100 trucks on the list |
| `size.s1_filed.trees.lead` | 6.5 | 1 to 4 trucks, fleet size filed before the date, boosted trees: lead over the government's score, in points |
| `size.s1_filed.trees.lead_range` | 5.2 to 7.9 | 1 to 4 trucks, fleet size filed before the date, boosted trees: 95% range of the lead |
| `size.s5.companies` | 65,845 | 5 to 19 trucks: companies |
| `size.s5.trucks` | 602,094 | 5 to 19 trucks: trucks |
| `size.s5.crashes` | 14,667 | 5 to 19 trucks: later crash records |
| `size.s5.chance` | 22.2% | 5 to 19 trucks: share a random list with the same trucks would have |
| `size.s5.chance_round` | 22% | 5 to 19 trucks: the same, rounded |
| `size.s5.picked_part` | 22% | 5 to 19 trucks: part of all trucks or miles on each list |
| `size.s5.current.share` | 35.0% | 5 to 19 trucks, the government's score: share of later crashes |
| `size.s5.current.round` | 35% | 5 to 19 trucks, the government's score: the same, rounded |
| `size.s5.current.range` | 34.0 to 36.0% | 5 to 19 trucks, the government's score: 95% range |
| `size.s5.current.companies` | 14,408 | 5 to 19 trucks, the government's score: companies on the list |
| `size.s5.current.any` | 26.9% | 5 to 19 trucks, the government's score: companies on the list with a later crash |
| `size.s5.current.none_round` | 73% | 5 to 19 trucks, the government's score: companies on the list with none, rounded |
| `size.s5.current.rate` | 3.83 | 5 to 19 trucks, the government's score: later crash records per 100 trucks on the list |
| `size.s5.approved.share` | 35.1% | 5 to 19 trucks, the approved version: share of later crashes |
| `size.s5.approved.round` | 35% | 5 to 19 trucks, the approved version: the same, rounded |
| `size.s5.approved.range` | 34.2 to 36.1% | 5 to 19 trucks, the approved version: 95% range |
| `size.s5.approved.companies` | 14,401 | 5 to 19 trucks, the approved version: companies on the list |
| `size.s5.approved.any` | 26.9% | 5 to 19 trucks, the approved version: companies on the list with a later crash |
| `size.s5.approved.none_round` | 73% | 5 to 19 trucks, the approved version: companies on the list with none, rounded |
| `size.s5.approved.rate` | 3.84 | 5 to 19 trucks, the approved version: later crash records per 100 trucks on the list |
| `size.s5.approved.lead` | 0.1 | 5 to 19 trucks, the approved version: lead over the government's score, in points |
| `size.s5.approved.lead_range` | -0.4 to 0.5 | 5 to 19 trucks, the approved version: 95% range of the lead |
| `size.s5.simple.share` | 37.5% | 5 to 19 trucks, the simple rule: share of later crashes |
| `size.s5.simple.round` | 37% | 5 to 19 trucks, the simple rule: the same, rounded |
| `size.s5.simple.range` | 36.5 to 38.4% | 5 to 19 trucks, the simple rule: 95% range |
| `size.s5.simple.companies` | 14,372 | 5 to 19 trucks, the simple rule: companies on the list |
| `size.s5.simple.any` | 29.0% | 5 to 19 trucks, the simple rule: companies on the list with a later crash |
| `size.s5.simple.none_round` | 71% | 5 to 19 trucks, the simple rule: companies on the list with none, rounded |
| `size.s5.simple.rate` | 4.10 | 5 to 19 trucks, the simple rule: later crash records per 100 trucks on the list |
| `size.s5.simple.lead` | 2.4 | 5 to 19 trucks, the simple rule: lead over the government's score, in points |
| `size.s5.simple.lead_range` | 1.4 to 3.5 | 5 to 19 trucks, the simple rule: 95% range of the lead |
| `size.s5.glm.share` | 43.0% | 5 to 19 trucks, the GLM: share of later crashes |
| `size.s5.glm.round` | 43% | 5 to 19 trucks, the GLM: the same, rounded |
| `size.s5.glm.range` | 41.9 to 44.0% | 5 to 19 trucks, the GLM: 95% range |
| `size.s5.glm.companies` | 14,419 | 5 to 19 trucks, the GLM: companies on the list |
| `size.s5.glm.any` | 32.7% | 5 to 19 trucks, the GLM: companies on the list with a later crash |
| `size.s5.glm.none_round` | 67% | 5 to 19 trucks, the GLM: companies on the list with none, rounded |
| `size.s5.glm.rate` | 4.70 | 5 to 19 trucks, the GLM: later crash records per 100 trucks on the list |
| `size.s5.glm.lead` | 7.9 | 5 to 19 trucks, the GLM: lead over the government's score, in points |
| `size.s5.glm.lead_range` | 7.0 to 8.9 | 5 to 19 trucks, the GLM: 95% range of the lead |
| `size.s5.trees.share` | 44.8% | 5 to 19 trucks, boosted trees: share of later crashes |
| `size.s5.trees.round` | 45% | 5 to 19 trucks, boosted trees: the same, rounded |
| `size.s5.trees.range` | 43.8 to 45.8% | 5 to 19 trucks, boosted trees: 95% range |
| `size.s5.trees.companies` | 14,490 | 5 to 19 trucks, boosted trees: companies on the list |
| `size.s5.trees.any` | 33.9% | 5 to 19 trucks, boosted trees: companies on the list with a later crash |
| `size.s5.trees.none_round` | 66% | 5 to 19 trucks, boosted trees: companies on the list with none, rounded |
| `size.s5.trees.rate` | 4.90 | 5 to 19 trucks, boosted trees: later crash records per 100 trucks on the list |
| `size.s5.trees.lead` | 9.8 | 5 to 19 trucks, boosted trees: lead over the government's score, in points |
| `size.s5.trees.lead_range` | 8.8 to 10.7 | 5 to 19 trucks, boosted trees: 95% range of the lead |
| `size.s5_filed.companies` | 28,234 | 5 to 19 trucks, fleet size filed before the date: companies |
| `size.s5_filed.trucks` | 254,102 | 5 to 19 trucks, fleet size filed before the date: trucks |
| `size.s5_filed.crashes` | 5,189 | 5 to 19 trucks, fleet size filed before the date: later crash records |
| `size.s5_filed.chance` | 22.1% | 5 to 19 trucks, fleet size filed before the date: share a random list with the same trucks would have |
| `size.s5_filed.chance_round` | 22% | 5 to 19 trucks, fleet size filed before the date: the same, rounded |
| `size.s5_filed.picked_part` | 22% | 5 to 19 trucks, fleet size filed before the date: part of all trucks or miles on each list |
| `size.s5_filed.current.share` | 32.9% | 5 to 19 trucks, fleet size filed before the date, the government's score: share of later crashes |
| `size.s5_filed.current.round` | 33% | 5 to 19 trucks, fleet size filed before the date, the government's score: the same, rounded |
| `size.s5_filed.current.range` | 31.5 to 34.4% | 5 to 19 trucks, fleet size filed before the date, the government's score: 95% range |
| `size.s5_filed.current.companies` | 6,179 | 5 to 19 trucks, fleet size filed before the date, the government's score: companies on the list |
| `size.s5_filed.current.any` | 21.8% | 5 to 19 trucks, fleet size filed before the date, the government's score: companies on the list with a later crash |
| `size.s5_filed.current.none_round` | 78% | 5 to 19 trucks, fleet size filed before the date, the government's score: companies on the list with none, rounded |
| `size.s5_filed.current.rate` | 3.04 | 5 to 19 trucks, fleet size filed before the date, the government's score: later crash records per 100 trucks on the list |
| `size.s5_filed.approved.share` | 33.0% | 5 to 19 trucks, fleet size filed before the date, the approved version: share of later crashes |
| `size.s5_filed.approved.round` | 33% | 5 to 19 trucks, fleet size filed before the date, the approved version: the same, rounded |
| `size.s5_filed.approved.range` | 31.6 to 34.5% | 5 to 19 trucks, fleet size filed before the date, the approved version: 95% range |
| `size.s5_filed.approved.companies` | 6,177 | 5 to 19 trucks, fleet size filed before the date, the approved version: companies on the list |
| `size.s5_filed.approved.any` | 21.9% | 5 to 19 trucks, fleet size filed before the date, the approved version: companies on the list with a later crash |
| `size.s5_filed.approved.none_round` | 78% | 5 to 19 trucks, fleet size filed before the date, the approved version: companies on the list with none, rounded |
| `size.s5_filed.approved.rate` | 3.04 | 5 to 19 trucks, fleet size filed before the date, the approved version: later crash records per 100 trucks on the list |
| `size.s5_filed.approved.lead` | 0.1 | 5 to 19 trucks, fleet size filed before the date, the approved version: lead over the government's score, in points |
| `size.s5_filed.approved.lead_range` | -0.7 to 0.9 | 5 to 19 trucks, fleet size filed before the date, the approved version: 95% range of the lead |
| `size.s5_filed.simple.share` | 38.6% | 5 to 19 trucks, fleet size filed before the date, the simple rule: share of later crashes |
| `size.s5_filed.simple.round` | 39% | 5 to 19 trucks, fleet size filed before the date, the simple rule: the same, rounded |
| `size.s5_filed.simple.range` | 37.1 to 40.2% | 5 to 19 trucks, fleet size filed before the date, the simple rule: 95% range |
| `size.s5_filed.simple.companies` | 6,162 | 5 to 19 trucks, fleet size filed before the date, the simple rule: companies on the list |
| `size.s5_filed.simple.any` | 25.1% | 5 to 19 trucks, fleet size filed before the date, the simple rule: companies on the list with a later crash |
| `size.s5_filed.simple.none_round` | 75% | 5 to 19 trucks, fleet size filed before the date, the simple rule: companies on the list with none, rounded |
| `size.s5_filed.simple.rate` | 3.56 | 5 to 19 trucks, fleet size filed before the date, the simple rule: later crash records per 100 trucks on the list |
| `size.s5_filed.simple.lead` | 5.7 | 5 to 19 trucks, fleet size filed before the date, the simple rule: lead over the government's score, in points |
| `size.s5_filed.simple.lead_range` | 4.0 to 7.6 | 5 to 19 trucks, fleet size filed before the date, the simple rule: 95% range of the lead |
| `size.s5_filed.glm.share` | 42.7% | 5 to 19 trucks, fleet size filed before the date, the GLM: share of later crashes |
| `size.s5_filed.glm.round` | 43% | 5 to 19 trucks, fleet size filed before the date, the GLM: the same, rounded |
| `size.s5_filed.glm.range` | 41.1 to 44.2% | 5 to 19 trucks, fleet size filed before the date, the GLM: 95% range |
| `size.s5_filed.glm.companies` | 6,185 | 5 to 19 trucks, fleet size filed before the date, the GLM: companies on the list |
| `size.s5_filed.glm.any` | 27.6% | 5 to 19 trucks, fleet size filed before the date, the GLM: companies on the list with a later crash |
| `size.s5_filed.glm.none_round` | 72% | 5 to 19 trucks, fleet size filed before the date, the GLM: companies on the list with none, rounded |
| `size.s5_filed.glm.rate` | 3.94 | 5 to 19 trucks, fleet size filed before the date, the GLM: later crash records per 100 trucks on the list |
| `size.s5_filed.glm.lead` | 9.8 | 5 to 19 trucks, fleet size filed before the date, the GLM: lead over the government's score, in points |
| `size.s5_filed.glm.lead_range` | 8.1 to 11.3 | 5 to 19 trucks, fleet size filed before the date, the GLM: 95% range of the lead |
| `size.s5_filed.trees.share` | 44.5% | 5 to 19 trucks, fleet size filed before the date, boosted trees: share of later crashes |
| `size.s5_filed.trees.round` | 44% | 5 to 19 trucks, fleet size filed before the date, boosted trees: the same, rounded |
| `size.s5_filed.trees.range` | 43.0 to 46.3% | 5 to 19 trucks, fleet size filed before the date, boosted trees: 95% range |
| `size.s5_filed.trees.companies` | 6,205 | 5 to 19 trucks, fleet size filed before the date, boosted trees: companies on the list |
| `size.s5_filed.trees.any` | 28.7% | 5 to 19 trucks, fleet size filed before the date, boosted trees: companies on the list with a later crash |
| `size.s5_filed.trees.none_round` | 71% | 5 to 19 trucks, fleet size filed before the date, boosted trees: companies on the list with none, rounded |
| `size.s5_filed.trees.rate` | 4.10 | 5 to 19 trucks, fleet size filed before the date, boosted trees: later crash records per 100 trucks on the list |
| `size.s5_filed.trees.lead` | 11.6 | 5 to 19 trucks, fleet size filed before the date, boosted trees: lead over the government's score, in points |
| `size.s5_filed.trees.lead_range` | 10.2 to 13.3 | 5 to 19 trucks, fleet size filed before the date, boosted trees: 95% range of the lead |
| `size.s20.companies` | 24,764 | 20 to 99 trucks: companies |
| `size.s20.trucks` | 1,014,897 | 20 to 99 trucks: trucks |
| `size.s20.crashes` | 20,041 | 20 to 99 trucks: later crash records |
| `size.s20.chance` | 26.7% | 20 to 99 trucks: share a random list with the same trucks would have |
| `size.s20.chance_round` | 27% | 20 to 99 trucks: the same, rounded |
| `size.s20.picked_part` | 27% | 20 to 99 trucks: part of all trucks or miles on each list |
| `size.s20.current.share` | 42.2% | 20 to 99 trucks, the government's score: share of later crashes |
| `size.s20.current.round` | 42% | 20 to 99 trucks, the government's score: the same, rounded |
| `size.s20.current.range` | 40.9 to 43.5% | 20 to 99 trucks, the government's score: 95% range |
| `size.s20.current.companies` | 6,567 | 20 to 99 trucks, the government's score: companies on the list |
| `size.s20.current.any` | 57.3% | 20 to 99 trucks, the government's score: companies on the list with a later crash |
| `size.s20.current.none_round` | 43% | 20 to 99 trucks, the government's score: companies on the list with none, rounded |
| `size.s20.current.rate` | 3.12 | 20 to 99 trucks, the government's score: later crash records per 100 trucks on the list |
| `size.s20.approved.share` | 41.7% | 20 to 99 trucks, the approved version: share of later crashes |
| `size.s20.approved.round` | 42% | 20 to 99 trucks, the approved version: the same, rounded |
| `size.s20.approved.range` | 40.4 to 43.0% | 20 to 99 trucks, the approved version: 95% range |
| `size.s20.approved.companies` | 6,573 | 20 to 99 trucks, the approved version: companies on the list |
| `size.s20.approved.any` | 56.7% | 20 to 99 trucks, the approved version: companies on the list with a later crash |
| `size.s20.approved.none_round` | 43% | 20 to 99 trucks, the approved version: companies on the list with none, rounded |
| `size.s20.approved.rate` | 3.08 | 20 to 99 trucks, the approved version: later crash records per 100 trucks on the list |
| `size.s20.approved.lead` | -0.5 | 20 to 99 trucks, the approved version: lead over the government's score, in points |
| `size.s20.approved.lead_range` | -1.0 to 0.0 | 20 to 99 trucks, the approved version: 95% range of the lead |
| `size.s20.simple.share` | 50.2% | 20 to 99 trucks, the simple rule: share of later crashes |
| `size.s20.simple.round` | 50% | 20 to 99 trucks, the simple rule: the same, rounded |
| `size.s20.simple.range` | 49.0 to 51.5% | 20 to 99 trucks, the simple rule: 95% range |
| `size.s20.simple.companies` | 6,578 | 20 to 99 trucks, the simple rule: companies on the list |
| `size.s20.simple.any` | 67.1% | 20 to 99 trucks, the simple rule: companies on the list with a later crash |
| `size.s20.simple.none_round` | 33% | 20 to 99 trucks, the simple rule: companies on the list with none, rounded |
| `size.s20.simple.rate` | 3.71 | 20 to 99 trucks, the simple rule: later crash records per 100 trucks on the list |
| `size.s20.simple.lead` | 8.1 | 20 to 99 trucks, the simple rule: lead over the government's score, in points |
| `size.s20.simple.lead_range` | 7.0 to 9.0 | 20 to 99 trucks, the simple rule: 95% range of the lead |
| `size.s20.glm.share` | 52.9% | 20 to 99 trucks, the GLM: share of later crashes |
| `size.s20.glm.round` | 53% | 20 to 99 trucks, the GLM: the same, rounded |
| `size.s20.glm.range` | 51.7 to 54.1% | 20 to 99 trucks, the GLM: 95% range |
| `size.s20.glm.companies` | 6,556 | 20 to 99 trucks, the GLM: companies on the list |
| `size.s20.glm.any` | 69.3% | 20 to 99 trucks, the GLM: companies on the list with a later crash |
| `size.s20.glm.none_round` | 31% | 20 to 99 trucks, the GLM: companies on the list with none, rounded |
| `size.s20.glm.rate` | 3.90 | 20 to 99 trucks, the GLM: later crash records per 100 trucks on the list |
| `size.s20.glm.lead` | 10.7 | 20 to 99 trucks, the GLM: lead over the government's score, in points |
| `size.s20.glm.lead_range` | 9.7 to 11.6 | 20 to 99 trucks, the GLM: 95% range of the lead |
| `size.s20.trees.share` | 55.2% | 20 to 99 trucks, boosted trees: share of later crashes |
| `size.s20.trees.round` | 55% | 20 to 99 trucks, boosted trees: the same, rounded |
| `size.s20.trees.range` | 53.9 to 56.4% | 20 to 99 trucks, boosted trees: 95% range |
| `size.s20.trees.companies` | 6,596 | 20 to 99 trucks, boosted trees: companies on the list |
| `size.s20.trees.any` | 71.0% | 20 to 99 trucks, boosted trees: companies on the list with a later crash |
| `size.s20.trees.none_round` | 29% | 20 to 99 trucks, boosted trees: companies on the list with none, rounded |
| `size.s20.trees.rate` | 4.07 | 20 to 99 trucks, boosted trees: later crash records per 100 trucks on the list |
| `size.s20.trees.lead` | 13.0 | 20 to 99 trucks, boosted trees: lead over the government's score, in points |
| `size.s20.trees.lead_range` | 12.0 to 13.9 | 20 to 99 trucks, boosted trees: 95% range of the lead |
| `size.s20_filed.companies` | 8,923 | 20 to 99 trucks, fleet size filed before the date: companies |
| `size.s20_filed.trucks` | 355,598 | 20 to 99 trucks, fleet size filed before the date: trucks |
| `size.s20_filed.crashes` | 5,818 | 20 to 99 trucks, fleet size filed before the date: later crash records |
| `size.s20_filed.chance` | 25.7% | 20 to 99 trucks, fleet size filed before the date: share a random list with the same trucks would have |
| `size.s20_filed.chance_round` | 26% | 20 to 99 trucks, fleet size filed before the date: the same, rounded |
| `size.s20_filed.picked_part` | 26% | 20 to 99 trucks, fleet size filed before the date: part of all trucks or miles on each list |
| `size.s20_filed.current.share` | 40.4% | 20 to 99 trucks, fleet size filed before the date, the government's score: share of later crashes |
| `size.s20_filed.current.round` | 40% | 20 to 99 trucks, fleet size filed before the date, the government's score: the same, rounded |
| `size.s20_filed.current.range` | 38.2 to 42.5% | 20 to 99 trucks, fleet size filed before the date, the government's score: 95% range |
| `size.s20_filed.current.companies` | 2,287 | 20 to 99 trucks, fleet size filed before the date, the government's score: companies on the list |
| `size.s20_filed.current.any` | 49.8% | 20 to 99 trucks, fleet size filed before the date, the government's score: companies on the list with a later crash |
| `size.s20_filed.current.none_round` | 50% | 20 to 99 trucks, fleet size filed before the date, the government's score: companies on the list with none, rounded |
| `size.s20_filed.current.rate` | 2.57 | 20 to 99 trucks, fleet size filed before the date, the government's score: later crash records per 100 trucks on the list |
| `size.s20_filed.approved.share` | 39.5% | 20 to 99 trucks, fleet size filed before the date, the approved version: share of later crashes |
| `size.s20_filed.approved.round` | 40% | 20 to 99 trucks, fleet size filed before the date, the approved version: the same, rounded |
| `size.s20_filed.approved.range` | 37.4 to 41.8% | 20 to 99 trucks, fleet size filed before the date, the approved version: 95% range |
| `size.s20_filed.approved.companies` | 2,290 | 20 to 99 trucks, fleet size filed before the date, the approved version: companies on the list |
| `size.s20_filed.approved.any` | 48.9% | 20 to 99 trucks, fleet size filed before the date, the approved version: companies on the list with a later crash |
| `size.s20_filed.approved.none_round` | 51% | 20 to 99 trucks, fleet size filed before the date, the approved version: companies on the list with none, rounded |
| `size.s20_filed.approved.rate` | 2.52 | 20 to 99 trucks, fleet size filed before the date, the approved version: later crash records per 100 trucks on the list |
| `size.s20_filed.approved.lead` | -0.8 | 20 to 99 trucks, fleet size filed before the date, the approved version: lead over the government's score, in points |
| `size.s20_filed.approved.lead_range` | -1.7 to 0.4 | 20 to 99 trucks, fleet size filed before the date, the approved version: 95% range of the lead |
| `size.s20_filed.simple.share` | 50.6% | 20 to 99 trucks, fleet size filed before the date, the simple rule: share of later crashes |
| `size.s20_filed.simple.round` | 51% | 20 to 99 trucks, fleet size filed before the date, the simple rule: the same, rounded |
| `size.s20_filed.simple.range` | 48.6 to 52.9% | 20 to 99 trucks, fleet size filed before the date, the simple rule: 95% range |
| `size.s20_filed.simple.companies` | 2,294 | 20 to 99 trucks, fleet size filed before the date, the simple rule: companies on the list |
| `size.s20_filed.simple.any` | 60.9% | 20 to 99 trucks, fleet size filed before the date, the simple rule: companies on the list with a later crash |
| `size.s20_filed.simple.none_round` | 39% | 20 to 99 trucks, fleet size filed before the date, the simple rule: companies on the list with none, rounded |
| `size.s20_filed.simple.rate` | 3.22 | 20 to 99 trucks, fleet size filed before the date, the simple rule: later crash records per 100 trucks on the list |
| `size.s20_filed.simple.lead` | 10.3 | 20 to 99 trucks, fleet size filed before the date, the simple rule: lead over the government's score, in points |
| `size.s20_filed.simple.lead_range` | 8.4 to 12.2 | 20 to 99 trucks, fleet size filed before the date, the simple rule: 95% range of the lead |
| `size.s20_filed.glm.share` | 52.2% | 20 to 99 trucks, fleet size filed before the date, the GLM: share of later crashes |
| `size.s20_filed.glm.round` | 52% | 20 to 99 trucks, fleet size filed before the date, the GLM: the same, rounded |
| `size.s20_filed.glm.range` | 50.1 to 54.3% | 20 to 99 trucks, fleet size filed before the date, the GLM: 95% range |
| `size.s20_filed.glm.companies` | 2,283 | 20 to 99 trucks, fleet size filed before the date, the GLM: companies on the list |
| `size.s20_filed.glm.any` | 62.2% | 20 to 99 trucks, fleet size filed before the date, the GLM: companies on the list with a later crash |
| `size.s20_filed.glm.none_round` | 38% | 20 to 99 trucks, fleet size filed before the date, the GLM: companies on the list with none, rounded |
| `size.s20_filed.glm.rate` | 3.32 | 20 to 99 trucks, fleet size filed before the date, the GLM: later crash records per 100 trucks on the list |
| `size.s20_filed.glm.lead` | 11.8 | 20 to 99 trucks, fleet size filed before the date, the GLM: lead over the government's score, in points |
| `size.s20_filed.glm.lead_range` | 10.0 to 13.7 | 20 to 99 trucks, fleet size filed before the date, the GLM: 95% range of the lead |
| `size.s20_filed.trees.share` | 53.6% | 20 to 99 trucks, fleet size filed before the date, boosted trees: share of later crashes |
| `size.s20_filed.trees.round` | 54% | 20 to 99 trucks, fleet size filed before the date, boosted trees: the same, rounded |
| `size.s20_filed.trees.range` | 51.3 to 55.6% | 20 to 99 trucks, fleet size filed before the date, boosted trees: 95% range |
| `size.s20_filed.trees.companies` | 2,303 | 20 to 99 trucks, fleet size filed before the date, boosted trees: companies on the list |
| `size.s20_filed.trees.any` | 63.0% | 20 to 99 trucks, fleet size filed before the date, boosted trees: companies on the list with a later crash |
| `size.s20_filed.trees.none_round` | 37% | 20 to 99 trucks, fleet size filed before the date, boosted trees: companies on the list with none, rounded |
| `size.s20_filed.trees.rate` | 3.41 | 20 to 99 trucks, fleet size filed before the date, boosted trees: later crash records per 100 trucks on the list |
| `size.s20_filed.trees.lead` | 13.2 | 20 to 99 trucks, fleet size filed before the date, boosted trees: lead over the government's score, in points |
| `size.s20_filed.trees.lead_range` | 11.2 to 15.0 | 20 to 99 trucks, fleet size filed before the date, boosted trees: 95% range of the lead |
| `size.s100.companies` | 5,513 | 100 to 999 trucks: companies |
| `size.s100.trucks` | 1,369,044 | 100 to 999 trucks: trucks |
| `size.s100.crashes` | 19,388 | 100 to 999 trucks: later crash records |
| `size.s100.chance` | 31.3% | 100 to 999 trucks: share a random list with the same trucks would have |
| `size.s100.chance_round` | 31% | 100 to 999 trucks: the same, rounded |
| `size.s100.picked_part` | 31% | 100 to 999 trucks: part of all trucks or miles on each list |
| `size.s100.current.share` | 46.7% | 100 to 999 trucks, the government's score: share of later crashes |
| `size.s100.current.round` | 47% | 100 to 999 trucks, the government's score: the same, rounded |
| `size.s100.current.range` | 44.1 to 49.0% | 100 to 999 trucks, the government's score: 95% range |
| `size.s100.current.companies` | 1,658 | 100 to 999 trucks, the government's score: companies on the list |
| `size.s100.current.any` | 84.4% | 100 to 999 trucks, the government's score: companies on the list with a later crash |
| `size.s100.current.none_round` | 16% | 100 to 999 trucks, the government's score: companies on the list with none, rounded |
| `size.s100.current.rate` | 2.10 | 100 to 999 trucks, the government's score: later crash records per 100 trucks on the list |
| `size.s100.approved.share` | 47.1% | 100 to 999 trucks, the approved version: share of later crashes |
| `size.s100.approved.round` | 47% | 100 to 999 trucks, the approved version: the same, rounded |
| `size.s100.approved.range` | 44.6 to 49.6% | 100 to 999 trucks, the approved version: 95% range |
| `size.s100.approved.companies` | 1,678 | 100 to 999 trucks, the approved version: companies on the list |
| `size.s100.approved.any` | 83.4% | 100 to 999 trucks, the approved version: companies on the list with a later crash |
| `size.s100.approved.none_round` | 17% | 100 to 999 trucks, the approved version: companies on the list with none, rounded |
| `size.s100.approved.rate` | 2.12 | 100 to 999 trucks, the approved version: later crash records per 100 trucks on the list |
| `size.s100.approved.lead` | 0.5 | 100 to 999 trucks, the approved version: lead over the government's score, in points |
| `size.s100.approved.lead_range` | -0.6 to 1.6 | 100 to 999 trucks, the approved version: 95% range of the lead |
| `size.s100.simple.share` | 63.3% | 100 to 999 trucks, the simple rule: share of later crashes |
| `size.s100.simple.round` | 63% | 100 to 999 trucks, the simple rule: the same, rounded |
| `size.s100.simple.range` | 61.2 to 65.3% | 100 to 999 trucks, the simple rule: 95% range |
| `size.s100.simple.companies` | 1,698 | 100 to 999 trucks, the simple rule: companies on the list |
| `size.s100.simple.any` | 95.6% | 100 to 999 trucks, the simple rule: companies on the list with a later crash |
| `size.s100.simple.none_round` | 4% | 100 to 999 trucks, the simple rule: companies on the list with none, rounded |
| `size.s100.simple.rate` | 2.85 | 100 to 999 trucks, the simple rule: later crash records per 100 trucks on the list |
| `size.s100.simple.lead` | 16.7 | 100 to 999 trucks, the simple rule: lead over the government's score, in points |
| `size.s100.simple.lead_range` | 14.8 to 18.3 | 100 to 999 trucks, the simple rule: 95% range of the lead |
| `size.s100.glm.share` | 64.4% | 100 to 999 trucks, the GLM: share of later crashes |
| `size.s100.glm.round` | 64% | 100 to 999 trucks, the GLM: the same, rounded |
| `size.s100.glm.range` | 62.1 to 66.3% | 100 to 999 trucks, the GLM: 95% range |
| `size.s100.glm.companies` | 1,686 | 100 to 999 trucks, the GLM: companies on the list |
| `size.s100.glm.any` | 95.8% | 100 to 999 trucks, the GLM: companies on the list with a later crash |
| `size.s100.glm.none_round` | 4% | 100 to 999 trucks, the GLM: companies on the list with none, rounded |
| `size.s100.glm.rate` | 2.90 | 100 to 999 trucks, the GLM: later crash records per 100 trucks on the list |
| `size.s100.glm.lead` | 17.7 | 100 to 999 trucks, the GLM: lead over the government's score, in points |
| `size.s100.glm.lead_range` | 15.8 to 19.2 | 100 to 999 trucks, the GLM: 95% range of the lead |
| `size.s100.trees.share` | 65.4% | 100 to 999 trucks, boosted trees: share of later crashes |
| `size.s100.trees.round` | 65% | 100 to 999 trucks, boosted trees: the same, rounded |
| `size.s100.trees.range` | 63.2 to 67.4% | 100 to 999 trucks, boosted trees: 95% range |
| `size.s100.trees.companies` | 1,694 | 100 to 999 trucks, boosted trees: companies on the list |
| `size.s100.trees.any` | 96.2% | 100 to 999 trucks, boosted trees: companies on the list with a later crash |
| `size.s100.trees.none_round` | 4% | 100 to 999 trucks, boosted trees: companies on the list with none, rounded |
| `size.s100.trees.rate` | 2.94 | 100 to 999 trucks, boosted trees: later crash records per 100 trucks on the list |
| `size.s100.trees.lead` | 18.8 | 100 to 999 trucks, boosted trees: lead over the government's score, in points |
| `size.s100.trees.lead_range` | 17.1 to 20.4 | 100 to 999 trucks, boosted trees: 95% range of the lead |
| `size.s100_filed.companies` | 1,656 | 100 to 999 trucks, fleet size filed before the date: companies |
| `size.s100_filed.trucks` | 405,914 | 100 to 999 trucks, fleet size filed before the date: trucks |
| `size.s100_filed.crashes` | 4,808 | 100 to 999 trucks, fleet size filed before the date: later crash records |
| `size.s100_filed.chance` | 31.9% | 100 to 999 trucks, fleet size filed before the date: share a random list with the same trucks would have |
| `size.s100_filed.chance_round` | 32% | 100 to 999 trucks, fleet size filed before the date: the same, rounded |
| `size.s100_filed.picked_part` | 32% | 100 to 999 trucks, fleet size filed before the date: part of all trucks or miles on each list |
| `size.s100_filed.current.share` | 45.8% | 100 to 999 trucks, fleet size filed before the date, the government's score: share of later crashes |
| `size.s100_filed.current.round` | 46% | 100 to 999 trucks, fleet size filed before the date, the government's score: the same, rounded |
| `size.s100_filed.current.range` | 41.5 to 50.4% | 100 to 999 trucks, fleet size filed before the date, the government's score: 95% range |
| `size.s100_filed.current.companies` | 491 | 100 to 999 trucks, fleet size filed before the date, the government's score: companies on the list |
| `size.s100_filed.current.any` | 75.8% | 100 to 999 trucks, fleet size filed before the date, the government's score: companies on the list with a later crash |
| `size.s100_filed.current.none_round` | 24% | 100 to 999 trucks, fleet size filed before the date, the government's score: companies on the list with none, rounded |
| `size.s100_filed.current.rate` | 1.70 | 100 to 999 trucks, fleet size filed before the date, the government's score: later crash records per 100 trucks on the list |
| `size.s100_filed.approved.share` | 45.1% | 100 to 999 trucks, fleet size filed before the date, the approved version: share of later crashes |
| `size.s100_filed.approved.round` | 45% | 100 to 999 trucks, fleet size filed before the date, the approved version: the same, rounded |
| `size.s100_filed.approved.range` | 40.5 to 49.4% | 100 to 999 trucks, fleet size filed before the date, the approved version: 95% range |
| `size.s100_filed.approved.companies` | 499 | 100 to 999 trucks, fleet size filed before the date, the approved version: companies on the list |
| `size.s100_filed.approved.any` | 74.8% | 100 to 999 trucks, fleet size filed before the date, the approved version: companies on the list with a later crash |
| `size.s100_filed.approved.none_round` | 25% | 100 to 999 trucks, fleet size filed before the date, the approved version: companies on the list with none, rounded |
| `size.s100_filed.approved.rate` | 1.67 | 100 to 999 trucks, fleet size filed before the date, the approved version: later crash records per 100 trucks on the list |
| `size.s100_filed.approved.lead` | -0.7 | 100 to 999 trucks, fleet size filed before the date, the approved version: lead over the government's score, in points |
| `size.s100_filed.approved.lead_range` | -3.0 to 1.2 | 100 to 999 trucks, fleet size filed before the date, the approved version: 95% range of the lead |
| `size.s100_filed.simple.share` | 66.5% | 100 to 999 trucks, fleet size filed before the date, the simple rule: share of later crashes |
| `size.s100_filed.simple.round` | 66% | 100 to 999 trucks, fleet size filed before the date, the simple rule: the same, rounded |
| `size.s100_filed.simple.range` | 62.6 to 69.7% | 100 to 999 trucks, fleet size filed before the date, the simple rule: 95% range |
| `size.s100_filed.simple.companies` | 508 | 100 to 999 trucks, fleet size filed before the date, the simple rule: companies on the list |
| `size.s100_filed.simple.any` | 91.1% | 100 to 999 trucks, fleet size filed before the date, the simple rule: companies on the list with a later crash |
| `size.s100_filed.simple.none_round` | 9% | 100 to 999 trucks, fleet size filed before the date, the simple rule: companies on the list with none, rounded |
| `size.s100_filed.simple.rate` | 2.46 | 100 to 999 trucks, fleet size filed before the date, the simple rule: later crash records per 100 trucks on the list |
| `size.s100_filed.simple.lead` | 20.6 | 100 to 999 trucks, fleet size filed before the date, the simple rule: lead over the government's score, in points |
| `size.s100_filed.simple.lead_range` | 17.1 to 23.6 | 100 to 999 trucks, fleet size filed before the date, the simple rule: 95% range of the lead |
| `size.s100_filed.glm.share` | 65.3% | 100 to 999 trucks, fleet size filed before the date, the GLM: share of later crashes |
| `size.s100_filed.glm.round` | 65% | 100 to 999 trucks, fleet size filed before the date, the GLM: the same, rounded |
| `size.s100_filed.glm.range` | 61.2 to 68.4% | 100 to 999 trucks, fleet size filed before the date, the GLM: 95% range |
| `size.s100_filed.glm.companies` | 502 | 100 to 999 trucks, fleet size filed before the date, the GLM: companies on the list |
| `size.s100_filed.glm.any` | 89.6% | 100 to 999 trucks, fleet size filed before the date, the GLM: companies on the list with a later crash |
| `size.s100_filed.glm.none_round` | 10% | 100 to 999 trucks, fleet size filed before the date, the GLM: companies on the list with none, rounded |
| `size.s100_filed.glm.rate` | 2.42 | 100 to 999 trucks, fleet size filed before the date, the GLM: later crash records per 100 trucks on the list |
| `size.s100_filed.glm.lead` | 19.5 | 100 to 999 trucks, fleet size filed before the date, the GLM: lead over the government's score, in points |
| `size.s100_filed.glm.lead_range` | 15.9 to 22.3 | 100 to 999 trucks, fleet size filed before the date, the GLM: 95% range of the lead |
| `size.s100_filed.trees.share` | 66.0% | 100 to 999 trucks, fleet size filed before the date, boosted trees: share of later crashes |
| `size.s100_filed.trees.round` | 66% | 100 to 999 trucks, fleet size filed before the date, boosted trees: the same, rounded |
| `size.s100_filed.trees.range` | 62.2 to 69.7% | 100 to 999 trucks, fleet size filed before the date, boosted trees: 95% range |
| `size.s100_filed.trees.companies` | 505 | 100 to 999 trucks, fleet size filed before the date, boosted trees: companies on the list |
| `size.s100_filed.trees.any` | 90.9% | 100 to 999 trucks, fleet size filed before the date, boosted trees: companies on the list with a later crash |
| `size.s100_filed.trees.none_round` | 9% | 100 to 999 trucks, fleet size filed before the date, boosted trees: companies on the list with none, rounded |
| `size.s100_filed.trees.rate` | 2.44 | 100 to 999 trucks, fleet size filed before the date, boosted trees: later crash records per 100 trucks on the list |
| `size.s100_filed.trees.lead` | 20.2 | 100 to 999 trucks, fleet size filed before the date, boosted trees: lead over the government's score, in points |
| `size.s100_filed.trees.lead_range` | 16.6 to 23.5 | 100 to 999 trucks, fleet size filed before the date, boosted trees: 95% range of the lead |
| `size.s1000.companies` | 394 | 1,000 or more trucks: companies |
| `size.s1000.trucks` | 1,424,482 | 1,000 or more trucks: trucks |
| `size.s1000.crashes` | 14,163 | 1,000 or more trucks: later crash records |
| `size.s1000.chance` | 36.8% | 1,000 or more trucks: share a random list with the same trucks would have |
| `size.s1000.chance_round` | 37% | 1,000 or more trucks: the same, rounded |
| `size.s1000.picked_part` | 37% | 1,000 or more trucks: part of all trucks or miles on each list |
| `size.s1000.current.share` | 48.6% | 1,000 or more trucks, the government's score: share of later crashes |
| `size.s1000.current.round` | 49% | 1,000 or more trucks, the government's score: the same, rounded |
| `size.s1000.current.range` | 38.1 to 58.6% | 1,000 or more trucks, the government's score: 95% range |
| `size.s1000.current.companies` | 154 | 1,000 or more trucks, the government's score: companies on the list |
| `size.s1000.current.any` | 96.1% | 1,000 or more trucks, the government's score: companies on the list with a later crash |
| `size.s1000.current.none_round` | 4% | 1,000 or more trucks, the government's score: companies on the list with none, rounded |
| `size.s1000.current.rate` | 1.32 | 1,000 or more trucks, the government's score: later crash records per 100 trucks on the list |
| `size.s1000.approved.share` | 51.2% | 1,000 or more trucks, the approved version: share of later crashes |
| `size.s1000.approved.round` | 51% | 1,000 or more trucks, the approved version: the same, rounded |
| `size.s1000.approved.range` | 35.7 to 62.0% | 1,000 or more trucks, the approved version: 95% range |
| `size.s1000.approved.companies` | 160 | 1,000 or more trucks, the approved version: companies on the list |
| `size.s1000.approved.any` | 96.2% | 1,000 or more trucks, the approved version: companies on the list with a later crash |
| `size.s1000.approved.none_round` | 4% | 1,000 or more trucks, the approved version: companies on the list with none, rounded |
| `size.s1000.approved.rate` | 1.39 | 1,000 or more trucks, the approved version: later crash records per 100 trucks on the list |
| `size.s1000.approved.lead` | 2.6 | 1,000 or more trucks, the approved version: lead over the government's score, in points |
| `size.s1000.approved.lead_range` | -9.2 to 10.6 | 1,000 or more trucks, the approved version: 95% range of the lead |
| `size.s1000.simple.share` | 79.9% | 1,000 or more trucks, the simple rule: share of later crashes |
| `size.s1000.simple.round` | 80% | 1,000 or more trucks, the simple rule: the same, rounded |
| `size.s1000.simple.range` | 69.5 to 86.0% | 1,000 or more trucks, the simple rule: 95% range |
| `size.s1000.simple.companies` | 165 | 1,000 or more trucks, the simple rule: companies on the list |
| `size.s1000.simple.any` | 100.0% | 1,000 or more trucks, the simple rule: companies on the list with a later crash |
| `size.s1000.simple.none_round` | 0% | 1,000 or more trucks, the simple rule: companies on the list with none, rounded |
| `size.s1000.simple.rate` | 2.17 | 1,000 or more trucks, the simple rule: later crash records per 100 trucks on the list |
| `size.s1000.simple.lead` | 31.3 | 1,000 or more trucks, the simple rule: lead over the government's score, in points |
| `size.s1000.simple.lead_range` | 23.1 to 38.3 | 1,000 or more trucks, the simple rule: 95% range of the lead |
| `size.s1000.glm.share` | 79.5% | 1,000 or more trucks, the GLM: share of later crashes |
| `size.s1000.glm.round` | 80% | 1,000 or more trucks, the GLM: the same, rounded |
| `size.s1000.glm.range` | 68.9 to 85.1% | 1,000 or more trucks, the GLM: 95% range |
| `size.s1000.glm.companies` | 161 | 1,000 or more trucks, the GLM: companies on the list |
| `size.s1000.glm.any` | 100.0% | 1,000 or more trucks, the GLM: companies on the list with a later crash |
| `size.s1000.glm.none_round` | 0% | 1,000 or more trucks, the GLM: companies on the list with none, rounded |
| `size.s1000.glm.rate` | 2.16 | 1,000 or more trucks, the GLM: later crash records per 100 trucks on the list |
| `size.s1000.glm.lead` | 30.9 | 1,000 or more trucks, the GLM: lead over the government's score, in points |
| `size.s1000.glm.lead_range` | 22.4 to 38.0 | 1,000 or more trucks, the GLM: 95% range of the lead |
| `size.s1000.trees.share` | 79.8% | 1,000 or more trucks, boosted trees: share of later crashes |
| `size.s1000.trees.round` | 80% | 1,000 or more trucks, boosted trees: the same, rounded |
| `size.s1000.trees.range` | 69.9 to 85.8% | 1,000 or more trucks, boosted trees: 95% range |
| `size.s1000.trees.companies` | 165 | 1,000 or more trucks, boosted trees: companies on the list |
| `size.s1000.trees.any` | 100.0% | 1,000 or more trucks, boosted trees: companies on the list with a later crash |
| `size.s1000.trees.none_round` | 0% | 1,000 or more trucks, boosted trees: companies on the list with none, rounded |
| `size.s1000.trees.rate` | 2.17 | 1,000 or more trucks, boosted trees: later crash records per 100 trucks on the list |
| `size.s1000.trees.lead` | 31.3 | 1,000 or more trucks, boosted trees: lead over the government's score, in points |
| `size.s1000.trees.lead_range` | 23.1 to 38.3 | 1,000 or more trucks, boosted trees: 95% range of the lead |
| `size.s1000_filed.companies` | 92 | 1,000 or more trucks, fleet size filed before the date: companies |
| `size.s1000_filed.trucks` | 411,890 | 1,000 or more trucks, fleet size filed before the date: trucks |
| `size.s1000_filed.crashes` | 3,733 | 1,000 or more trucks, fleet size filed before the date: later crash records |
| `size.s1000_filed.chance` | 24.1% | 1,000 or more trucks, fleet size filed before the date: share a random list with the same trucks would have |
| `size.s1000_filed.chance_round` | 24% | 1,000 or more trucks, fleet size filed before the date: the same, rounded |
| `size.s1000_filed.picked_part` | 24% | 1,000 or more trucks, fleet size filed before the date: part of all trucks or miles on each list |
| `size.s1000_filed.current.share` | 49.5% | 1,000 or more trucks, fleet size filed before the date, the government's score: share of later crashes |
| `size.s1000_filed.current.round` | 49% | 1,000 or more trucks, fleet size filed before the date, the government's score: the same, rounded |
| `size.s1000_filed.current.range` | 25.1 to 73.6% | 1,000 or more trucks, fleet size filed before the date, the government's score: 95% range |
| `size.s1000_filed.current.companies` | 35 | 1,000 or more trucks, fleet size filed before the date, the government's score: companies on the list |
| `size.s1000_filed.current.any` | 97.1% | 1,000 or more trucks, fleet size filed before the date, the government's score: companies on the list with a later crash |
| `size.s1000_filed.current.none_round` | 3% | 1,000 or more trucks, fleet size filed before the date, the government's score: companies on the list with none, rounded |
| `size.s1000_filed.current.rate` | 1.83 | 1,000 or more trucks, fleet size filed before the date, the government's score: later crash records per 100 trucks on the list |
| `size.s1000_filed.approved.share` | 50.2% | 1,000 or more trucks, fleet size filed before the date, the approved version: share of later crashes |
| `size.s1000_filed.approved.round` | 50% | 1,000 or more trucks, fleet size filed before the date, the approved version: the same, rounded |
| `size.s1000_filed.approved.range` | 25.8 to 74.0% | 1,000 or more trucks, fleet size filed before the date, the approved version: 95% range |
| `size.s1000_filed.approved.companies` | 33 | 1,000 or more trucks, fleet size filed before the date, the approved version: companies on the list |
| `size.s1000_filed.approved.any` | 97.0% | 1,000 or more trucks, fleet size filed before the date, the approved version: companies on the list with a later crash |
| `size.s1000_filed.approved.none_round` | 3% | 1,000 or more trucks, fleet size filed before the date, the approved version: companies on the list with none, rounded |
| `size.s1000_filed.approved.rate` | 1.86 | 1,000 or more trucks, fleet size filed before the date, the approved version: later crash records per 100 trucks on the list |
| `size.s1000_filed.approved.lead` | 0.7 | 1,000 or more trucks, fleet size filed before the date, the approved version: lead over the government's score, in points |
| `size.s1000_filed.approved.lead_range` | -4.2 to 4.2 | 1,000 or more trucks, fleet size filed before the date, the approved version: 95% range of the lead |
| `size.s1000_filed.simple.share` | 62.5% | 1,000 or more trucks, fleet size filed before the date, the simple rule: share of later crashes |
| `size.s1000_filed.simple.round` | 62% | 1,000 or more trucks, fleet size filed before the date, the simple rule: the same, rounded |
| `size.s1000_filed.simple.range` | 36.3 to 83.8% | 1,000 or more trucks, fleet size filed before the date, the simple rule: 95% range |
| `size.s1000_filed.simple.companies` | 29 | 1,000 or more trucks, fleet size filed before the date, the simple rule: companies on the list |
| `size.s1000_filed.simple.any` | 100.0% | 1,000 or more trucks, fleet size filed before the date, the simple rule: companies on the list with a later crash |
| `size.s1000_filed.simple.none_round` | 0% | 1,000 or more trucks, fleet size filed before the date, the simple rule: companies on the list with none, rounded |
| `size.s1000_filed.simple.rate` | 2.32 | 1,000 or more trucks, fleet size filed before the date, the simple rule: later crash records per 100 trucks on the list |
| `size.s1000_filed.simple.lead` | 13.0 | 1,000 or more trucks, fleet size filed before the date, the simple rule: lead over the government's score, in points |
| `size.s1000_filed.simple.lead_range` | 4.5 to 23.3 | 1,000 or more trucks, fleet size filed before the date, the simple rule: 95% range of the lead |
| `size.s1000_filed.glm.share` | 60.7% | 1,000 or more trucks, fleet size filed before the date, the GLM: share of later crashes |
| `size.s1000_filed.glm.round` | 61% | 1,000 or more trucks, fleet size filed before the date, the GLM: the same, rounded |
| `size.s1000_filed.glm.range` | 34.8 to 82.7% | 1,000 or more trucks, fleet size filed before the date, the GLM: 95% range |
| `size.s1000_filed.glm.companies` | 30 | 1,000 or more trucks, fleet size filed before the date, the GLM: companies on the list |
| `size.s1000_filed.glm.any` | 100.0% | 1,000 or more trucks, fleet size filed before the date, the GLM: companies on the list with a later crash |
| `size.s1000_filed.glm.none_round` | 0% | 1,000 or more trucks, fleet size filed before the date, the GLM: companies on the list with none, rounded |
| `size.s1000_filed.glm.rate` | 2.25 | 1,000 or more trucks, fleet size filed before the date, the GLM: later crash records per 100 trucks on the list |
| `size.s1000_filed.glm.lead` | 11.3 | 1,000 or more trucks, fleet size filed before the date, the GLM: lead over the government's score, in points |
| `size.s1000_filed.glm.lead_range` | 1.1 to 21.6 | 1,000 or more trucks, fleet size filed before the date, the GLM: 95% range of the lead |
| `size.s1000_filed.trees.share` | 62.6% | 1,000 or more trucks, fleet size filed before the date, boosted trees: share of later crashes |
| `size.s1000_filed.trees.round` | 63% | 1,000 or more trucks, fleet size filed before the date, boosted trees: the same, rounded |
| `size.s1000_filed.trees.range` | 36.1 to 83.7% | 1,000 or more trucks, fleet size filed before the date, boosted trees: 95% range |
| `size.s1000_filed.trees.companies` | 29 | 1,000 or more trucks, fleet size filed before the date, boosted trees: companies on the list |
| `size.s1000_filed.trees.any` | 100.0% | 1,000 or more trucks, fleet size filed before the date, boosted trees: companies on the list with a later crash |
| `size.s1000_filed.trees.none_round` | 0% | 1,000 or more trucks, fleet size filed before the date, boosted trees: companies on the list with none, rounded |
| `size.s1000_filed.trees.rate` | 2.32 | 1,000 or more trucks, fleet size filed before the date, boosted trees: later crash records per 100 trucks on the list |
| `size.s1000_filed.trees.lead` | 13.2 | 1,000 or more trucks, fleet size filed before the date, boosted trees: lead over the government's score, in points |
| `size.s1000_filed.trees.lead_range` | 4.3 to 23.2 | 1,000 or more trucks, fleet size filed before the date, boosted trees: 95% range of the lead |

## check

The ways the result could be wrong.

| Name | Shown as | What it is |
|---|---|---|
| `check.filed.companies` | 121,323 | Only fleet sizes filed before the forecast date: companies |
| `check.filed.trucks` | 1,574,120 | Only fleet sizes filed before the forecast date: trucks |
| `check.filed.crashes` | 23,914 | Only fleet sizes filed before the forecast date: later crash records |
| `check.filed.chance` | 23.6% | Only fleet sizes filed before the forecast date: share a random list with the same trucks would have |
| `check.filed.chance_round` | 24% | Only fleet sizes filed before the forecast date: the same, rounded |
| `check.filed.picked_part` | 25% | Only fleet sizes filed before the forecast date: part of all trucks or miles on each list |
| `check.filed.current.share` | 37.5% | Only fleet sizes filed before the forecast date, the government's score: share of later crashes |
| `check.filed.current.round` | 37% | Only fleet sizes filed before the forecast date, the government's score: the same, rounded |
| `check.filed.current.range` | 33.1 to 41.6% | Only fleet sizes filed before the forecast date, the government's score: 95% range |
| `check.filed.current.companies` | 18,829 | Only fleet sizes filed before the forecast date, the government's score: companies on the list |
| `check.filed.current.any` | 19.5% | Only fleet sizes filed before the forecast date, the government's score: companies on the list with a later crash |
| `check.filed.current.none_round` | 81% | Only fleet sizes filed before the forecast date, the government's score: companies on the list with none, rounded |
| `check.filed.current.rate` | 2.25 | Only fleet sizes filed before the forecast date, the government's score: later crash records per 100 trucks on the list |
| `check.filed.approved.share` | 37.3% | Only fleet sizes filed before the forecast date, the approved version: share of later crashes |
| `check.filed.approved.round` | 37% | Only fleet sizes filed before the forecast date, the approved version: the same, rounded |
| `check.filed.approved.range` | 33.1 to 41.3% | Only fleet sizes filed before the forecast date, the approved version: 95% range |
| `check.filed.approved.companies` | 18,844 | Only fleet sizes filed before the forecast date, the approved version: companies on the list |
| `check.filed.approved.any` | 19.4% | Only fleet sizes filed before the forecast date, the approved version: companies on the list with a later crash |
| `check.filed.approved.none_round` | 81% | Only fleet sizes filed before the forecast date, the approved version: companies on the list with none, rounded |
| `check.filed.approved.rate` | 2.24 | Only fleet sizes filed before the forecast date, the approved version: later crash records per 100 trucks on the list |
| `check.filed.approved.lead` | -0.2 | Only fleet sizes filed before the forecast date, the approved version: lead over the government's score, in points |
| `check.filed.approved.lead_range` | -1.1 to 0.6 | Only fleet sizes filed before the forecast date, the approved version: 95% range of the lead |
| `check.filed.simple.share` | 47.7% | Only fleet sizes filed before the forecast date, the simple rule: share of later crashes |
| `check.filed.simple.round` | 48% | Only fleet sizes filed before the forecast date, the simple rule: the same, rounded |
| `check.filed.simple.range` | 43.0 to 51.2% | Only fleet sizes filed before the forecast date, the simple rule: 95% range |
| `check.filed.simple.companies` | 18,842 | Only fleet sizes filed before the forecast date, the simple rule: companies on the list |
| `check.filed.simple.any` | 22.6% | Only fleet sizes filed before the forecast date, the simple rule: companies on the list with a later crash |
| `check.filed.simple.none_round` | 77% | Only fleet sizes filed before the forecast date, the simple rule: companies on the list with none, rounded |
| `check.filed.simple.rate` | 2.86 | Only fleet sizes filed before the forecast date, the simple rule: later crash records per 100 trucks on the list |
| `check.filed.simple.lead` | 10.2 | Only fleet sizes filed before the forecast date, the simple rule: lead over the government's score, in points |
| `check.filed.simple.lead_range` | 8.3 to 11.9 | Only fleet sizes filed before the forecast date, the simple rule: 95% range of the lead |
| `check.filed.glm.share` | 49.0% | Only fleet sizes filed before the forecast date, the GLM: share of later crashes |
| `check.filed.glm.round` | 49% | Only fleet sizes filed before the forecast date, the GLM: the same, rounded |
| `check.filed.glm.range` | 44.4 to 52.5% | Only fleet sizes filed before the forecast date, the GLM: 95% range |
| `check.filed.glm.companies` | 18,949 | Only fleet sizes filed before the forecast date, the GLM: companies on the list |
| `check.filed.glm.any` | 24.0% | Only fleet sizes filed before the forecast date, the GLM: companies on the list with a later crash |
| `check.filed.glm.none_round` | 76% | Only fleet sizes filed before the forecast date, the GLM: companies on the list with none, rounded |
| `check.filed.glm.rate` | 2.94 | Only fleet sizes filed before the forecast date, the GLM: later crash records per 100 trucks on the list |
| `check.filed.glm.lead` | 11.5 | Only fleet sizes filed before the forecast date, the GLM: lead over the government's score, in points |
| `check.filed.glm.lead_range` | 9.4 to 13.1 | Only fleet sizes filed before the forecast date, the GLM: 95% range of the lead |
| `check.filed.trees.share` | 50.5% | Only fleet sizes filed before the forecast date, boosted trees: share of later crashes |
| `check.filed.trees.round` | 51% | Only fleet sizes filed before the forecast date, boosted trees: the same, rounded |
| `check.filed.trees.range` | 45.7 to 54.1% | Only fleet sizes filed before the forecast date, boosted trees: 95% range |
| `check.filed.trees.companies` | 18,917 | Only fleet sizes filed before the forecast date, boosted trees: companies on the list |
| `check.filed.trees.any` | 25.1% | Only fleet sizes filed before the forecast date, boosted trees: companies on the list with a later crash |
| `check.filed.trees.none_round` | 75% | Only fleet sizes filed before the forecast date, boosted trees: companies on the list with none, rounded |
| `check.filed.trees.rate` | 3.03 | Only fleet sizes filed before the forecast date, boosted trees: later crash records per 100 trucks on the list |
| `check.filed.trees.lead` | 13.1 | Only fleet sizes filed before the forecast date, boosted trees: lead over the government's score, in points |
| `check.filed.trees.lead_range` | 11.1 to 14.8 | Only fleet sizes filed before the forecast date, boosted trees: 95% range of the lead |
| `check.fits.companies` | 245,324 | Only fleet sizes that fit the trucks seen at inspections: companies |
| `check.fits.trucks` | 4,039,035 | Only fleet sizes that fit the trucks seen at inspections: trucks |
| `check.fits.crashes` | 74,201 | Only fleet sizes that fit the trucks seen at inspections: later crash records |
| `check.fits.chance` | 29.1% | Only fleet sizes that fit the trucks seen at inspections: share a random list with the same trucks would have |
| `check.fits.chance_round` | 29% | Only fleet sizes that fit the trucks seen at inspections: the same, rounded |
| `check.fits.picked_part` | 32% | Only fleet sizes that fit the trucks seen at inspections: part of all trucks or miles on each list |
| `check.fits.current.share` | 39.6% | Only fleet sizes that fit the trucks seen at inspections, the government's score: share of later crashes |
| `check.fits.current.round` | 40% | Only fleet sizes that fit the trucks seen at inspections, the government's score: the same, rounded |
| `check.fits.current.range` | 37.5 to 41.5% | Only fleet sizes that fit the trucks seen at inspections, the government's score: 95% range |
| `check.fits.current.companies` | 33,774 | Only fleet sizes that fit the trucks seen at inspections, the government's score: companies on the list |
| `check.fits.current.any` | 29.0% | Only fleet sizes that fit the trucks seen at inspections, the government's score: companies on the list with a later crash |
| `check.fits.current.none_round` | 71% | Only fleet sizes that fit the trucks seen at inspections, the government's score: companies on the list with none, rounded |
| `check.fits.current.rate` | 2.30 | Only fleet sizes that fit the trucks seen at inspections, the government's score: later crash records per 100 trucks on the list |
| `check.fits.approved.share` | 40.4% | Only fleet sizes that fit the trucks seen at inspections, the approved version: share of later crashes |
| `check.fits.approved.round` | 40% | Only fleet sizes that fit the trucks seen at inspections, the approved version: the same, rounded |
| `check.fits.approved.range` | 38.1 to 42.7% | Only fleet sizes that fit the trucks seen at inspections, the approved version: 95% range |
| `check.fits.approved.companies` | 33,813 | Only fleet sizes that fit the trucks seen at inspections, the approved version: companies on the list |
| `check.fits.approved.any` | 28.9% | Only fleet sizes that fit the trucks seen at inspections, the approved version: companies on the list with a later crash |
| `check.fits.approved.none_round` | 71% | Only fleet sizes that fit the trucks seen at inspections, the approved version: companies on the list with none, rounded |
| `check.fits.approved.rate` | 2.35 | Only fleet sizes that fit the trucks seen at inspections, the approved version: later crash records per 100 trucks on the list |
| `check.fits.approved.lead` | 0.8 | Only fleet sizes that fit the trucks seen at inspections, the approved version: lead over the government's score, in points |
| `check.fits.approved.lead_range` | -0.4 to 2.3 | Only fleet sizes that fit the trucks seen at inspections, the approved version: 95% range of the lead |
| `check.fits.simple.share` | 51.8% | Only fleet sizes that fit the trucks seen at inspections, the simple rule: share of later crashes |
| `check.fits.simple.round` | 52% | Only fleet sizes that fit the trucks seen at inspections, the simple rule: the same, rounded |
| `check.fits.simple.range` | 49.1 to 53.5% | Only fleet sizes that fit the trucks seen at inspections, the simple rule: 95% range |
| `check.fits.simple.companies` | 33,833 | Only fleet sizes that fit the trucks seen at inspections, the simple rule: companies on the list |
| `check.fits.simple.any` | 32.6% | Only fleet sizes that fit the trucks seen at inspections, the simple rule: companies on the list with a later crash |
| `check.fits.simple.none_round` | 67% | Only fleet sizes that fit the trucks seen at inspections, the simple rule: companies on the list with none, rounded |
| `check.fits.simple.rate` | 3.01 | Only fleet sizes that fit the trucks seen at inspections, the simple rule: later crash records per 100 trucks on the list |
| `check.fits.simple.lead` | 12.2 | Only fleet sizes that fit the trucks seen at inspections, the simple rule: lead over the government's score, in points |
| `check.fits.simple.lead_range` | 10.4 to 13.4 | Only fleet sizes that fit the trucks seen at inspections, the simple rule: 95% range of the lead |
| `check.fits.glm.share` | 53.8% | Only fleet sizes that fit the trucks seen at inspections, the GLM: share of later crashes |
| `check.fits.glm.round` | 54% | Only fleet sizes that fit the trucks seen at inspections, the GLM: the same, rounded |
| `check.fits.glm.range` | 51.1 to 55.6% | Only fleet sizes that fit the trucks seen at inspections, the GLM: 95% range |
| `check.fits.glm.companies` | 33,977 | Only fleet sizes that fit the trucks seen at inspections, the GLM: companies on the list |
| `check.fits.glm.any` | 34.9% | Only fleet sizes that fit the trucks seen at inspections, the GLM: companies on the list with a later crash |
| `check.fits.glm.none_round` | 65% | Only fleet sizes that fit the trucks seen at inspections, the GLM: companies on the list with none, rounded |
| `check.fits.glm.rate` | 3.13 | Only fleet sizes that fit the trucks seen at inspections, the GLM: later crash records per 100 trucks on the list |
| `check.fits.glm.lead` | 14.2 | Only fleet sizes that fit the trucks seen at inspections, the GLM: lead over the government's score, in points |
| `check.fits.glm.lead_range` | 12.4 to 15.6 | Only fleet sizes that fit the trucks seen at inspections, the GLM: 95% range of the lead |
| `check.fits.trees.share` | 55.3% | Only fleet sizes that fit the trucks seen at inspections, boosted trees: share of later crashes |
| `check.fits.trees.round` | 55% | Only fleet sizes that fit the trucks seen at inspections, boosted trees: the same, rounded |
| `check.fits.trees.range` | 52.7 to 57.0% | Only fleet sizes that fit the trucks seen at inspections, boosted trees: 95% range |
| `check.fits.trees.companies` | 33,964 | Only fleet sizes that fit the trucks seen at inspections, boosted trees: companies on the list |
| `check.fits.trees.any` | 36.0% | Only fleet sizes that fit the trucks seen at inspections, boosted trees: companies on the list with a later crash |
| `check.fits.trees.none_round` | 64% | Only fleet sizes that fit the trucks seen at inspections, boosted trees: companies on the list with none, rounded |
| `check.fits.trees.rate` | 3.22 | Only fleet sizes that fit the trucks seen at inspections, boosted trees: later crash records per 100 trucks on the list |
| `check.fits.trees.lead` | 15.7 | Only fleet sizes that fit the trucks seen at inspections, boosted trees: lead over the government's score, in points |
| `check.fits.trees.lead_range` | 14.0 to 16.9 | Only fleet sizes that fit the trucks seen at inspections, boosted trees: 95% range of the lead |
| `check.corrected.companies` | 266,348 | Fleet sizes corrected from the trucks seen: companies |
| `check.corrected.trucks` | 4,719,961 | Fleet sizes corrected from the trucks seen: trucks |
| `check.corrected.crashes` | 78,724 | Fleet sizes corrected from the trucks seen: later crash records |
| `check.corrected.chance` | 29.5% | Fleet sizes corrected from the trucks seen: share a random list with the same trucks would have |
| `check.corrected.chance_round` | 29% | Fleet sizes corrected from the trucks seen: the same, rounded |
| `check.corrected.picked_part` | 32% | Fleet sizes corrected from the trucks seen: part of all trucks or miles on each list |
| `check.corrected.current.share` | 40.4% | Fleet sizes corrected from the trucks seen, the government's score: share of later crashes |
| `check.corrected.current.round` | 40% | Fleet sizes corrected from the trucks seen, the government's score: the same, rounded |
| `check.corrected.current.range` | 38.4 to 42.3% | Fleet sizes corrected from the trucks seen, the government's score: 95% range |
| `check.corrected.current.companies` | 42,522 | Fleet sizes corrected from the trucks seen, the government's score: companies on the list |
| `check.corrected.current.any` | 26.2% | Fleet sizes corrected from the trucks seen, the government's score: companies on the list with a later crash |
| `check.corrected.current.none_round` | 74% | Fleet sizes corrected from the trucks seen, the government's score: companies on the list with none, rounded |
| `check.corrected.current.rate` | 2.28 | Fleet sizes corrected from the trucks seen, the government's score: later crash records per 100 trucks on the list |
| `check.corrected.approved.share` | 41.2% | Fleet sizes corrected from the trucks seen, the approved version: share of later crashes |
| `check.corrected.approved.round` | 41% | Fleet sizes corrected from the trucks seen, the approved version: the same, rounded |
| `check.corrected.approved.range` | 39.1 to 43.2% | Fleet sizes corrected from the trucks seen, the approved version: 95% range |
| `check.corrected.approved.companies` | 42,567 | Fleet sizes corrected from the trucks seen, the approved version: companies on the list |
| `check.corrected.approved.any` | 26.1% | Fleet sizes corrected from the trucks seen, the approved version: companies on the list with a later crash |
| `check.corrected.approved.none_round` | 74% | Fleet sizes corrected from the trucks seen, the approved version: companies on the list with none, rounded |
| `check.corrected.approved.rate` | 2.33 | Fleet sizes corrected from the trucks seen, the approved version: later crash records per 100 trucks on the list |
| `check.corrected.approved.lead` | 0.8 | Fleet sizes corrected from the trucks seen, the approved version: lead over the government's score, in points |
| `check.corrected.approved.lead_range` | -0.4 to 2.2 | Fleet sizes corrected from the trucks seen, the approved version: 95% range of the lead |
| `check.corrected.simple.share` | 52.8% | Fleet sizes corrected from the trucks seen, the simple rule: share of later crashes |
| `check.corrected.simple.round` | 53% | Fleet sizes corrected from the trucks seen, the simple rule: the same, rounded |
| `check.corrected.simple.range` | 50.6 to 54.3% | Fleet sizes corrected from the trucks seen, the simple rule: 95% range |
| `check.corrected.simple.companies` | 42,473 | Fleet sizes corrected from the trucks seen, the simple rule: companies on the list |
| `check.corrected.simple.any` | 29.8% | Fleet sizes corrected from the trucks seen, the simple rule: companies on the list with a later crash |
| `check.corrected.simple.none_round` | 70% | Fleet sizes corrected from the trucks seen, the simple rule: companies on the list with none, rounded |
| `check.corrected.simple.rate` | 2.98 | Fleet sizes corrected from the trucks seen, the simple rule: later crash records per 100 trucks on the list |
| `check.corrected.simple.lead` | 12.4 | Fleet sizes corrected from the trucks seen, the simple rule: lead over the government's score, in points |
| `check.corrected.simple.lead_range` | 10.8 to 13.6 | Fleet sizes corrected from the trucks seen, the simple rule: 95% range of the lead |
| `check.corrected.glm.share` | 55.0% | Fleet sizes corrected from the trucks seen, the GLM: share of later crashes |
| `check.corrected.glm.round` | 55% | Fleet sizes corrected from the trucks seen, the GLM: the same, rounded |
| `check.corrected.glm.range` | 52.6 to 56.4% | Fleet sizes corrected from the trucks seen, the GLM: 95% range |
| `check.corrected.glm.companies` | 42,715 | Fleet sizes corrected from the trucks seen, the GLM: companies on the list |
| `check.corrected.glm.any` | 31.9% | Fleet sizes corrected from the trucks seen, the GLM: companies on the list with a later crash |
| `check.corrected.glm.none_round` | 68% | Fleet sizes corrected from the trucks seen, the GLM: companies on the list with none, rounded |
| `check.corrected.glm.rate` | 3.10 | Fleet sizes corrected from the trucks seen, the GLM: later crash records per 100 trucks on the list |
| `check.corrected.glm.lead` | 14.6 | Fleet sizes corrected from the trucks seen, the GLM: lead over the government's score, in points |
| `check.corrected.glm.lead_range` | 12.8 to 15.6 | Fleet sizes corrected from the trucks seen, the GLM: 95% range of the lead |
| `check.corrected.trees.share` | 56.4% | Fleet sizes corrected from the trucks seen, boosted trees: share of later crashes |
| `check.corrected.trees.round` | 56% | Fleet sizes corrected from the trucks seen, boosted trees: the same, rounded |
| `check.corrected.trees.range` | 54.2 to 57.9% | Fleet sizes corrected from the trucks seen, boosted trees: 95% range |
| `check.corrected.trees.companies` | 42,709 | Fleet sizes corrected from the trucks seen, boosted trees: companies on the list |
| `check.corrected.trees.any` | 32.8% | Fleet sizes corrected from the trucks seen, boosted trees: companies on the list with a later crash |
| `check.corrected.trees.none_round` | 67% | Fleet sizes corrected from the trucks seen, boosted trees: companies on the list with none, rounded |
| `check.corrected.trees.rate` | 3.18 | Fleet sizes corrected from the trucks seen, boosted trees: later crash records per 100 trucks on the list |
| `check.corrected.trees.lead` | 16.0 | Fleet sizes corrected from the trucks seen, boosted trees: lead over the government's score, in points |
| `check.corrected.trees.lead_range` | 14.5 to 17.2 | Fleet sizes corrected from the trucks seen, boosted trees: 95% range of the lead |
| `check.filed_and_fits.companies` | 111,744 | Filed before the date, and fits the trucks seen: companies |
| `check.filed_and_fits.trucks` | 1,328,683 | Filed before the date, and fits the trucks seen: trucks |
| `check.filed_and_fits.crashes` | 22,628 | Filed before the date, and fits the trucks seen: later crash records |
| `check.filed_and_fits.chance` | 26.0% | Filed before the date, and fits the trucks seen: share a random list with the same trucks would have |
| `check.filed_and_fits.chance_round` | 26% | Filed before the date, and fits the trucks seen: the same, rounded |
| `check.filed_and_fits.picked_part` | 28% | Filed before the date, and fits the trucks seen: part of all trucks or miles on each list |
| `check.filed_and_fits.current.share` | 36.8% | Filed before the date, and fits the trucks seen, the government's score: share of later crashes |
| `check.filed_and_fits.current.round` | 37% | Filed before the date, and fits the trucks seen, the government's score: the same, rounded |
| `check.filed_and_fits.current.range` | 32.8 to 41.1% | Filed before the date, and fits the trucks seen, the government's score: 95% range |
| `check.filed_and_fits.current.companies` | 14,822 | Filed before the date, and fits the trucks seen, the government's score: companies on the list |
| `check.filed_and_fits.current.any` | 21.7% | Filed before the date, and fits the trucks seen, the government's score: companies on the list with a later crash |
| `check.filed_and_fits.current.none_round` | 78% | Filed before the date, and fits the trucks seen, the government's score: companies on the list with none, rounded |
| `check.filed_and_fits.current.rate` | 2.22 | Filed before the date, and fits the trucks seen, the government's score: later crash records per 100 trucks on the list |
| `check.filed_and_fits.approved.share` | 36.6% | Filed before the date, and fits the trucks seen, the approved version: share of later crashes |
| `check.filed_and_fits.approved.round` | 37% | Filed before the date, and fits the trucks seen, the approved version: the same, rounded |
| `check.filed_and_fits.approved.range` | 32.8 to 40.9% | Filed before the date, and fits the trucks seen, the approved version: 95% range |
| `check.filed_and_fits.approved.companies` | 14,839 | Filed before the date, and fits the trucks seen, the approved version: companies on the list |
| `check.filed_and_fits.approved.any` | 21.7% | Filed before the date, and fits the trucks seen, the approved version: companies on the list with a later crash |
| `check.filed_and_fits.approved.none_round` | 78% | Filed before the date, and fits the trucks seen, the approved version: companies on the list with none, rounded |
| `check.filed_and_fits.approved.rate` | 2.21 | Filed before the date, and fits the trucks seen, the approved version: later crash records per 100 trucks on the list |
| `check.filed_and_fits.approved.lead` | -0.2 | Filed before the date, and fits the trucks seen, the approved version: lead over the government's score, in points |
| `check.filed_and_fits.approved.lead_range` | -1.2 to 0.6 | Filed before the date, and fits the trucks seen, the approved version: 95% range of the lead |
| `check.filed_and_fits.simple.share` | 46.8% | Filed before the date, and fits the trucks seen, the simple rule: share of later crashes |
| `check.filed_and_fits.simple.round` | 47% | Filed before the date, and fits the trucks seen, the simple rule: the same, rounded |
| `check.filed_and_fits.simple.range` | 42.8 to 50.6% | Filed before the date, and fits the trucks seen, the simple rule: 95% range |
| `check.filed_and_fits.simple.companies` | 14,840 | Filed before the date, and fits the trucks seen, the simple rule: companies on the list |
| `check.filed_and_fits.simple.any` | 25.6% | Filed before the date, and fits the trucks seen, the simple rule: companies on the list with a later crash |
| `check.filed_and_fits.simple.none_round` | 74% | Filed before the date, and fits the trucks seen, the simple rule: companies on the list with none, rounded |
| `check.filed_and_fits.simple.rate` | 2.83 | Filed before the date, and fits the trucks seen, the simple rule: later crash records per 100 trucks on the list |
| `check.filed_and_fits.simple.lead` | 10.1 | Filed before the date, and fits the trucks seen, the simple rule: lead over the government's score, in points |
| `check.filed_and_fits.simple.lead_range` | 8.3 to 11.4 | Filed before the date, and fits the trucks seen, the simple rule: 95% range of the lead |
| `check.filed_and_fits.glm.share` | 47.8% | Filed before the date, and fits the trucks seen, the GLM: share of later crashes |
| `check.filed_and_fits.glm.round` | 48% | Filed before the date, and fits the trucks seen, the GLM: the same, rounded |
| `check.filed_and_fits.glm.range` | 43.9 to 51.7% | Filed before the date, and fits the trucks seen, the GLM: 95% range |
| `check.filed_and_fits.glm.companies` | 14,936 | Filed before the date, and fits the trucks seen, the GLM: companies on the list |
| `check.filed_and_fits.glm.any` | 27.3% | Filed before the date, and fits the trucks seen, the GLM: companies on the list with a later crash |
| `check.filed_and_fits.glm.none_round` | 73% | Filed before the date, and fits the trucks seen, the GLM: companies on the list with none, rounded |
| `check.filed_and_fits.glm.rate` | 2.89 | Filed before the date, and fits the trucks seen, the GLM: later crash records per 100 trucks on the list |
| `check.filed_and_fits.glm.lead` | 11.1 | Filed before the date, and fits the trucks seen, the GLM: lead over the government's score, in points |
| `check.filed_and_fits.glm.lead_range` | 9.2 to 12.7 | Filed before the date, and fits the trucks seen, the GLM: 95% range of the lead |
| `check.filed_and_fits.trees.share` | 49.4% | Filed before the date, and fits the trucks seen, boosted trees: share of later crashes |
| `check.filed_and_fits.trees.round` | 49% | Filed before the date, and fits the trucks seen, boosted trees: the same, rounded |
| `check.filed_and_fits.trees.range` | 45.1 to 53.0% | Filed before the date, and fits the trucks seen, boosted trees: 95% range |
| `check.filed_and_fits.trees.companies` | 14,917 | Filed before the date, and fits the trucks seen, boosted trees: companies on the list |
| `check.filed_and_fits.trees.any` | 28.1% | Filed before the date, and fits the trucks seen, boosted trees: companies on the list with a later crash |
| `check.filed_and_fits.trees.none_round` | 72% | Filed before the date, and fits the trucks seen, boosted trees: companies on the list with none, rounded |
| `check.filed_and_fits.trees.rate` | 2.99 | Filed before the date, and fits the trucks seen, boosted trees: later crash records per 100 trucks on the list |
| `check.filed_and_fits.trees.lead` | 12.6 | Filed before the date, and fits the trucks seen, boosted trees: lead over the government's score, in points |
| `check.filed_and_fits.trees.lead_range` | 10.7 to 14.0 | Filed before the date, and fits the trucks seen, boosted trees: 95% range of the lead |
| `check.put_back.companies` | 268,950 | Closed and missing companies put back: companies |
| `check.put_back.trucks` | 4,851,240 | Closed and missing companies put back: trucks |
| `check.put_back.crashes` | 80,904 | Closed and missing companies put back: later crash records |
| `check.put_back.chance` | 27.2% | Closed and missing companies put back: share a random list with the same trucks would have |
| `check.put_back.chance_round` | 27% | Closed and missing companies put back: the same, rounded |
| `check.put_back.picked_part` | 30% | Closed and missing companies put back: part of all trucks or miles on each list |
| `check.put_back.current.share` | 40.6% | Closed and missing companies put back, the government's score: share of later crashes |
| `check.put_back.current.round` | 41% | Closed and missing companies put back, the government's score: the same, rounded |
| `check.put_back.current.range` | 38.7 to 42.6% | Closed and missing companies put back, the government's score: 95% range |
| `check.put_back.current.companies` | 42,989 | Closed and missing companies put back, the government's score: companies on the list |
| `check.put_back.current.any` | 26.4% | Closed and missing companies put back, the government's score: companies on the list with a later crash |
| `check.put_back.current.none_round` | 74% | Closed and missing companies put back, the government's score: companies on the list with none, rounded |
| `check.put_back.current.rate` | 2.27 | Closed and missing companies put back, the government's score: later crash records per 100 trucks on the list |
| `check.put_back.approved.share` | 41.3% | Closed and missing companies put back, the approved version: share of later crashes |
| `check.put_back.approved.round` | 41% | Closed and missing companies put back, the approved version: the same, rounded |
| `check.put_back.approved.range` | 38.3 to 43.3% | Closed and missing companies put back, the approved version: 95% range |
| `check.put_back.approved.companies` | 43,021 | Closed and missing companies put back, the approved version: companies on the list |
| `check.put_back.approved.any` | 26.3% | Closed and missing companies put back, the approved version: companies on the list with a later crash |
| `check.put_back.approved.none_round` | 74% | Closed and missing companies put back, the approved version: companies on the list with none, rounded |
| `check.put_back.approved.rate` | 2.31 | Closed and missing companies put back, the approved version: later crash records per 100 trucks on the list |
| `check.put_back.approved.lead` | 0.7 | Closed and missing companies put back, the approved version: lead over the government's score, in points |
| `check.put_back.approved.lead_range` | -1.5 to 2.0 | Closed and missing companies put back, the approved version: 95% range of the lead |
| `check.put_back.simple.share` | 52.9% | Closed and missing companies put back, the simple rule: share of later crashes |
| `check.put_back.simple.round` | 53% | Closed and missing companies put back, the simple rule: the same, rounded |
| `check.put_back.simple.range` | 50.8 to 54.4% | Closed and missing companies put back, the simple rule: 95% range |
| `check.put_back.simple.companies` | 43,049 | Closed and missing companies put back, the simple rule: companies on the list |
| `check.put_back.simple.any` | 29.1% | Closed and missing companies put back, the simple rule: companies on the list with a later crash |
| `check.put_back.simple.none_round` | 71% | Closed and missing companies put back, the simple rule: companies on the list with none, rounded |
| `check.put_back.simple.rate` | 2.95 | Closed and missing companies put back, the simple rule: later crash records per 100 trucks on the list |
| `check.put_back.simple.lead` | 12.2 | Closed and missing companies put back, the simple rule: lead over the government's score, in points |
| `check.put_back.simple.lead_range` | 10.5 to 13.6 | Closed and missing companies put back, the simple rule: 95% range of the lead |
| `check.put_back.glm.share` | 55.2% | Closed and missing companies put back, the GLM: share of later crashes |
| `check.put_back.glm.round` | 55% | Closed and missing companies put back, the GLM: the same, rounded |
| `check.put_back.glm.range` | 53.1 to 56.6% | Closed and missing companies put back, the GLM: 95% range |
| `check.put_back.glm.companies` | 43,202 | Closed and missing companies put back, the GLM: companies on the list |
| `check.put_back.glm.any` | 31.5% | Closed and missing companies put back, the GLM: companies on the list with a later crash |
| `check.put_back.glm.none_round` | 69% | Closed and missing companies put back, the GLM: companies on the list with none, rounded |
| `check.put_back.glm.rate` | 3.08 | Closed and missing companies put back, the GLM: later crash records per 100 trucks on the list |
| `check.put_back.glm.lead` | 14.6 | Closed and missing companies put back, the GLM: lead over the government's score, in points |
| `check.put_back.glm.lead_range` | 12.8 to 15.9 | Closed and missing companies put back, the GLM: 95% range of the lead |
| `check.put_back.trees.share` | 56.8% | Closed and missing companies put back, boosted trees: share of later crashes |
| `check.put_back.trees.round` | 57% | Closed and missing companies put back, boosted trees: the same, rounded |
| `check.put_back.trees.range` | 54.7 to 58.2% | Closed and missing companies put back, boosted trees: 95% range |
| `check.put_back.trees.companies` | 43,194 | Closed and missing companies put back, boosted trees: companies on the list |
| `check.put_back.trees.any` | 32.8% | Closed and missing companies put back, boosted trees: companies on the list with a later crash |
| `check.put_back.trees.none_round` | 67% | Closed and missing companies put back, boosted trees: companies on the list with none, rounded |
| `check.put_back.trees.rate` | 3.17 | Closed and missing companies put back, boosted trees: later crash records per 100 trucks on the list |
| `check.put_back.trees.lead` | 16.1 | Closed and missing companies put back, boosted trees: lead over the government's score, in points |
| `check.put_back.trees.lead_range` | 14.5 to 17.4 | Closed and missing companies put back, boosted trees: 95% range of the lead |
| `check.big_entries.current.share` | 41.0% | The three entries over 60,000 trucks put back, the government's score: share of later crashes |
| `check.big_entries.approved.share` | 41.5% | The three entries over 60,000 trucks put back, the approved version: share of later crashes |
| `check.big_entries.approved.lead` | 0.5 | The three entries over 60,000 trucks put back, the approved version: lead over the government's score, in points |
| `check.big_entries.approved.lead_range` | -1.2 to 2.0 | 95% range of the lead |
| `check.big_entries.simple.share` | 52.4% | The three entries over 60,000 trucks put back, the simple rule: share of later crashes |
| `check.big_entries.simple.lead` | 11.4 | The three entries over 60,000 trucks put back, the simple rule: lead over the government's score, in points |
| `check.big_entries.simple.lead_range` | 9.7 to 13.4 | 95% range of the lead |
| `check.big_entries.glm.share` | 54.9% | The three entries over 60,000 trucks put back, the GLM: share of later crashes |
| `check.big_entries.glm.lead` | 13.9 | The three entries over 60,000 trucks put back, the GLM: lead over the government's score, in points |
| `check.big_entries.glm.lead_range` | 12.2 to 15.7 | 95% range of the lead |
| `check.big_entries.trees.share` | 56.4% | The three entries over 60,000 trucks put back, boosted trees: share of later crashes |
| `check.big_entries.trees.lead` | 15.4 | The three entries over 60,000 trucks put back, boosted trees: lead over the government's score, in points |
| `check.big_entries.trees.lead_range` | 13.8 to 17.3 | 95% range of the lead |
| `check.preventable.companies` | 266,348 | Crashes ruled not preventable taken out: companies |
| `check.preventable.trucks` | 4,719,961 | Crashes ruled not preventable taken out: trucks |
| `check.preventable.crashes` | 72,260 | Crashes ruled not preventable taken out: later crash records |
| `check.preventable.chance` | 26.5% | Crashes ruled not preventable taken out: share a random list with the same trucks would have |
| `check.preventable.chance_round` | 27% | Crashes ruled not preventable taken out: the same, rounded |
| `check.preventable.picked_part` | 30% | Crashes ruled not preventable taken out: part of all trucks or miles on each list |
| `check.preventable.current.share` | 40.0% | Crashes ruled not preventable taken out, the government's score: share of later crashes |
| `check.preventable.current.round` | 40% | Crashes ruled not preventable taken out, the government's score: the same, rounded |
| `check.preventable.current.range` | 38.3 to 41.8% | Crashes ruled not preventable taken out, the government's score: 95% range |
| `check.preventable.current.companies` | 42,522 | Crashes ruled not preventable taken out, the government's score: companies on the list |
| `check.preventable.current.any` | 25.8% | Crashes ruled not preventable taken out, the government's score: companies on the list with a later crash |
| `check.preventable.current.none_round` | 74% | Crashes ruled not preventable taken out, the government's score: companies on the list with none, rounded |
| `check.preventable.current.rate` | 2.07 | Crashes ruled not preventable taken out, the government's score: later crash records per 100 trucks on the list |
| `check.preventable.approved.share` | 40.4% | Crashes ruled not preventable taken out, the approved version: share of later crashes |
| `check.preventable.approved.round` | 40% | Crashes ruled not preventable taken out, the approved version: the same, rounded |
| `check.preventable.approved.range` | 38.1 to 42.2% | Crashes ruled not preventable taken out, the approved version: 95% range |
| `check.preventable.approved.companies` | 42,559 | Crashes ruled not preventable taken out, the approved version: companies on the list |
| `check.preventable.approved.any` | 25.7% | Crashes ruled not preventable taken out, the approved version: companies on the list with a later crash |
| `check.preventable.approved.none_round` | 74% | Crashes ruled not preventable taken out, the approved version: companies on the list with none, rounded |
| `check.preventable.approved.rate` | 2.08 | Crashes ruled not preventable taken out, the approved version: later crash records per 100 trucks on the list |
| `check.preventable.approved.lead` | 0.3 | Crashes ruled not preventable taken out, the approved version: lead over the government's score, in points |
| `check.preventable.approved.lead_range` | -1.3 to 1.5 | Crashes ruled not preventable taken out, the approved version: 95% range of the lead |
| `check.preventable.simple.share` | 50.0% | Crashes ruled not preventable taken out, the simple rule: share of later crashes |
| `check.preventable.simple.round` | 50% | Crashes ruled not preventable taken out, the simple rule: the same, rounded |
| `check.preventable.simple.range` | 47.9 to 51.5% | Crashes ruled not preventable taken out, the simple rule: 95% range |
| `check.preventable.simple.companies` | 42,584 | Crashes ruled not preventable taken out, the simple rule: companies on the list |
| `check.preventable.simple.any` | 28.4% | Crashes ruled not preventable taken out, the simple rule: companies on the list with a later crash |
| `check.preventable.simple.none_round` | 72% | Crashes ruled not preventable taken out, the simple rule: companies on the list with none, rounded |
| `check.preventable.simple.rate` | 2.58 | Crashes ruled not preventable taken out, the simple rule: later crash records per 100 trucks on the list |
| `check.preventable.simple.lead` | 10.0 | Crashes ruled not preventable taken out, the simple rule: lead over the government's score, in points |
| `check.preventable.simple.lead_range` | 8.4 to 11.1 | Crashes ruled not preventable taken out, the simple rule: 95% range of the lead |
| `check.preventable.glm.share` | 52.5% | Crashes ruled not preventable taken out, the GLM: share of later crashes |
| `check.preventable.glm.round` | 52% | Crashes ruled not preventable taken out, the GLM: the same, rounded |
| `check.preventable.glm.range` | 50.4 to 53.8% | Crashes ruled not preventable taken out, the GLM: 95% range |
| `check.preventable.glm.companies` | 42,734 | Crashes ruled not preventable taken out, the GLM: companies on the list |
| `check.preventable.glm.any` | 30.6% | Crashes ruled not preventable taken out, the GLM: companies on the list with a later crash |
| `check.preventable.glm.none_round` | 69% | Crashes ruled not preventable taken out, the GLM: companies on the list with none, rounded |
| `check.preventable.glm.rate` | 2.71 | Crashes ruled not preventable taken out, the GLM: later crash records per 100 trucks on the list |
| `check.preventable.glm.lead` | 12.4 | Crashes ruled not preventable taken out, the GLM: lead over the government's score, in points |
| `check.preventable.glm.lead_range` | 10.9 to 13.5 | Crashes ruled not preventable taken out, the GLM: 95% range of the lead |
| `check.preventable.trees.share` | 54.0% | Crashes ruled not preventable taken out, boosted trees: share of later crashes |
| `check.preventable.trees.round` | 54% | Crashes ruled not preventable taken out, boosted trees: the same, rounded |
| `check.preventable.trees.range` | 52.0 to 55.5% | Crashes ruled not preventable taken out, boosted trees: 95% range |
| `check.preventable.trees.companies` | 42,725 | Crashes ruled not preventable taken out, boosted trees: companies on the list |
| `check.preventable.trees.any` | 31.9% | Crashes ruled not preventable taken out, boosted trees: companies on the list with a later crash |
| `check.preventable.trees.none_round` | 68% | Crashes ruled not preventable taken out, boosted trees: companies on the list with none, rounded |
| `check.preventable.trees.rate` | 2.79 | Crashes ruled not preventable taken out, boosted trees: later crash records per 100 trucks on the list |
| `check.preventable.trees.lead` | 13.9 | Crashes ruled not preventable taken out, boosted trees: lead over the government's score, in points |
| `check.preventable.trees.lead_range` | 12.5 to 15.1 | Crashes ruled not preventable taken out, boosted trees: 95% range of the lead |
| `check.hurt.companies` | 266,348 | Only crashes with an injury or a death: companies |
| `check.hurt.trucks` | 4,719,961 | Only crashes with an injury or a death: trucks |
| `check.hurt.crashes` | 29,201 | Only crashes with an injury or a death: later crash records |
| `check.hurt.chance` | 27.0% | Only crashes with an injury or a death: share a random list with the same trucks would have |
| `check.hurt.chance_round` | 27% | Only crashes with an injury or a death: the same, rounded |
| `check.hurt.picked_part` | 30% | Only crashes with an injury or a death: part of all trucks or miles on each list |
| `check.hurt.current.share` | 40.4% | Only crashes with an injury or a death, the government's score: share of later crashes |
| `check.hurt.current.round` | 40% | Only crashes with an injury or a death, the government's score: the same, rounded |
| `check.hurt.current.range` | 38.2 to 42.5% | Only crashes with an injury or a death, the government's score: 95% range |
| `check.hurt.current.companies` | 42,522 | Only crashes with an injury or a death, the government's score: companies on the list |
| `check.hurt.current.any` | 13.8% | Only crashes with an injury or a death, the government's score: companies on the list with a later crash |
| `check.hurt.current.none_round` | 86% | Only crashes with an injury or a death, the government's score: companies on the list with none, rounded |
| `check.hurt.current.rate` | 0.84 | Only crashes with an injury or a death, the government's score: later crash records per 100 trucks on the list |
| `check.hurt.approved.share` | 41.1% | Only crashes with an injury or a death, the approved version: share of later crashes |
| `check.hurt.approved.round` | 41% | Only crashes with an injury or a death, the approved version: the same, rounded |
| `check.hurt.approved.range` | 38.5 to 43.3% | Only crashes with an injury or a death, the approved version: 95% range |
| `check.hurt.approved.companies` | 42,559 | Only crashes with an injury or a death, the approved version: companies on the list |
| `check.hurt.approved.any` | 13.8% | Only crashes with an injury or a death, the approved version: companies on the list with a later crash |
| `check.hurt.approved.none_round` | 86% | Only crashes with an injury or a death, the approved version: companies on the list with none, rounded |
| `check.hurt.approved.rate` | 0.86 | Only crashes with an injury or a death, the approved version: later crash records per 100 trucks on the list |
| `check.hurt.approved.lead` | 0.7 | Only crashes with an injury or a death, the approved version: lead over the government's score, in points |
| `check.hurt.approved.lead_range` | -1.1 to 2.4 | Only crashes with an injury or a death, the approved version: 95% range of the lead |
| `check.hurt.simple.share` | 52.0% | Only crashes with an injury or a death, the simple rule: share of later crashes |
| `check.hurt.simple.round` | 52% | Only crashes with an injury or a death, the simple rule: the same, rounded |
| `check.hurt.simple.range` | 49.9 to 53.7% | Only crashes with an injury or a death, the simple rule: 95% range |
| `check.hurt.simple.companies` | 42,584 | Only crashes with an injury or a death, the simple rule: companies on the list |
| `check.hurt.simple.any` | 15.6% | Only crashes with an injury or a death, the simple rule: companies on the list with a later crash |
| `check.hurt.simple.none_round` | 84% | Only crashes with an injury or a death, the simple rule: companies on the list with none, rounded |
| `check.hurt.simple.rate` | 1.09 | Only crashes with an injury or a death, the simple rule: later crash records per 100 trucks on the list |
| `check.hurt.simple.lead` | 11.7 | Only crashes with an injury or a death, the simple rule: lead over the government's score, in points |
| `check.hurt.simple.lead_range` | 9.9 to 13.3 | Only crashes with an injury or a death, the simple rule: 95% range of the lead |
| `check.hurt.glm.share` | 53.8% | Only crashes with an injury or a death, the GLM: share of later crashes |
| `check.hurt.glm.round` | 54% | Only crashes with an injury or a death, the GLM: the same, rounded |
| `check.hurt.glm.range` | 51.6 to 55.5% | Only crashes with an injury or a death, the GLM: 95% range |
| `check.hurt.glm.companies` | 42,734 | Only crashes with an injury or a death, the GLM: companies on the list |
| `check.hurt.glm.any` | 16.6% | Only crashes with an injury or a death, the GLM: companies on the list with a later crash |
| `check.hurt.glm.none_round` | 83% | Only crashes with an injury or a death, the GLM: companies on the list with none, rounded |
| `check.hurt.glm.rate` | 1.12 | Only crashes with an injury or a death, the GLM: later crash records per 100 trucks on the list |
| `check.hurt.glm.lead` | 13.5 | Only crashes with an injury or a death, the GLM: lead over the government's score, in points |
| `check.hurt.glm.lead_range` | 11.6 to 15.0 | Only crashes with an injury or a death, the GLM: 95% range of the lead |
| `check.hurt.trees.share` | 55.5% | Only crashes with an injury or a death, boosted trees: share of later crashes |
| `check.hurt.trees.round` | 55% | Only crashes with an injury or a death, boosted trees: the same, rounded |
| `check.hurt.trees.range` | 53.3 to 57.1% | Only crashes with an injury or a death, boosted trees: 95% range |
| `check.hurt.trees.companies` | 42,725 | Only crashes with an injury or a death, boosted trees: companies on the list |
| `check.hurt.trees.any` | 17.2% | Only crashes with an injury or a death, boosted trees: companies on the list with a later crash |
| `check.hurt.trees.none_round` | 83% | Only crashes with an injury or a death, boosted trees: companies on the list with none, rounded |
| `check.hurt.trees.rate` | 1.16 | Only crashes with an injury or a death, boosted trees: later crash records per 100 trucks on the list |
| `check.hurt.trees.lead` | 15.1 | Only crashes with an injury or a death, boosted trees: lead over the government's score, in points |
| `check.hurt.trees.lead_range` | 13.4 to 16.7 | Only crashes with an injury or a death, boosted trees: 95% range of the lead |
| `check.same_state.companies` | 266,348 | The same trucks in each state too: companies |
| `check.same_state.trucks` | 4,719,961 | The same trucks in each state too: trucks |
| `check.same_state.crashes` | 78,724 | The same trucks in each state too: later crash records |
| `check.same_state.chance` | 28.3% | The same trucks in each state too: share a random list with the same trucks would have |
| `check.same_state.chance_round` | 28% | The same trucks in each state too: the same, rounded |
| `check.same_state.picked_part` | 30% | The same trucks in each state too: part of all trucks or miles on each list |
| `check.same_state.current.share` | 40.4% | The same trucks in each state too, the government's score: share of later crashes |
| `check.same_state.current.round` | 40% | The same trucks in each state too, the government's score: the same, rounded |
| `check.same_state.current.range` | 38.4 to 42.3% | The same trucks in each state too, the government's score: 95% range |
| `check.same_state.current.companies` | 42,522 | The same trucks in each state too, the government's score: companies on the list |
| `check.same_state.current.any` | 26.2% | The same trucks in each state too, the government's score: companies on the list with a later crash |
| `check.same_state.current.none_round` | 74% | The same trucks in each state too, the government's score: companies on the list with none, rounded |
| `check.same_state.current.rate` | 2.27 | The same trucks in each state too, the government's score: later crash records per 100 trucks on the list |
| `check.same_state.approved.share` | 40.2% | The same trucks in each state too, the approved version: share of later crashes |
| `check.same_state.approved.round` | 40% | The same trucks in each state too, the approved version: the same, rounded |
| `check.same_state.approved.range` | 38.3 to 42.2% | The same trucks in each state too, the approved version: 95% range |
| `check.same_state.approved.companies` | 42,546 | The same trucks in each state too, the approved version: companies on the list |
| `check.same_state.approved.any` | 26.2% | The same trucks in each state too, the approved version: companies on the list with a later crash |
| `check.same_state.approved.none_round` | 74% | The same trucks in each state too, the approved version: companies on the list with none, rounded |
| `check.same_state.approved.rate` | 2.26 | The same trucks in each state too, the approved version: later crash records per 100 trucks on the list |
| `check.same_state.approved.lead` | -0.2 | The same trucks in each state too, the approved version: lead over the government's score, in points |
| `check.same_state.approved.lead_range` | -1.0 to 0.6 | The same trucks in each state too, the approved version: 95% range of the lead |
| `check.same_state.simple.share` | 47.8% | The same trucks in each state too, the simple rule: share of later crashes |
| `check.same_state.simple.round` | 48% | The same trucks in each state too, the simple rule: the same, rounded |
| `check.same_state.simple.range` | 46.1 to 49.4% | The same trucks in each state too, the simple rule: 95% range |
| `check.same_state.simple.companies` | 42,591 | The same trucks in each state too, the simple rule: companies on the list |
| `check.same_state.simple.any` | 27.6% | The same trucks in each state too, the simple rule: companies on the list with a later crash |
| `check.same_state.simple.none_round` | 72% | The same trucks in each state too, the simple rule: companies on the list with none, rounded |
| `check.same_state.simple.rate` | 2.69 | The same trucks in each state too, the simple rule: later crash records per 100 trucks on the list |
| `check.same_state.simple.lead` | 7.4 | The same trucks in each state too, the simple rule: lead over the government's score, in points |
| `check.same_state.simple.lead_range` | 5.9 to 9.0 | The same trucks in each state too, the simple rule: 95% range of the lead |
| `check.same_state.glm.share` | 49.9% | The same trucks in each state too, the GLM: share of later crashes |
| `check.same_state.glm.round` | 50% | The same trucks in each state too, the GLM: the same, rounded |
| `check.same_state.glm.range` | 48.1 to 51.7% | The same trucks in each state too, the GLM: 95% range |
| `check.same_state.glm.companies` | 42,746 | The same trucks in each state too, the GLM: companies on the list |
| `check.same_state.glm.any` | 30.0% | The same trucks in each state too, the GLM: companies on the list with a later crash |
| `check.same_state.glm.none_round` | 70% | The same trucks in each state too, the GLM: companies on the list with none, rounded |
| `check.same_state.glm.rate` | 2.81 | The same trucks in each state too, the GLM: later crash records per 100 trucks on the list |
| `check.same_state.glm.lead` | 9.5 | The same trucks in each state too, the GLM: lead over the government's score, in points |
| `check.same_state.glm.lead_range` | 7.9 to 11.1 | The same trucks in each state too, the GLM: 95% range of the lead |
| `check.same_state.trees.share` | 51.4% | The same trucks in each state too, boosted trees: share of later crashes |
| `check.same_state.trees.round` | 51% | The same trucks in each state too, boosted trees: the same, rounded |
| `check.same_state.trees.range` | 49.7 to 52.9% | The same trucks in each state too, boosted trees: 95% range |
| `check.same_state.trees.companies` | 42,719 | The same trucks in each state too, boosted trees: companies on the list |
| `check.same_state.trees.any` | 31.0% | The same trucks in each state too, boosted trees: companies on the list with a later crash |
| `check.same_state.trees.none_round` | 69% | The same trucks in each state too, boosted trees: companies on the list with none, rounded |
| `check.same_state.trees.rate` | 2.89 | The same trucks in each state too, boosted trees: later crash records per 100 trucks on the list |
| `check.same_state.trees.lead` | 11.0 | The same trucks in each state too, boosted trees: lead over the government's score, in points |
| `check.same_state.trees.lead_range` | 9.4 to 12.5 | The same trucks in each state too, boosted trees: 95% range of the lead |
| `check.no_activity.companies` | 266,348 | Models that can't see how often a company is inspected: companies |
| `check.no_activity.trucks` | 4,719,961 | Models that can't see how often a company is inspected: trucks |
| `check.no_activity.crashes` | 78,724 | Models that can't see how often a company is inspected: later crash records |
| `check.no_activity.chance` | 27.0% | Models that can't see how often a company is inspected: share a random list with the same trucks would have |
| `check.no_activity.chance_round` | 27% | Models that can't see how often a company is inspected: the same, rounded |
| `check.no_activity.picked_part` | 30% | Models that can't see how often a company is inspected: part of all trucks or miles on each list |
| `check.no_activity.current.share` | 40.4% | Models that can't see how often a company is inspected, the government's score: share of later crashes |
| `check.no_activity.current.round` | 40% | Models that can't see how often a company is inspected, the government's score: the same, rounded |
| `check.no_activity.current.range` | 38.4 to 42.3% | Models that can't see how often a company is inspected, the government's score: 95% range |
| `check.no_activity.current.companies` | 42,522 | Models that can't see how often a company is inspected, the government's score: companies on the list |
| `check.no_activity.current.any` | 26.2% | Models that can't see how often a company is inspected, the government's score: companies on the list with a later crash |
| `check.no_activity.current.none_round` | 74% | Models that can't see how often a company is inspected, the government's score: companies on the list with none, rounded |
| `check.no_activity.current.rate` | 2.27 | Models that can't see how often a company is inspected, the government's score: later crash records per 100 trucks on the list |
| `check.no_activity.approved.share` | 40.9% | Models that can't see how often a company is inspected, the approved version: share of later crashes |
| `check.no_activity.approved.round` | 41% | Models that can't see how often a company is inspected, the approved version: the same, rounded |
| `check.no_activity.approved.range` | 38.3 to 42.9% | Models that can't see how often a company is inspected, the approved version: 95% range |
| `check.no_activity.approved.companies` | 42,559 | Models that can't see how often a company is inspected, the approved version: companies on the list |
| `check.no_activity.approved.any` | 26.1% | Models that can't see how often a company is inspected, the approved version: companies on the list with a later crash |
| `check.no_activity.approved.none_round` | 74% | Models that can't see how often a company is inspected, the approved version: companies on the list with none, rounded |
| `check.no_activity.approved.rate` | 2.30 | Models that can't see how often a company is inspected, the approved version: later crash records per 100 trucks on the list |
| `check.no_activity.approved.lead` | 0.5 | Models that can't see how often a company is inspected, the approved version: lead over the government's score, in points |
| `check.no_activity.approved.lead_range` | -1.5 to 1.9 | Models that can't see how often a company is inspected, the approved version: 95% range of the lead |
| `check.no_activity.simple.share` | 52.6% | Models that can't see how often a company is inspected, the simple rule: share of later crashes |
| `check.no_activity.simple.round` | 53% | Models that can't see how often a company is inspected, the simple rule: the same, rounded |
| `check.no_activity.simple.range` | 50.4 to 54.2% | Models that can't see how often a company is inspected, the simple rule: 95% range |
| `check.no_activity.simple.companies` | 42,584 | Models that can't see how often a company is inspected, the simple rule: companies on the list |
| `check.no_activity.simple.any` | 29.0% | Models that can't see how often a company is inspected, the simple rule: companies on the list with a later crash |
| `check.no_activity.simple.none_round` | 71% | Models that can't see how often a company is inspected, the simple rule: companies on the list with none, rounded |
| `check.no_activity.simple.rate` | 2.96 | Models that can't see how often a company is inspected, the simple rule: later crash records per 100 trucks on the list |
| `check.no_activity.simple.lead` | 12.2 | Models that can't see how often a company is inspected, the simple rule: lead over the government's score, in points |
| `check.no_activity.simple.lead_range` | 10.5 to 13.6 | Models that can't see how often a company is inspected, the simple rule: 95% range of the lead |
| `check.no_activity.glm.share` | 54.7% | Models that can't see how often a company is inspected, the GLM: share of later crashes |
| `check.no_activity.glm.round` | 55% | Models that can't see how often a company is inspected, the GLM: the same, rounded |
| `check.no_activity.glm.range` | 52.5 to 56.1% | Models that can't see how often a company is inspected, the GLM: 95% range |
| `check.no_activity.glm.companies` | 42,827 | Models that can't see how often a company is inspected, the GLM: companies on the list |
| `check.no_activity.glm.any` | 30.9% | Models that can't see how often a company is inspected, the GLM: companies on the list with a later crash |
| `check.no_activity.glm.none_round` | 69% | Models that can't see how often a company is inspected, the GLM: companies on the list with none, rounded |
| `check.no_activity.glm.rate` | 3.08 | Models that can't see how often a company is inspected, the GLM: later crash records per 100 trucks on the list |
| `check.no_activity.glm.lead` | 14.3 | Models that can't see how often a company is inspected, the GLM: lead over the government's score, in points |
| `check.no_activity.glm.lead_range` | 12.5 to 15.6 | Models that can't see how often a company is inspected, the GLM: 95% range of the lead |
| `check.no_activity.trees.share` | 56.1% | Models that can't see how often a company is inspected, boosted trees: share of later crashes |
| `check.no_activity.trees.round` | 56% | Models that can't see how often a company is inspected, boosted trees: the same, rounded |
| `check.no_activity.trees.range` | 54.0 to 57.5% | Models that can't see how often a company is inspected, boosted trees: 95% range |
| `check.no_activity.trees.companies` | 42,737 | Models that can't see how often a company is inspected, boosted trees: companies on the list |
| `check.no_activity.trees.any` | 32.1% | Models that can't see how often a company is inspected, boosted trees: companies on the list with a later crash |
| `check.no_activity.trees.none_round` | 68% | Models that can't see how often a company is inspected, boosted trees: companies on the list with none, rounded |
| `check.no_activity.trees.rate` | 3.16 | Models that can't see how often a company is inspected, boosted trees: later crash records per 100 trucks on the list |
| `check.no_activity.trees.lead` | 15.7 | Models that can't see how often a company is inspected, boosted trees: lead over the government's score, in points |
| `check.no_activity.trees.lead_range` | 14.1 to 17.0 | Models that can't see how often a company is inspected, boosted trees: 95% range of the lead |
| `check.no_rulings.companies` | 266,348 | Nobody knows which crashes were ruled not preventable: companies |
| `check.no_rulings.trucks` | 4,719,961 | Nobody knows which crashes were ruled not preventable: trucks |
| `check.no_rulings.crashes` | 78,724 | Nobody knows which crashes were ruled not preventable: later crash records |
| `check.no_rulings.chance` | 26.6% | Nobody knows which crashes were ruled not preventable: share a random list with the same trucks would have |
| `check.no_rulings.chance_round` | 27% | Nobody knows which crashes were ruled not preventable: the same, rounded |
| `check.no_rulings.picked_part` | 29% | Nobody knows which crashes were ruled not preventable: part of all trucks or miles on each list |
| `check.no_rulings.current.share` | 40.4% | Nobody knows which crashes were ruled not preventable, the government's score: share of later crashes |
| `check.no_rulings.current.round` | 40% | Nobody knows which crashes were ruled not preventable, the government's score: the same, rounded |
| `check.no_rulings.current.range` | 38.4 to 42.4% | Nobody knows which crashes were ruled not preventable, the government's score: 95% range |
| `check.no_rulings.current.companies` | 42,673 | Nobody knows which crashes were ruled not preventable, the government's score: companies on the list |
| `check.no_rulings.current.any` | 26.4% | Nobody knows which crashes were ruled not preventable, the government's score: companies on the list with a later crash |
| `check.no_rulings.current.none_round` | 74% | Nobody knows which crashes were ruled not preventable, the government's score: companies on the list with none, rounded |
| `check.no_rulings.current.rate` | 2.33 | Nobody knows which crashes were ruled not preventable, the government's score: later crash records per 100 trucks on the list |
| `check.no_rulings.approved.share` | 40.6% | Nobody knows which crashes were ruled not preventable, the approved version: share of later crashes |
| `check.no_rulings.approved.round` | 41% | Nobody knows which crashes were ruled not preventable, the approved version: the same, rounded |
| `check.no_rulings.approved.range` | 38.3 to 42.7% | Nobody knows which crashes were ruled not preventable, the approved version: 95% range |
| `check.no_rulings.approved.companies` | 42,703 | Nobody knows which crashes were ruled not preventable, the approved version: companies on the list |
| `check.no_rulings.approved.any` | 26.3% | Nobody knows which crashes were ruled not preventable, the approved version: companies on the list with a later crash |
| `check.no_rulings.approved.none_round` | 74% | Nobody knows which crashes were ruled not preventable, the approved version: companies on the list with none, rounded |
| `check.no_rulings.approved.rate` | 2.34 | Nobody knows which crashes were ruled not preventable, the approved version: later crash records per 100 trucks on the list |
| `check.no_rulings.approved.lead` | 0.2 | Nobody knows which crashes were ruled not preventable, the approved version: lead over the government's score, in points |
| `check.no_rulings.approved.lead_range` | -1.5 to 1.7 | Nobody knows which crashes were ruled not preventable, the approved version: 95% range of the lead |
| `check.no_rulings.simple.share` | 52.3% | Nobody knows which crashes were ruled not preventable, the simple rule: share of later crashes |
| `check.no_rulings.simple.round` | 52% | Nobody knows which crashes were ruled not preventable, the simple rule: the same, rounded |
| `check.no_rulings.simple.range` | 50.0 to 53.9% | Nobody knows which crashes were ruled not preventable, the simple rule: 95% range |
| `check.no_rulings.simple.companies` | 42,727 | Nobody knows which crashes were ruled not preventable, the simple rule: companies on the list |
| `check.no_rulings.simple.any` | 29.0% | Nobody knows which crashes were ruled not preventable, the simple rule: companies on the list with a later crash |
| `check.no_rulings.simple.none_round` | 71% | Nobody knows which crashes were ruled not preventable, the simple rule: companies on the list with none, rounded |
| `check.no_rulings.simple.rate` | 3.02 | Nobody knows which crashes were ruled not preventable, the simple rule: later crash records per 100 trucks on the list |
| `check.no_rulings.simple.lead` | 11.9 | Nobody knows which crashes were ruled not preventable, the simple rule: lead over the government's score, in points |
| `check.no_rulings.simple.lead_range` | 10.1 to 13.4 | Nobody knows which crashes were ruled not preventable, the simple rule: 95% range of the lead |
| `check.no_rulings.glm.share` | 54.8% | Nobody knows which crashes were ruled not preventable, the GLM: share of later crashes |
| `check.no_rulings.glm.round` | 55% | Nobody knows which crashes were ruled not preventable, the GLM: the same, rounded |
| `check.no_rulings.glm.range` | 52.4 to 56.3% | Nobody knows which crashes were ruled not preventable, the GLM: 95% range |
| `check.no_rulings.glm.companies` | 42,879 | Nobody knows which crashes were ruled not preventable, the GLM: companies on the list |
| `check.no_rulings.glm.any` | 31.4% | Nobody knows which crashes were ruled not preventable, the GLM: companies on the list with a later crash |
| `check.no_rulings.glm.none_round` | 69% | Nobody knows which crashes were ruled not preventable, the GLM: companies on the list with none, rounded |
| `check.no_rulings.glm.rate` | 3.16 | Nobody knows which crashes were ruled not preventable, the GLM: later crash records per 100 trucks on the list |
| `check.no_rulings.glm.lead` | 14.4 | Nobody knows which crashes were ruled not preventable, the GLM: lead over the government's score, in points |
| `check.no_rulings.glm.lead_range` | 12.5 to 15.7 | Nobody knows which crashes were ruled not preventable, the GLM: 95% range of the lead |
| `check.no_rulings.trees.share` | 56.3% | Nobody knows which crashes were ruled not preventable, boosted trees: share of later crashes |
| `check.no_rulings.trees.round` | 56% | Nobody knows which crashes were ruled not preventable, boosted trees: the same, rounded |
| `check.no_rulings.trees.range` | 54.0 to 57.8% | Nobody knows which crashes were ruled not preventable, boosted trees: 95% range |
| `check.no_rulings.trees.companies` | 42,864 | Nobody knows which crashes were ruled not preventable, boosted trees: companies on the list |
| `check.no_rulings.trees.any` | 32.6% | Nobody knows which crashes were ruled not preventable, boosted trees: companies on the list with a later crash |
| `check.no_rulings.trees.none_round` | 67% | Nobody knows which crashes were ruled not preventable, boosted trees: companies on the list with none, rounded |
| `check.no_rulings.trees.rate` | 3.25 | Nobody knows which crashes were ruled not preventable, boosted trees: later crash records per 100 trucks on the list |
| `check.no_rulings.trees.lead` | 15.9 | Nobody knows which crashes were ruled not preventable, boosted trees: lead over the government's score, in points |
| `check.no_rulings.trees.lead_range` | 14.1 to 17.4 | Nobody knows which crashes were ruled not preventable, boosted trees: 95% range of the lead |
| `check.with_miles.companies` | 224,996 | Only companies with usable mileage, picked as in the main test: companies |
| `check.with_miles.trucks` | 4,119,767 | Only companies with usable mileage, picked as in the main test: trucks |
| `check.with_miles.crashes` | 72,383 | Only companies with usable mileage, picked as in the main test: later crash records |
| `check.with_miles.chance` | 28.1% | Only companies with usable mileage, picked as in the main test: share a random list with the same trucks would have |
| `check.with_miles.chance_round` | 28% | Only companies with usable mileage, picked as in the main test: the same, rounded |
| `check.with_miles.picked_part` | 31% | Only companies with usable mileage, picked as in the main test: part of all trucks or miles on each list |
| `check.with_miles.current.share` | 39.9% | Only companies with usable mileage, picked as in the main test, the government's score: share of later crashes |
| `check.with_miles.current.round` | 40% | Only companies with usable mileage, picked as in the main test, the government's score: the same, rounded |
| `check.with_miles.current.range` | 37.7 to 41.9% | Only companies with usable mileage, picked as in the main test, the government's score: 95% range |
| `check.with_miles.current.companies` | 35,357 | Only companies with usable mileage, picked as in the main test, the government's score: companies on the list |
| `check.with_miles.current.any` | 27.6% | Only companies with usable mileage, picked as in the main test, the government's score: companies on the list with a later crash |
| `check.with_miles.current.none_round` | 72% | Only companies with usable mileage, picked as in the main test, the government's score: companies on the list with none, rounded |
| `check.with_miles.current.rate` | 2.28 | Only companies with usable mileage, picked as in the main test, the government's score: later crash records per 100 trucks on the list |
| `check.with_miles.approved.share` | 40.5% | Only companies with usable mileage, picked as in the main test, the approved version: share of later crashes |
| `check.with_miles.approved.round` | 41% | Only companies with usable mileage, picked as in the main test, the approved version: the same, rounded |
| `check.with_miles.approved.range` | 38.2 to 42.4% | Only companies with usable mileage, picked as in the main test, the approved version: 95% range |
| `check.with_miles.approved.companies` | 35,389 | Only companies with usable mileage, picked as in the main test, the approved version: companies on the list |
| `check.with_miles.approved.any` | 27.5% | Only companies with usable mileage, picked as in the main test, the approved version: companies on the list with a later crash |
| `check.with_miles.approved.none_round` | 72% | Only companies with usable mileage, picked as in the main test, the approved version: companies on the list with none, rounded |
| `check.with_miles.approved.rate` | 2.32 | Only companies with usable mileage, picked as in the main test, the approved version: later crash records per 100 trucks on the list |
| `check.with_miles.approved.lead` | 0.7 | Only companies with usable mileage, picked as in the main test, the approved version: lead over the government's score, in points |
| `check.with_miles.approved.lead_range` | -0.7 to 1.8 | Only companies with usable mileage, picked as in the main test, the approved version: 95% range of the lead |
| `check.with_miles.simple.share` | 52.1% | Only companies with usable mileage, picked as in the main test, the simple rule: share of later crashes |
| `check.with_miles.simple.round` | 52% | Only companies with usable mileage, picked as in the main test, the simple rule: the same, rounded |
| `check.with_miles.simple.range` | 49.9 to 54.0% | Only companies with usable mileage, picked as in the main test, the simple rule: 95% range |
| `check.with_miles.simple.companies` | 35,413 | Only companies with usable mileage, picked as in the main test, the simple rule: companies on the list |
| `check.with_miles.simple.any` | 30.5% | Only companies with usable mileage, picked as in the main test, the simple rule: companies on the list with a later crash |
| `check.with_miles.simple.none_round` | 70% | Only companies with usable mileage, picked as in the main test, the simple rule: companies on the list with none, rounded |
| `check.with_miles.simple.rate` | 2.99 | Only companies with usable mileage, picked as in the main test, the simple rule: later crash records per 100 trucks on the list |
| `check.with_miles.simple.lead` | 12.3 | Only companies with usable mileage, picked as in the main test, the simple rule: lead over the government's score, in points |
| `check.with_miles.simple.lead_range` | 10.5 to 13.8 | Only companies with usable mileage, picked as in the main test, the simple rule: 95% range of the lead |
| `check.with_miles.glm.share` | 54.4% | Only companies with usable mileage, picked as in the main test, the GLM: share of later crashes |
| `check.with_miles.glm.round` | 54% | Only companies with usable mileage, picked as in the main test, the GLM: the same, rounded |
| `check.with_miles.glm.range` | 52.1 to 56.2% | Only companies with usable mileage, picked as in the main test, the GLM: 95% range |
| `check.with_miles.glm.companies` | 35,540 | Only companies with usable mileage, picked as in the main test, the GLM: companies on the list |
| `check.with_miles.glm.any` | 32.8% | Only companies with usable mileage, picked as in the main test, the GLM: companies on the list with a later crash |
| `check.with_miles.glm.none_round` | 67% | Only companies with usable mileage, picked as in the main test, the GLM: companies on the list with none, rounded |
| `check.with_miles.glm.rate` | 3.12 | Only companies with usable mileage, picked as in the main test, the GLM: later crash records per 100 trucks on the list |
| `check.with_miles.glm.lead` | 14.6 | Only companies with usable mileage, picked as in the main test, the GLM: lead over the government's score, in points |
| `check.with_miles.glm.lead_range` | 12.8 to 16.0 | Only companies with usable mileage, picked as in the main test, the GLM: 95% range of the lead |
| `check.with_miles.trees.share` | 56.0% | Only companies with usable mileage, picked as in the main test, boosted trees: share of later crashes |
| `check.with_miles.trees.round` | 56% | Only companies with usable mileage, picked as in the main test, boosted trees: the same, rounded |
| `check.with_miles.trees.range` | 53.7 to 57.7% | Only companies with usable mileage, picked as in the main test, boosted trees: 95% range |
| `check.with_miles.trees.companies` | 35,535 | Only companies with usable mileage, picked as in the main test, boosted trees: companies on the list |
| `check.with_miles.trees.any` | 34.1% | Only companies with usable mileage, picked as in the main test, boosted trees: companies on the list with a later crash |
| `check.with_miles.trees.none_round` | 66% | Only companies with usable mileage, picked as in the main test, boosted trees: companies on the list with none, rounded |
| `check.with_miles.trees.rate` | 3.21 | Only companies with usable mileage, picked as in the main test, boosted trees: later crash records per 100 trucks on the list |
| `check.with_miles.trees.lead` | 16.1 | Only companies with usable mileage, picked as in the main test, boosted trees: lead over the government's score, in points |
| `check.with_miles.trees.lead_range` | 14.3 to 17.6 | Only companies with usable mileage, picked as in the main test, boosted trees: 95% range of the lead |
| `check.same_mileage.companies` | 224,996 | The same trucks among fleets that drive about the same miles per truck: companies |
| `check.same_mileage.trucks` | 4,119,767 | The same trucks among fleets that drive about the same miles per truck: trucks |
| `check.same_mileage.crashes` | 72,383 | The same trucks among fleets that drive about the same miles per truck: later crash records |
| `check.same_mileage.chance` | 32.9% | The same trucks among fleets that drive about the same miles per truck: share a random list with the same trucks would have |
| `check.same_mileage.chance_round` | 33% | The same trucks among fleets that drive about the same miles per truck: the same, rounded |
| `check.same_mileage.picked_part` | 31% | The same trucks among fleets that drive about the same miles per truck: part of all trucks or miles on each list |
| `check.same_mileage.current.share` | 39.9% | The same trucks among fleets that drive about the same miles per truck, the government's score: share of later crashes |
| `check.same_mileage.current.round` | 40% | The same trucks among fleets that drive about the same miles per truck, the government's score: the same, rounded |
| `check.same_mileage.current.range` | 37.7 to 41.9% | The same trucks among fleets that drive about the same miles per truck, the government's score: 95% range |
| `check.same_mileage.current.companies` | 35,357 | The same trucks among fleets that drive about the same miles per truck, the government's score: companies on the list |
| `check.same_mileage.current.any` | 27.6% | The same trucks among fleets that drive about the same miles per truck, the government's score: companies on the list with a later crash |
| `check.same_mileage.current.none_round` | 72% | The same trucks among fleets that drive about the same miles per truck, the government's score: companies on the list with none, rounded |
| `check.same_mileage.current.rate` | 2.28 | The same trucks among fleets that drive about the same miles per truck, the government's score: later crash records per 100 trucks on the list |
| `check.same_mileage.approved.share` | 40.0% | The same trucks among fleets that drive about the same miles per truck, the approved version: share of later crashes |
| `check.same_mileage.approved.round` | 40% | The same trucks among fleets that drive about the same miles per truck, the approved version: the same, rounded |
| `check.same_mileage.approved.range` | 37.8 to 41.9% | The same trucks among fleets that drive about the same miles per truck, the approved version: 95% range |
| `check.same_mileage.approved.companies` | 35,387 | The same trucks among fleets that drive about the same miles per truck, the approved version: companies on the list |
| `check.same_mileage.approved.any` | 27.6% | The same trucks among fleets that drive about the same miles per truck, the approved version: companies on the list with a later crash |
| `check.same_mileage.approved.none_round` | 72% | The same trucks among fleets that drive about the same miles per truck, the approved version: companies on the list with none, rounded |
| `check.same_mileage.approved.rate` | 2.29 | The same trucks among fleets that drive about the same miles per truck, the approved version: later crash records per 100 trucks on the list |
| `check.same_mileage.approved.lead` | 0.1 | The same trucks among fleets that drive about the same miles per truck, the approved version: lead over the government's score, in points |
| `check.same_mileage.approved.lead_range` | -0.4 to 0.4 | The same trucks among fleets that drive about the same miles per truck, the approved version: 95% range of the lead |
| `check.same_mileage.simple.share` | 44.3% | The same trucks among fleets that drive about the same miles per truck, the simple rule: share of later crashes |
| `check.same_mileage.simple.round` | 44% | The same trucks among fleets that drive about the same miles per truck, the simple rule: the same, rounded |
| `check.same_mileage.simple.range` | 42.0 to 46.2% | The same trucks among fleets that drive about the same miles per truck, the simple rule: 95% range |
| `check.same_mileage.simple.companies` | 35,425 | The same trucks among fleets that drive about the same miles per truck, the simple rule: companies on the list |
| `check.same_mileage.simple.any` | 29.3% | The same trucks among fleets that drive about the same miles per truck, the simple rule: companies on the list with a later crash |
| `check.same_mileage.simple.none_round` | 71% | The same trucks among fleets that drive about the same miles per truck, the simple rule: companies on the list with none, rounded |
| `check.same_mileage.simple.rate` | 2.54 | The same trucks among fleets that drive about the same miles per truck, the simple rule: later crash records per 100 trucks on the list |
| `check.same_mileage.simple.lead` | 4.4 | The same trucks among fleets that drive about the same miles per truck, the simple rule: lead over the government's score, in points |
| `check.same_mileage.simple.lead_range` | 3.6 to 4.9 | The same trucks among fleets that drive about the same miles per truck, the simple rule: 95% range of the lead |
| `check.same_mileage.glm.share` | 45.3% | The same trucks among fleets that drive about the same miles per truck, the GLM: share of later crashes |
| `check.same_mileage.glm.round` | 45% | The same trucks among fleets that drive about the same miles per truck, the GLM: the same, rounded |
| `check.same_mileage.glm.range` | 43.1 to 47.2% | The same trucks among fleets that drive about the same miles per truck, the GLM: 95% range |
| `check.same_mileage.glm.companies` | 35,596 | The same trucks among fleets that drive about the same miles per truck, the GLM: companies on the list |
| `check.same_mileage.glm.any` | 30.8% | The same trucks among fleets that drive about the same miles per truck, the GLM: companies on the list with a later crash |
| `check.same_mileage.glm.none_round` | 69% | The same trucks among fleets that drive about the same miles per truck, the GLM: companies on the list with none, rounded |
| `check.same_mileage.glm.rate` | 2.59 | The same trucks among fleets that drive about the same miles per truck, the GLM: later crash records per 100 trucks on the list |
| `check.same_mileage.glm.lead` | 5.4 | The same trucks among fleets that drive about the same miles per truck, the GLM: lead over the government's score, in points |
| `check.same_mileage.glm.lead_range` | 4.6 to 6.0 | The same trucks among fleets that drive about the same miles per truck, the GLM: 95% range of the lead |
| `check.same_mileage.trees.share` | 47.3% | The same trucks among fleets that drive about the same miles per truck, boosted trees: share of later crashes |
| `check.same_mileage.trees.round` | 47% | The same trucks among fleets that drive about the same miles per truck, boosted trees: the same, rounded |
| `check.same_mileage.trees.range` | 45.0 to 49.2% | The same trucks among fleets that drive about the same miles per truck, boosted trees: 95% range |
| `check.same_mileage.trees.companies` | 35,609 | The same trucks among fleets that drive about the same miles per truck, boosted trees: companies on the list |
| `check.same_mileage.trees.any` | 32.3% | The same trucks among fleets that drive about the same miles per truck, boosted trees: companies on the list with a later crash |
| `check.same_mileage.trees.none_round` | 68% | The same trucks among fleets that drive about the same miles per truck, boosted trees: companies on the list with none, rounded |
| `check.same_mileage.trees.rate` | 2.71 | The same trucks among fleets that drive about the same miles per truck, boosted trees: later crash records per 100 trucks on the list |
| `check.same_mileage.trees.lead` | 7.4 | The same trucks among fleets that drive about the same miles per truck, boosted trees: lead over the government's score, in points |
| `check.same_mileage.trees.lead_range` | 6.6 to 8.0 | The same trucks among fleets that drive about the same miles per truck, boosted trees: 95% range of the lead |
| `check.same_mileage_filed.companies` | 95,346 | The same, with only fleet sizes and mileage filed before the forecast date: companies |
| `check.same_mileage_filed.trucks` | 1,273,399 | The same, with only fleet sizes and mileage filed before the forecast date: trucks |
| `check.same_mileage_filed.crashes` | 21,195 | The same, with only fleet sizes and mileage filed before the forecast date: later crash records |
| `check.same_mileage_filed.chance` | 31.0% | The same, with only fleet sizes and mileage filed before the forecast date: share a random list with the same trucks would have |
| `check.same_mileage_filed.chance_round` | 31% | The same, with only fleet sizes and mileage filed before the forecast date: the same, rounded |
| `check.same_mileage_filed.picked_part` | 28% | The same, with only fleet sizes and mileage filed before the forecast date: part of all trucks or miles on each list |
| `check.same_mileage_filed.current.share` | 37.7% | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: share of later crashes |
| `check.same_mileage_filed.current.round` | 38% | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: the same, rounded |
| `check.same_mileage_filed.current.range` | 33.7 to 42.6% | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: 95% range |
| `check.same_mileage_filed.current.companies` | 14,822 | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: companies on the list |
| `check.same_mileage_filed.current.any` | 20.9% | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: companies on the list with a later crash |
| `check.same_mileage_filed.current.none_round` | 79% | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: companies on the list with none, rounded |
| `check.same_mileage_filed.current.rate` | 2.25 | The same, with only fleet sizes and mileage filed before the forecast date, the government's score: later crash records per 100 trucks on the list |
| `check.same_mileage_filed.approved.share` | 37.5% | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: share of later crashes |
| `check.same_mileage_filed.approved.round` | 38% | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: the same, rounded |
| `check.same_mileage_filed.approved.range` | 33.6 to 42.5% | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: 95% range |
| `check.same_mileage_filed.approved.companies` | 14,839 | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: companies on the list |
| `check.same_mileage_filed.approved.any` | 21.0% | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: companies on the list with a later crash |
| `check.same_mileage_filed.approved.none_round` | 79% | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: companies on the list with none, rounded |
| `check.same_mileage_filed.approved.rate` | 2.24 | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: later crash records per 100 trucks on the list |
| `check.same_mileage_filed.approved.lead` | -0.2 | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: lead over the government's score, in points |
| `check.same_mileage_filed.approved.lead_range` | -0.6 to 0.3 | The same, with only fleet sizes and mileage filed before the forecast date, the approved version: 95% range of the lead |
| `check.same_mileage_filed.simple.share` | 42.7% | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: share of later crashes |
| `check.same_mileage_filed.simple.round` | 43% | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: the same, rounded |
| `check.same_mileage_filed.simple.range` | 38.2 to 47.3% | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: 95% range |
| `check.same_mileage_filed.simple.companies` | 14,847 | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: companies on the list |
| `check.same_mileage_filed.simple.any` | 23.0% | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: companies on the list with a later crash |
| `check.same_mileage_filed.simple.none_round` | 77% | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: companies on the list with none, rounded |
| `check.same_mileage_filed.simple.rate` | 2.55 | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: later crash records per 100 trucks on the list |
| `check.same_mileage_filed.simple.lead` | 4.9 | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: lead over the government's score, in points |
| `check.same_mileage_filed.simple.lead_range` | 3.8 to 5.8 | The same, with only fleet sizes and mileage filed before the forecast date, the simple rule: 95% range of the lead |
| `check.same_mileage_filed.glm.share` | 42.9% | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: share of later crashes |
| `check.same_mileage_filed.glm.round` | 43% | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: the same, rounded |
| `check.same_mileage_filed.glm.range` | 38.6 to 47.7% | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: 95% range |
| `check.same_mileage_filed.glm.companies` | 14,941 | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: companies on the list |
| `check.same_mileage_filed.glm.any` | 23.7% | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: companies on the list with a later crash |
| `check.same_mileage_filed.glm.none_round` | 76% | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: companies on the list with none, rounded |
| `check.same_mileage_filed.glm.rate` | 2.56 | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: later crash records per 100 trucks on the list |
| `check.same_mileage_filed.glm.lead` | 5.2 | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: lead over the government's score, in points |
| `check.same_mileage_filed.glm.lead_range` | 4.0 to 6.2 | The same, with only fleet sizes and mileage filed before the forecast date, the GLM: 95% range of the lead |
| `check.same_mileage_filed.trees.share` | 45.2% | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: share of later crashes |
| `check.same_mileage_filed.trees.round` | 45% | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: the same, rounded |
| `check.same_mileage_filed.trees.range` | 40.7 to 49.8% | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: 95% range |
| `check.same_mileage_filed.trees.companies` | 14,902 | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: companies on the list |
| `check.same_mileage_filed.trees.any` | 25.1% | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: companies on the list with a later crash |
| `check.same_mileage_filed.trees.none_round` | 75% | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: companies on the list with none, rounded |
| `check.same_mileage_filed.trees.rate` | 2.70 | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: later crash records per 100 trucks on the list |
| `check.same_mileage_filed.trees.lead` | 7.5 | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: lead over the government's score, in points |
| `check.same_mileage_filed.trees.lead_range` | 6.2 to 8.4 | The same, with only fleet sizes and mileage filed before the forecast date, boosted trees: 95% range of the lead |
| `check.miles.companies` | 224,996 | The same miles, with each list put in order of crashes per mile: companies |
| `check.miles.trucks` | 4,119,767 | The same miles, with each list put in order of crashes per mile: trucks |
| `check.miles.crashes` | 72,383 | The same miles, with each list put in order of crashes per mile: later crash records |
| `check.miles.chance` | 35.8% | The same miles, with each list put in order of crashes per mile: share a random list with the same trucks would have |
| `check.miles.chance_round` | 36% | The same miles, with each list put in order of crashes per mile: the same, rounded |
| `check.miles.picked_part` | 37% | The same miles, with each list put in order of crashes per mile: part of all trucks or miles on each list |
| `check.miles.current.share` | 39.9% | The same miles, with each list put in order of crashes per mile, the government's score: share of later crashes |
| `check.miles.current.round` | 40% | The same miles, with each list put in order of crashes per mile, the government's score: the same, rounded |
| `check.miles.current.range` | 37.7 to 41.9% | The same miles, with each list put in order of crashes per mile, the government's score: 95% range |
| `check.miles.current.companies` | 35,357 | The same miles, with each list put in order of crashes per mile, the government's score: companies on the list |
| `check.miles.current.any` | 27.6% | The same miles, with each list put in order of crashes per mile, the government's score: companies on the list with a later crash |
| `check.miles.current.none_round` | 72% | The same miles, with each list put in order of crashes per mile, the government's score: companies on the list with none, rounded |
| `check.miles.current.rate` | 0.479 | The same miles, with each list put in order of crashes per mile, the government's score: later crash records per million miles on the list |
| `check.miles.approved.share` | 40.0% | The same miles, with each list put in order of crashes per mile, the approved version: share of later crashes |
| `check.miles.approved.round` | 40% | The same miles, with each list put in order of crashes per mile, the approved version: the same, rounded |
| `check.miles.approved.range` | 37.9 to 42.0% | The same miles, with each list put in order of crashes per mile, the approved version: 95% range |
| `check.miles.approved.companies` | 35,218 | The same miles, with each list put in order of crashes per mile, the approved version: companies on the list |
| `check.miles.approved.any` | 27.6% | The same miles, with each list put in order of crashes per mile, the approved version: companies on the list with a later crash |
| `check.miles.approved.none_round` | 72% | The same miles, with each list put in order of crashes per mile, the approved version: companies on the list with none, rounded |
| `check.miles.approved.rate` | 0.481 | The same miles, with each list put in order of crashes per mile, the approved version: later crash records per million miles on the list |
| `check.miles.approved.lead` | 0.2 | The same miles, with each list put in order of crashes per mile, the approved version: lead over the government's score, in points |
| `check.miles.approved.lead_range` | -0.3 to 0.6 | The same miles, with each list put in order of crashes per mile, the approved version: 95% range of the lead |
| `check.miles.simple.share` | 52.7% | The same miles, with each list put in order of crashes per mile, the simple rule: share of later crashes |
| `check.miles.simple.round` | 53% | The same miles, with each list put in order of crashes per mile, the simple rule: the same, rounded |
| `check.miles.simple.range` | 50.3 to 54.7% | The same miles, with each list put in order of crashes per mile, the simple rule: 95% range |
| `check.miles.simple.companies` | 106,591 | The same miles, with each list put in order of crashes per mile, the simple rule: companies on the list |
| `check.miles.simple.any` | 15.0% | The same miles, with each list put in order of crashes per mile, the simple rule: companies on the list with a later crash |
| `check.miles.simple.none_round` | 85% | The same miles, with each list put in order of crashes per mile, the simple rule: companies on the list with none, rounded |
| `check.miles.simple.rate` | 0.634 | The same miles, with each list put in order of crashes per mile, the simple rule: later crash records per million miles on the list |
| `check.miles.simple.lead` | 12.8 | The same miles, with each list put in order of crashes per mile, the simple rule: lead over the government's score, in points |
| `check.miles.simple.lead_range` | 11.9 to 13.6 | The same miles, with each list put in order of crashes per mile, the simple rule: 95% range of the lead |
| `check.miles.glm.share` | 53.1% | The same miles, with each list put in order of crashes per mile, the GLM: share of later crashes |
| `check.miles.glm.round` | 53% | The same miles, with each list put in order of crashes per mile, the GLM: the same, rounded |
| `check.miles.glm.range` | 50.9 to 55.0% | The same miles, with each list put in order of crashes per mile, the GLM: 95% range |
| `check.miles.glm.companies` | 100,349 | The same miles, with each list put in order of crashes per mile, the GLM: companies on the list |
| `check.miles.glm.any` | 16.1% | The same miles, with each list put in order of crashes per mile, the GLM: companies on the list with a later crash |
| `check.miles.glm.none_round` | 84% | The same miles, with each list put in order of crashes per mile, the GLM: companies on the list with none, rounded |
| `check.miles.glm.rate` | 0.639 | The same miles, with each list put in order of crashes per mile, the GLM: later crash records per million miles on the list |
| `check.miles.glm.lead` | 13.2 | The same miles, with each list put in order of crashes per mile, the GLM: lead over the government's score, in points |
| `check.miles.glm.lead_range` | 12.4 to 14.1 | The same miles, with each list put in order of crashes per mile, the GLM: 95% range of the lead |
| `check.miles.trees.share` | 54.5% | The same miles, with each list put in order of crashes per mile, boosted trees: share of later crashes |
| `check.miles.trees.round` | 55% | The same miles, with each list put in order of crashes per mile, boosted trees: the same, rounded |
| `check.miles.trees.range` | 52.2 to 56.5% | The same miles, with each list put in order of crashes per mile, boosted trees: 95% range |
| `check.miles.trees.companies` | 94,715 | The same miles, with each list put in order of crashes per mile, boosted trees: companies on the list |
| `check.miles.trees.any` | 17.5% | The same miles, with each list put in order of crashes per mile, boosted trees: companies on the list with a later crash |
| `check.miles.trees.none_round` | 82% | The same miles, with each list put in order of crashes per mile, boosted trees: companies on the list with none, rounded |
| `check.miles.trees.rate` | 0.656 | The same miles, with each list put in order of crashes per mile, boosted trees: later crash records per million miles on the list |
| `check.miles.trees.lead` | 14.7 | The same miles, with each list put in order of crashes per mile, boosted trees: lead over the government's score, in points |
| `check.miles.trees.lead_range` | 13.8 to 15.4 | The same miles, with each list put in order of crashes per mile, boosted trees: 95% range of the lead |
| `check.miles_same_order.companies` | 224,996 | The same miles, with each list in the main test's order: companies |
| `check.miles_same_order.trucks` | 4,119,767 | The same miles, with each list in the main test's order: trucks |
| `check.miles_same_order.crashes` | 72,383 | The same miles, with each list in the main test's order: later crash records |
| `check.miles_same_order.chance` | 35.8% | The same miles, with each list in the main test's order: share a random list with the same trucks would have |
| `check.miles_same_order.chance_round` | 36% | The same miles, with each list in the main test's order: the same, rounded |
| `check.miles_same_order.picked_part` | 37% | The same miles, with each list in the main test's order: part of all trucks or miles on each list |
| `check.miles_same_order.current.share` | 39.9% | The same miles, with each list in the main test's order, the government's score: share of later crashes |
| `check.miles_same_order.current.round` | 40% | The same miles, with each list in the main test's order, the government's score: the same, rounded |
| `check.miles_same_order.current.range` | 37.7 to 41.9% | The same miles, with each list in the main test's order, the government's score: 95% range |
| `check.miles_same_order.current.companies` | 35,357 | The same miles, with each list in the main test's order, the government's score: companies on the list |
| `check.miles_same_order.current.any` | 27.6% | The same miles, with each list in the main test's order, the government's score: companies on the list with a later crash |
| `check.miles_same_order.current.none_round` | 72% | The same miles, with each list in the main test's order, the government's score: companies on the list with none, rounded |
| `check.miles_same_order.current.rate` | 0.479 | The same miles, with each list in the main test's order, the government's score: later crash records per million miles on the list |
| `check.miles_same_order.approved.share` | 40.0% | The same miles, with each list in the main test's order, the approved version: share of later crashes |
| `check.miles_same_order.approved.round` | 40% | The same miles, with each list in the main test's order, the approved version: the same, rounded |
| `check.miles_same_order.approved.range` | 37.9 to 42.0% | The same miles, with each list in the main test's order, the approved version: 95% range |
| `check.miles_same_order.approved.companies` | 35,218 | The same miles, with each list in the main test's order, the approved version: companies on the list |
| `check.miles_same_order.approved.any` | 27.6% | The same miles, with each list in the main test's order, the approved version: companies on the list with a later crash |
| `check.miles_same_order.approved.none_round` | 72% | The same miles, with each list in the main test's order, the approved version: companies on the list with none, rounded |
| `check.miles_same_order.approved.rate` | 0.481 | The same miles, with each list in the main test's order, the approved version: later crash records per million miles on the list |
| `check.miles_same_order.approved.lead` | 0.2 | The same miles, with each list in the main test's order, the approved version: lead over the government's score, in points |
| `check.miles_same_order.approved.lead_range` | -0.3 to 0.6 | The same miles, with each list in the main test's order, the approved version: 95% range of the lead |
| `check.miles_same_order.simple.share` | 39.5% | The same miles, with each list in the main test's order, the simple rule: share of later crashes |
| `check.miles_same_order.simple.round` | 40% | The same miles, with each list in the main test's order, the simple rule: the same, rounded |
| `check.miles_same_order.simple.range` | 37.4 to 41.7% | The same miles, with each list in the main test's order, the simple rule: 95% range |
| `check.miles_same_order.simple.companies` | 32,702 | The same miles, with each list in the main test's order, the simple rule: companies on the list |
| `check.miles_same_order.simple.any` | 28.4% | The same miles, with each list in the main test's order, the simple rule: companies on the list with a later crash |
| `check.miles_same_order.simple.none_round` | 72% | The same miles, with each list in the main test's order, the simple rule: companies on the list with none, rounded |
| `check.miles_same_order.simple.rate` | 0.475 | The same miles, with each list in the main test's order, the simple rule: later crash records per million miles on the list |
| `check.miles_same_order.simple.lead` | -0.3 | The same miles, with each list in the main test's order, the simple rule: lead over the government's score, in points |
| `check.miles_same_order.simple.lead_range` | -1.1 to 0.5 | The same miles, with each list in the main test's order, the simple rule: 95% range of the lead |
| `check.miles_same_order.glm.share` | 37.7% | The same miles, with each list in the main test's order, the GLM: share of later crashes |
| `check.miles_same_order.glm.round` | 38% | The same miles, with each list in the main test's order, the GLM: the same, rounded |
| `check.miles_same_order.glm.range` | 35.4 to 39.8% | The same miles, with each list in the main test's order, the GLM: 95% range |
| `check.miles_same_order.glm.companies` | 27,571 | The same miles, with each list in the main test's order, the GLM: companies on the list |
| `check.miles_same_order.glm.any` | 31.1% | The same miles, with each list in the main test's order, the GLM: companies on the list with a later crash |
| `check.miles_same_order.glm.none_round` | 69% | The same miles, with each list in the main test's order, the GLM: companies on the list with none, rounded |
| `check.miles_same_order.glm.rate` | 0.453 | The same miles, with each list in the main test's order, the GLM: later crash records per million miles on the list |
| `check.miles_same_order.glm.lead` | -2.2 | The same miles, with each list in the main test's order, the GLM: lead over the government's score, in points |
| `check.miles_same_order.glm.lead_range` | -3.2 to -1.4 | The same miles, with each list in the main test's order, the GLM: 95% range of the lead |
| `check.miles_same_order.trees.share` | 37.3% | The same miles, with each list in the main test's order, boosted trees: share of later crashes |
| `check.miles_same_order.trees.round` | 37% | The same miles, with each list in the main test's order, boosted trees: the same, rounded |
| `check.miles_same_order.trees.range` | 35.2 to 39.3% | The same miles, with each list in the main test's order, boosted trees: 95% range |
| `check.miles_same_order.trees.companies` | 23,065 | The same miles, with each list in the main test's order, boosted trees: companies on the list |
| `check.miles_same_order.trees.any` | 35.0% | The same miles, with each list in the main test's order, boosted trees: companies on the list with a later crash |
| `check.miles_same_order.trees.none_round` | 65% | The same miles, with each list in the main test's order, boosted trees: companies on the list with none, rounded |
| `check.miles_same_order.trees.rate` | 0.448 | The same miles, with each list in the main test's order, boosted trees: later crash records per million miles on the list |
| `check.miles_same_order.trees.lead` | -2.6 | The same miles, with each list in the main test's order, boosted trees: lead over the government's score, in points |
| `check.miles_same_order.trees.lead_range` | -3.4 to -1.9 | The same miles, with each list in the main test's order, boosted trees: 95% range of the lead |
| `check.part1.companies` | 266,348 | Crashes from December 2025 to February 2026: companies |
| `check.part1.trucks` | 4,719,961 | Crashes from December 2025 to February 2026: trucks |
| `check.part1.crashes` | 24,928 | Crashes from December 2025 to February 2026: later crash records |
| `check.part1.chance` | 26.9% | Crashes from December 2025 to February 2026: share a random list with the same trucks would have |
| `check.part1.chance_round` | 27% | Crashes from December 2025 to February 2026: the same, rounded |
| `check.part1.picked_part` | 30% | Crashes from December 2025 to February 2026: part of all trucks or miles on each list |
| `check.part1.current.share` | 41.7% | Crashes from December 2025 to February 2026, the government's score: share of later crashes |
| `check.part1.current.round` | 42% | Crashes from December 2025 to February 2026, the government's score: the same, rounded |
| `check.part1.current.range` | 39.6 to 43.7% | Crashes from December 2025 to February 2026, the government's score: 95% range |
| `check.part1.current.companies` | 42,522 | Crashes from December 2025 to February 2026, the government's score: companies on the list |
| `check.part1.current.any` | 12.4% | Crashes from December 2025 to February 2026, the government's score: companies on the list with a later crash |
| `check.part1.current.none_round` | 88% | Crashes from December 2025 to February 2026, the government's score: companies on the list with none, rounded |
| `check.part1.current.rate` | 0.74 | Crashes from December 2025 to February 2026, the government's score: later crash records per 100 trucks on the list |
| `check.part1.approved.share` | 41.9% | Crashes from December 2025 to February 2026, the approved version: share of later crashes |
| `check.part1.approved.round` | 42% | Crashes from December 2025 to February 2026, the approved version: the same, rounded |
| `check.part1.approved.range` | 39.3 to 43.9% | Crashes from December 2025 to February 2026, the approved version: 95% range |
| `check.part1.approved.companies` | 42,559 | Crashes from December 2025 to February 2026, the approved version: companies on the list |
| `check.part1.approved.any` | 12.3% | Crashes from December 2025 to February 2026, the approved version: companies on the list with a later crash |
| `check.part1.approved.none_round` | 88% | Crashes from December 2025 to February 2026, the approved version: companies on the list with none, rounded |
| `check.part1.approved.rate` | 0.75 | Crashes from December 2025 to February 2026, the approved version: later crash records per 100 trucks on the list |
| `check.part1.approved.lead` | 0.2 | Crashes from December 2025 to February 2026, the approved version: lead over the government's score, in points |
| `check.part1.approved.lead_range` | -1.7 to 1.7 | Crashes from December 2025 to February 2026, the approved version: 95% range of the lead |
| `check.part1.simple.share` | 54.3% | Crashes from December 2025 to February 2026, the simple rule: share of later crashes |
| `check.part1.simple.round` | 54% | Crashes from December 2025 to February 2026, the simple rule: the same, rounded |
| `check.part1.simple.range` | 52.1 to 56.0% | Crashes from December 2025 to February 2026, the simple rule: 95% range |
| `check.part1.simple.companies` | 42,584 | Crashes from December 2025 to February 2026, the simple rule: companies on the list |
| `check.part1.simple.any` | 14.2% | Crashes from December 2025 to February 2026, the simple rule: companies on the list with a later crash |
| `check.part1.simple.none_round` | 86% | Crashes from December 2025 to February 2026, the simple rule: companies on the list with none, rounded |
| `check.part1.simple.rate` | 0.97 | Crashes from December 2025 to February 2026, the simple rule: later crash records per 100 trucks on the list |
| `check.part1.simple.lead` | 12.6 | Crashes from December 2025 to February 2026, the simple rule: lead over the government's score, in points |
| `check.part1.simple.lead_range` | 10.7 to 14.0 | Crashes from December 2025 to February 2026, the simple rule: 95% range of the lead |
| `check.part1.glm.share` | 57.3% | Crashes from December 2025 to February 2026, the GLM: share of later crashes |
| `check.part1.glm.round` | 57% | Crashes from December 2025 to February 2026, the GLM: the same, rounded |
| `check.part1.glm.range` | 55.0 to 58.8% | Crashes from December 2025 to February 2026, the GLM: 95% range |
| `check.part1.glm.companies` | 42,734 | Crashes from December 2025 to February 2026, the GLM: companies on the list |
| `check.part1.glm.any` | 15.5% | Crashes from December 2025 to February 2026, the GLM: companies on the list with a later crash |
| `check.part1.glm.none_round` | 85% | Crashes from December 2025 to February 2026, the GLM: companies on the list with none, rounded |
| `check.part1.glm.rate` | 1.02 | Crashes from December 2025 to February 2026, the GLM: later crash records per 100 trucks on the list |
| `check.part1.glm.lead` | 15.6 | Crashes from December 2025 to February 2026, the GLM: lead over the government's score, in points |
| `check.part1.glm.lead_range` | 13.7 to 17.0 | Crashes from December 2025 to February 2026, the GLM: 95% range of the lead |
| `check.part1.trees.share` | 58.8% | Crashes from December 2025 to February 2026, boosted trees: share of later crashes |
| `check.part1.trees.round` | 59% | Crashes from December 2025 to February 2026, boosted trees: the same, rounded |
| `check.part1.trees.range` | 56.6 to 60.3% | Crashes from December 2025 to February 2026, boosted trees: 95% range |
| `check.part1.trees.companies` | 42,725 | Crashes from December 2025 to February 2026, boosted trees: companies on the list |
| `check.part1.trees.any` | 16.0% | Crashes from December 2025 to February 2026, boosted trees: companies on the list with a later crash |
| `check.part1.trees.none_round` | 84% | Crashes from December 2025 to February 2026, boosted trees: companies on the list with none, rounded |
| `check.part1.trees.rate` | 1.05 | Crashes from December 2025 to February 2026, boosted trees: later crash records per 100 trucks on the list |
| `check.part1.trees.lead` | 17.1 | Crashes from December 2025 to February 2026, boosted trees: lead over the government's score, in points |
| `check.part1.trees.lead_range` | 15.3 to 18.5 | Crashes from December 2025 to February 2026, boosted trees: 95% range of the lead |
| `check.part1.name` | December 2025 to February 2026 | The months in this part |
| `check.part2.companies` | 266,348 | Crashes from March 2026 to May 2026: companies |
| `check.part2.trucks` | 4,719,961 | Crashes from March 2026 to May 2026: trucks |
| `check.part2.crashes` | 23,547 | Crashes from March 2026 to May 2026: later crash records |
| `check.part2.chance` | 27.1% | Crashes from March 2026 to May 2026: share a random list with the same trucks would have |
| `check.part2.chance_round` | 27% | Crashes from March 2026 to May 2026: the same, rounded |
| `check.part2.picked_part` | 30% | Crashes from March 2026 to May 2026: part of all trucks or miles on each list |
| `check.part2.current.share` | 40.8% | Crashes from March 2026 to May 2026, the government's score: share of later crashes |
| `check.part2.current.round` | 41% | Crashes from March 2026 to May 2026, the government's score: the same, rounded |
| `check.part2.current.range` | 38.8 to 42.8% | Crashes from March 2026 to May 2026, the government's score: 95% range |
| `check.part2.current.companies` | 42,522 | Crashes from March 2026 to May 2026, the government's score: companies on the list |
| `check.part2.current.any` | 12.0% | Crashes from March 2026 to May 2026, the government's score: companies on the list with a later crash |
| `check.part2.current.none_round` | 88% | Crashes from March 2026 to May 2026, the government's score: companies on the list with none, rounded |
| `check.part2.current.rate` | 0.69 | Crashes from March 2026 to May 2026, the government's score: later crash records per 100 trucks on the list |
| `check.part2.approved.share` | 41.4% | Crashes from March 2026 to May 2026, the approved version: share of later crashes |
| `check.part2.approved.round` | 41% | Crashes from March 2026 to May 2026, the approved version: the same, rounded |
| `check.part2.approved.range` | 38.8 to 43.6% | Crashes from March 2026 to May 2026, the approved version: 95% range |
| `check.part2.approved.companies` | 42,559 | Crashes from March 2026 to May 2026, the approved version: companies on the list |
| `check.part2.approved.any` | 12.0% | Crashes from March 2026 to May 2026, the approved version: companies on the list with a later crash |
| `check.part2.approved.none_round` | 88% | Crashes from March 2026 to May 2026, the approved version: companies on the list with none, rounded |
| `check.part2.approved.rate` | 0.70 | Crashes from March 2026 to May 2026, the approved version: later crash records per 100 trucks on the list |
| `check.part2.approved.lead` | 0.6 | Crashes from March 2026 to May 2026, the approved version: lead over the government's score, in points |
| `check.part2.approved.lead_range` | -1.3 to 2.2 | Crashes from March 2026 to May 2026, the approved version: 95% range of the lead |
| `check.part2.simple.share` | 52.9% | Crashes from March 2026 to May 2026, the simple rule: share of later crashes |
| `check.part2.simple.round` | 53% | Crashes from March 2026 to May 2026, the simple rule: the same, rounded |
| `check.part2.simple.range` | 50.7 to 54.6% | Crashes from March 2026 to May 2026, the simple rule: 95% range |
| `check.part2.simple.companies` | 42,584 | Crashes from March 2026 to May 2026, the simple rule: companies on the list |
| `check.part2.simple.any` | 13.6% | Crashes from March 2026 to May 2026, the simple rule: companies on the list with a later crash |
| `check.part2.simple.none_round` | 86% | Crashes from March 2026 to May 2026, the simple rule: companies on the list with none, rounded |
| `check.part2.simple.rate` | 0.89 | Crashes from March 2026 to May 2026, the simple rule: later crash records per 100 trucks on the list |
| `check.part2.simple.lead` | 12.1 | Crashes from March 2026 to May 2026, the simple rule: lead over the government's score, in points |
| `check.part2.simple.lead_range` | 10.3 to 13.7 | Crashes from March 2026 to May 2026, the simple rule: 95% range of the lead |
| `check.part2.glm.share` | 55.1% | Crashes from March 2026 to May 2026, the GLM: share of later crashes |
| `check.part2.glm.round` | 55% | Crashes from March 2026 to May 2026, the GLM: the same, rounded |
| `check.part2.glm.range` | 52.9 to 56.6% | Crashes from March 2026 to May 2026, the GLM: 95% range |
| `check.part2.glm.companies` | 42,734 | Crashes from March 2026 to May 2026, the GLM: companies on the list |
| `check.part2.glm.any` | 14.5% | Crashes from March 2026 to May 2026, the GLM: companies on the list with a later crash |
| `check.part2.glm.none_round` | 86% | Crashes from March 2026 to May 2026, the GLM: companies on the list with none, rounded |
| `check.part2.glm.rate` | 0.93 | Crashes from March 2026 to May 2026, the GLM: later crash records per 100 trucks on the list |
| `check.part2.glm.lead` | 14.3 | Crashes from March 2026 to May 2026, the GLM: lead over the government's score, in points |
| `check.part2.glm.lead_range` | 12.4 to 15.8 | Crashes from March 2026 to May 2026, the GLM: 95% range of the lead |
| `check.part2.trees.share` | 57.0% | Crashes from March 2026 to May 2026, boosted trees: share of later crashes |
| `check.part2.trees.round` | 57% | Crashes from March 2026 to May 2026, boosted trees: the same, rounded |
| `check.part2.trees.range` | 54.9 to 58.5% | Crashes from March 2026 to May 2026, boosted trees: 95% range |
| `check.part2.trees.companies` | 42,725 | Crashes from March 2026 to May 2026, boosted trees: companies on the list |
| `check.part2.trees.any` | 15.2% | Crashes from March 2026 to May 2026, boosted trees: companies on the list with a later crash |
| `check.part2.trees.none_round` | 85% | Crashes from March 2026 to May 2026, boosted trees: companies on the list with none, rounded |
| `check.part2.trees.rate` | 0.96 | Crashes from March 2026 to May 2026, boosted trees: later crash records per 100 trucks on the list |
| `check.part2.trees.lead` | 16.2 | Crashes from March 2026 to May 2026, boosted trees: lead over the government's score, in points |
| `check.part2.trees.lead_range` | 14.4 to 17.7 | Crashes from March 2026 to May 2026, boosted trees: 95% range of the lead |
| `check.part2.name` | March 2026 to May 2026 | The months in this part |
| `check.part3.companies` | 266,348 | Crashes from June 2026 to September 2026: companies |
| `check.part3.trucks` | 4,719,961 | Crashes from June 2026 to September 2026: trucks |
| `check.part3.crashes` | 30,249 | Crashes from June 2026 to September 2026: later crash records |
| `check.part3.chance` | 27.0% | Crashes from June 2026 to September 2026: share a random list with the same trucks would have |
| `check.part3.chance_round` | 27% | Crashes from June 2026 to September 2026: the same, rounded |
| `check.part3.picked_part` | 30% | Crashes from June 2026 to September 2026: part of all trucks or miles on each list |
| `check.part3.current.share` | 39.0% | Crashes from June 2026 to September 2026, the government's score: share of later crashes |
| `check.part3.current.round` | 39% | Crashes from June 2026 to September 2026, the government's score: the same, rounded |
| `check.part3.current.range` | 37.0 to 41.1% | Crashes from June 2026 to September 2026, the government's score: 95% range |
| `check.part3.current.companies` | 42,522 | Crashes from June 2026 to September 2026, the government's score: companies on the list |
| `check.part3.current.any` | 13.9% | Crashes from June 2026 to September 2026, the government's score: companies on the list with a later crash |
| `check.part3.current.none_round` | 86% | Crashes from June 2026 to September 2026, the government's score: companies on the list with none, rounded |
| `check.part3.current.rate` | 0.84 | Crashes from June 2026 to September 2026, the government's score: later crash records per 100 trucks on the list |
| `check.part3.approved.share` | 39.6% | Crashes from June 2026 to September 2026, the approved version: share of later crashes |
| `check.part3.approved.round` | 40% | Crashes from June 2026 to September 2026, the approved version: the same, rounded |
| `check.part3.approved.range` | 37.0 to 41.7% | Crashes from June 2026 to September 2026, the approved version: 95% range |
| `check.part3.approved.companies` | 42,559 | Crashes from June 2026 to September 2026, the approved version: companies on the list |
| `check.part3.approved.any` | 13.9% | Crashes from June 2026 to September 2026, the approved version: companies on the list with a later crash |
| `check.part3.approved.none_round` | 86% | Crashes from June 2026 to September 2026, the approved version: companies on the list with none, rounded |
| `check.part3.approved.rate` | 0.86 | Crashes from June 2026 to September 2026, the approved version: later crash records per 100 trucks on the list |
| `check.part3.approved.lead` | 0.6 | Crashes from June 2026 to September 2026, the approved version: lead over the government's score, in points |
| `check.part3.approved.lead_range` | -1.4 to 2.2 | Crashes from June 2026 to September 2026, the approved version: 95% range of the lead |
| `check.part3.simple.share` | 51.1% | Crashes from June 2026 to September 2026, the simple rule: share of later crashes |
| `check.part3.simple.round` | 51% | Crashes from June 2026 to September 2026, the simple rule: the same, rounded |
| `check.part3.simple.range` | 48.9 to 52.6% | Crashes from June 2026 to September 2026, the simple rule: 95% range |
| `check.part3.simple.companies` | 42,584 | Crashes from June 2026 to September 2026, the simple rule: companies on the list |
| `check.part3.simple.any` | 15.9% | Crashes from June 2026 to September 2026, the simple rule: companies on the list with a later crash |
| `check.part3.simple.none_round` | 84% | Crashes from June 2026 to September 2026, the simple rule: companies on the list with none, rounded |
| `check.part3.simple.rate` | 1.10 | Crashes from June 2026 to September 2026, the simple rule: later crash records per 100 trucks on the list |
| `check.part3.simple.lead` | 12.0 | Crashes from June 2026 to September 2026, the simple rule: lead over the government's score, in points |
| `check.part3.simple.lead_range` | 10.1 to 13.6 | Crashes from June 2026 to September 2026, the simple rule: 95% range of the lead |
| `check.part3.glm.share` | 53.2% | Crashes from June 2026 to September 2026, the GLM: share of later crashes |
| `check.part3.glm.round` | 53% | Crashes from June 2026 to September 2026, the GLM: the same, rounded |
| `check.part3.glm.range` | 50.9 to 54.6% | Crashes from June 2026 to September 2026, the GLM: 95% range |
| `check.part3.glm.companies` | 42,734 | Crashes from June 2026 to September 2026, the GLM: companies on the list |
| `check.part3.glm.any` | 17.0% | Crashes from June 2026 to September 2026, the GLM: companies on the list with a later crash |
| `check.part3.glm.none_round` | 83% | Crashes from June 2026 to September 2026, the GLM: companies on the list with none, rounded |
| `check.part3.glm.rate` | 1.15 | Crashes from June 2026 to September 2026, the GLM: later crash records per 100 trucks on the list |
| `check.part3.glm.lead` | 14.1 | Crashes from June 2026 to September 2026, the GLM: lead over the government's score, in points |
| `check.part3.glm.lead_range` | 12.2 to 15.6 | Crashes from June 2026 to September 2026, the GLM: 95% range of the lead |
| `check.part3.trees.share` | 54.5% | Crashes from June 2026 to September 2026, boosted trees: share of later crashes |
| `check.part3.trees.round` | 54% | Crashes from June 2026 to September 2026, boosted trees: the same, rounded |
| `check.part3.trees.range` | 52.4 to 56.0% | Crashes from June 2026 to September 2026, boosted trees: 95% range |
| `check.part3.trees.companies` | 42,725 | Crashes from June 2026 to September 2026, boosted trees: companies on the list |
| `check.part3.trees.any` | 17.6% | Crashes from June 2026 to September 2026, boosted trees: companies on the list with a later crash |
| `check.part3.trees.none_round` | 82% | Crashes from June 2026 to September 2026, boosted trees: companies on the list with none, rounded |
| `check.part3.trees.rate` | 1.18 | Crashes from June 2026 to September 2026, boosted trees: later crash records per 100 trucks on the list |
| `check.part3.trees.lead` | 15.4 | Crashes from June 2026 to September 2026, boosted trees: lead over the government's score, in points |
| `check.part3.trees.lead_range` | 13.5 to 17.0 | Crashes from June 2026 to September 2026, boosted trees: 95% range of the lead |
| `check.part3.name` | June 2026 to September 2026 | The months in this part |
| `check.put_back.added_companies` | 4,094 | Check 5: companies put back |
| `check.put_back.added_inspections` | 153,105 | Check 5: inspections put back |
| `check.put_back.added_in_test` | 2,602 | Check 5: put back and in the test |
| `check.put_back.added_in_the_public_company_file` | 3,387 | Check 5: put back that have closed |
| `check.put_back.added_crashes` | 2,180 | Check 5: later crash records at those in the test |
| `check.put_back.held_back` | 707 | Check 5: put back and missing from the public company file too |
| `check.count` | 22 | Checks that repeat the main comparison |
| `check.ahead_in` | 21 | Checks where boosted trees lead and the range stays above zero |
| `check.smallest_lead` | 7.4 | The smallest lead of boosted trees among those, in points |
| `check.behind` | 2.6 | Same miles, main test's order: how far boosted trees trail, in points |
| `check.behind_range` | 1.9 to 3.4 | 95% range |
| `check.ahead.inspections` | 3,151,769 | Look-ahead test: inspections scrambled |
| `check.ahead.crashes` | 158,163 | Look-ahead test: crash records scrambled |
| `check.ahead.fleets` | 534,413 | Look-ahead test: later fleet sizes scrambled, for the companies in check 1 |
| `check.ahead.moved` | 0 | Look-ahead test: forecasts or scores that moved |
| `check.ahead.past` | 206,657 | Forecasts that moved when the six months before the date were scrambled too |
| `check.ahead.past_of` | 206,657 | Companies forecast both times in that version |

## category

The current score, one category at a time.

| Name | Shown as | What it is |
|---|---|---|
| `category.everyone` | 1.67 | Later crash records per 100 trucks, everyone in the main test |
| `category.unsafe_driving.companies` | 12,213 | Flagged in unsafe driving: companies |
| `category.unsafe_driving.rate` | 4.13 | Later crash records per 100 trucks |
| `category.unsafe_driving.times` | 2.36 | Crash rate over that of companies the same size |
| `category.unsafe_driving.times_range` | 2.21 to 2.51 | 95% range |
| `category.unsafe_driving.any` | 27% | Companies with a later crash |
| `category.crash.companies` | 6,141 | Flagged in crash: companies |
| `category.crash.rate` | 3.12 | Later crash records per 100 trucks |
| `category.crash.times` | 2.21 | Crash rate over that of companies the same size |
| `category.crash.times_range` | 1.97 to 2.43 | 95% range |
| `category.crash.any` | 38% | Companies with a later crash |
| `category.hours_of_service.companies` | 18,294 | Flagged in hours of service: companies |
| `category.hours_of_service.rate` | 2.92 | Later crash records per 100 trucks |
| `category.hours_of_service.times` | 1.78 | Crash rate over that of companies the same size |
| `category.hours_of_service.times_range` | 1.64 to 1.90 | 95% range |
| `category.hours_of_service.any` | 28% | Companies with a later crash |
| `category.vehicle_maintenance.companies` | 15,687 | Flagged in vehicle maintenance: companies |
| `category.vehicle_maintenance.rate` | 2.48 | Later crash records per 100 trucks |
| `category.vehicle_maintenance.times` | 1.47 | Crash rate over that of companies the same size |
| `category.vehicle_maintenance.times_range` | 1.39 to 1.55 | 95% range |
| `category.vehicle_maintenance.any` | 26% | Companies with a later crash |
| `category.controlled_substances.companies` | 1,026 | Flagged in controlled substances: companies |
| `category.controlled_substances.rate` | 1.71 | Later crash records per 100 trucks |
| `category.controlled_substances.times` | 0.67 | Crash rate over that of companies the same size |
| `category.controlled_substances.times_range` | 0.52 to 0.83 | 95% range |
| `category.controlled_substances.any` | 7% | Companies with a later crash |
| `category.driver_fitness.companies` | 3,807 | Flagged in driver fitness: companies |
| `category.driver_fitness.rate` | 1.00 | Later crash records per 100 trucks |
| `category.driver_fitness.times` | 0.80 | Crash rate over that of companies the same size |
| `category.driver_fitness.times_range` | 0.69 to 0.93 | 95% range |
| `category.driver_fitness.any` | 29% | Companies with a later crash |
| `category.hazardous_materials.companies` | 480 | Flagged in hazardous materials: companies |
| `category.hazardous_materials.rate` | 2.08 | Later crash records per 100 trucks |
| `category.hazardous_materials.times` | 1.85 | Crash rate over that of companies the same size |
| `category.hazardous_materials.times_range` | 1.44 to 2.22 | 95% range |
| `category.hazardous_materials.any` | 46% | Companies with a later crash |
| `category.any.companies` | 42,522 | Flagged in any: companies |
| `category.any.rate` | 2.27 | Later crash records per 100 trucks |
| `category.any.times` | 1.50 | Crash rate over that of companies the same size |
| `category.any.times_range` | 1.42 to 1.56 | 95% range |
| `category.any.any` | 26% | Companies with a later crash |
| `category.unsafe_driving.times_filed` | 2.02 | The same for unsafe driving, fleet size filed before the date |
| `category.crash.times_filed` | 2.33 | The same for crash, fleet size filed before the date |
| `category.hours_of_service.times_filed` | 1.78 | The same for hours of service, fleet size filed before the date |
| `category.vehicle_maintenance.times_filed` | 1.34 | The same for vehicle maintenance, fleet size filed before the date |
| `category.controlled_substances.times_filed` | 0.78 | The same for controlled substances, fleet size filed before the date |
| `category.driver_fitness.times_filed` | 0.94 | The same for driver fitness, fleet size filed before the date |
| `category.hazardous_materials.times_filed` | 2.24 | The same for hazardous materials, fleet size filed before the date |
| `category.any.times_filed` | 1.59 | The same for any, fleet size filed before the date |
| `category.fitness.one.companies` | 328 | Flagged for Driver Fitness, 1 truck: companies |
| `category.fitness.one.times` | 2.16 | Flagged for Driver Fitness, 1 truck: crash rate over everyone that size |
| `category.fitness.s2.companies` | 803 | Flagged for Driver Fitness, 2 to 4 trucks: companies |
| `category.fitness.s2.times` | 0.99 | Flagged for Driver Fitness, 2 to 4 trucks: crash rate over everyone that size |
| `category.fitness.s5.companies` | 1,293 | Flagged for Driver Fitness, 5 to 19 trucks: companies |
| `category.fitness.s5.times` | 0.93 | Flagged for Driver Fitness, 5 to 19 trucks: crash rate over everyone that size |
| `category.fitness.s20.companies` | 922 | Flagged for Driver Fitness, 20 to 99 trucks: companies |
| `category.fitness.s20.times` | 1.22 | Flagged for Driver Fitness, 20 to 99 trucks: crash rate over everyone that size |
| `category.fitness.s100.companies` | 392 | Flagged for Driver Fitness, 100 to 999 trucks: companies |
| `category.fitness.s100.times` | 1.03 | Flagged for Driver Fitness, 100 to 999 trucks: crash rate over everyone that size |
| `category.fitness.s1000.companies` | 69 | Flagged for Driver Fitness, 1,000 or more trucks: companies |
| `category.fitness.s1000.times` | 0.49 | Flagged for Driver Fitness, 1,000 or more trucks: crash rate over everyone that size |
| `category.approved.companies` | 43,406 | Flagged by the approved version: companies |
| `category.approved.both` | 88% | Of those, also flagged by the current one |
| `category.approved.share` | 39.3% | Share of later crashes at its own flagged list, at its own size |
| `category.approved.rate` | 2.36 | Later crash records per 100 trucks on that list |
| `category.approved.trucks` | 1,310,543 | Trucks on that list |

## wrong

Companies picked that had no crash afterward.

| Name | Shown as | What it is |
|---|---|---|
| `wrong.current.all` | 74% | Companies picked by the government's score with no crash afterward |
| `wrong.current.one_picks` | 18% | Picks that are one-truck companies |
| `wrong.current.one_wrong` | 22% | Picks with no crash that are one-truck companies |
| `wrong.current.one` | 93% | The same among companies with 1 truck |
| `wrong.current.s2` | 88% | The same among companies with 2 to 4 trucks |
| `wrong.current.s5` | 73% | The same among companies with 5 to 19 trucks |
| `wrong.current.s20` | 43% | The same among companies with 20 to 99 trucks |
| `wrong.current.s100` | 16% | The same among companies with 100 to 999 trucks |
| `wrong.current.s1000` | 4% | The same among companies with 1,000 or more trucks |
| `wrong.approved.all` | 74% | Companies picked by the approved version with no crash afterward |
| `wrong.approved.one_picks` | 18% | Picks that are one-truck companies |
| `wrong.approved.one_wrong` | 22% | Picks with no crash that are one-truck companies |
| `wrong.approved.one` | 93% | The same among companies with 1 truck |
| `wrong.approved.s2` | 88% | The same among companies with 2 to 4 trucks |
| `wrong.approved.s5` | 73% | The same among companies with 5 to 19 trucks |
| `wrong.approved.s20` | 43% | The same among companies with 20 to 99 trucks |
| `wrong.approved.s100` | 17% | The same among companies with 100 to 999 trucks |
| `wrong.approved.s1000` | 4% | The same among companies with 1,000 or more trucks |
| `wrong.simple.all` | 71% | Companies picked by the simple rule with no crash afterward |
| `wrong.simple.one_picks` | 18% | Picks that are one-truck companies |
| `wrong.simple.one_wrong` | 23% | Picks with no crash that are one-truck companies |
| `wrong.simple.one` | 94% | The same among companies with 1 truck |
| `wrong.simple.s2` | 88% | The same among companies with 2 to 4 trucks |
| `wrong.simple.s5` | 71% | The same among companies with 5 to 19 trucks |
| `wrong.simple.s20` | 33% | The same among companies with 20 to 99 trucks |
| `wrong.simple.s100` | 4% | The same among companies with 100 to 999 trucks |
| `wrong.simple.s1000` | 0% | The same among companies with 1,000 or more trucks |
| `wrong.glm.all` | 69% | Companies picked by the GLM with no crash afterward |
| `wrong.glm.one_picks` | 17% | Picks that are one-truck companies |
| `wrong.glm.one_wrong` | 23% | Picks with no crash that are one-truck companies |
| `wrong.glm.one` | 92% | The same among companies with 1 truck |
| `wrong.glm.s2` | 86% | The same among companies with 2 to 4 trucks |
| `wrong.glm.s5` | 67% | The same among companies with 5 to 19 trucks |
| `wrong.glm.s20` | 30% | The same among companies with 20 to 99 trucks |
| `wrong.glm.s100` | 4% | The same among companies with 100 to 999 trucks |
| `wrong.glm.s1000` | 0% | The same among companies with 1,000 or more trucks |
| `wrong.trees.all` | 67% | Companies picked by boosted trees with no crash afterward |
| `wrong.trees.one_picks` | 18% | Picks that are one-truck companies |
| `wrong.trees.one_wrong` | 24% | Picks with no crash that are one-truck companies |
| `wrong.trees.one` | 91% | The same among companies with 1 truck |
| `wrong.trees.s2` | 85% | The same among companies with 2 to 4 trucks |
| `wrong.trees.s5` | 66% | The same among companies with 5 to 19 trucks |
| `wrong.trees.s20` | 29% | The same among companies with 20 to 99 trucks |
| `wrong.trees.s100` | 4% | The same among companies with 100 to 999 trucks |
| `wrong.trees.s1000` | 0% | The same among companies with 1,000 or more trucks |
| `wrong.everyone.one` | 96% | Everyone with 1 truck: no crash afterward |
| `wrong.everyone.one_companies` | 87,830 | Companies of that size |
| `wrong.everyone.s2` | 92% | Everyone with 2 to 4 trucks: no crash afterward |
| `wrong.everyone.s2_companies` | 82,002 | Companies of that size |
| `wrong.everyone.s5` | 82% | Everyone with 5 to 19 trucks: no crash afterward |
| `wrong.everyone.s5_companies` | 65,845 | Companies of that size |
| `wrong.everyone.s20` | 57% | Everyone with 20 to 99 trucks: no crash afterward |
| `wrong.everyone.s20_companies` | 24,764 | Companies of that size |
| `wrong.everyone.s100` | 27% | Everyone with 100 to 999 trucks: no crash afterward |
| `wrong.everyone.s100_companies` | 5,513 | Companies of that size |
| `wrong.everyone.s1000` | 7% | Everyone with 1,000 or more trucks: no crash afterward |
| `wrong.everyone.s1000_companies` | 394 | Companies of that size |

## miles

The same contest with miles in place of trucks.

| Name | Shown as | What it is |
|---|---|---|
| `miles.companies` | 224,996 | Companies with usable mileage |
| `miles.everyone` | 0.450 | Later crash records per million miles, everyone with usable mileage |
| `miles.current.rate` | 0.479 | The main test's list, the government's score: later crash records per million miles |
| `miles.current.range` | 0.463 to 0.498 | 95% range |
| `miles.current.per_truck` | 47,614 | The main test's list, the government's score: miles per truck a year |
| `miles.current.more` | 0% | The main test's list, the government's score: more miles per truck than the government's list |
| `miles.approved.rate` | 0.477 | The main test's list, the approved version: later crash records per million miles |
| `miles.approved.range` | 0.461 to 0.495 | 95% range |
| `miles.approved.per_truck` | 48,229 | The main test's list, the approved version: miles per truck a year |
| `miles.approved.more` | 1% | The main test's list, the approved version: more miles per truck than the government's list |
| `miles.simple.rate` | 0.454 | The main test's list, the simple rule: later crash records per million miles |
| `miles.simple.range` | 0.440 to 0.470 | 95% range |
| `miles.simple.per_truck` | 63,860 | The main test's list, the simple rule: miles per truck a year |
| `miles.simple.more` | 34% | The main test's list, the simple rule: more miles per truck than the government's list |
| `miles.glm.rate` | 0.441 | The main test's list, the GLM: later crash records per million miles |
| `miles.glm.range` | 0.428 to 0.454 | 95% range |
| `miles.glm.per_truck` | 68,648 | The main test's list, the GLM: miles per truck a year |
| `miles.glm.more` | 44% | The main test's list, the GLM: more miles per truck than the government's list |
| `miles.trees.rate` | 0.438 | The main test's list, boosted trees: later crash records per million miles |
| `miles.trees.range` | 0.425 to 0.450 | 95% range |
| `miles.trees.per_truck` | 70,944 | The main test's list, boosted trees: miles per truck a year |
| `miles.trees.more` | 49% | The main test's list, boosted trees: more miles per truck than the government's list |
| `miles.from_year` | 2023 | Usable mileage: the earliest year it can be reported for |
| `miles.least` | 1,000 | Usable mileage: fewest miles per truck |
| `miles.most` | 200,000 | Usable mileage: most miles per truck |
| `miles.no_limits.companies` | 248,965 | No limits on miles per truck: companies |
| `miles.no_limits.current.rate` | 0.362 | No limits on miles per truck, the government's score: later crash records per million miles |
| `miles.no_limits.approved.rate` | 0.408 | No limits on miles per truck, the approved version: later crash records per million miles |
| `miles.no_limits.approved.against` | -0.005 to 0.121 | No limits on miles per truck, the approved version: 95% range of the difference from the government's score |
| `miles.no_limits.simple.rate` | 0.395 | No limits on miles per truck, the simple rule: later crash records per million miles |
| `miles.no_limits.simple.against` | -0.037 to 0.115 | No limits on miles per truck, the simple rule: 95% range of the difference from the government's score |
| `miles.no_limits.glm.rate` | 0.381 | No limits on miles per truck, the GLM: later crash records per million miles |
| `miles.no_limits.glm.against` | -0.048 to 0.099 | No limits on miles per truck, the GLM: 95% range of the difference from the government's score |
| `miles.no_limits.trees.rate` | 0.363 | No limits on miles per truck, boosted trees: later crash records per million miles |
| `miles.no_limits.trees.against` | -0.066 to 0.081 | No limits on miles per truck, boosted trees: 95% range of the difference from the government's score |
| `miles.million.companies` | 944 | Companies that report more than a million miles per truck |
| `miles.million.part` | 24% | Their part of all the miles reported |
| `miles.million.speed` | 114 | Miles an hour, all year, that a million miles takes |
| `miles.part_of_lead` | 54% | How much of the trees' lead goes away among fleets that drive about the same, same companies |

## planner

The inspection planner.

| Name | Shown as | What it is |
|---|---|---|
| `planner.hours` | 137,937 | Inspector hours in the starting plan |
| `planner.states` | 51 | States with a limit, counting D.C. |
| `planner.median_hours` | 16.88 | Median hours for a full visit on site, 2008-09 field test |
| `planner.focused_hours` | 11.75 | Median hours for a focused visit on site, same test |
| `planner.off_site_hours` | 8.50 | Median hours for an investigation done off site, same test |
| `planner.done` | 10,063 | Investigations finished in fiscal 2026 |
| `planner.done_full` | 4,212 | Of those, full visits on site |
| `planner.done_focused` | 5,100 | Of those, focused visits on site |
| `planner.done_off_site` | 588 | Of those, done off site |
| `planner.best.visits` | 4,905 | The starting plan: visits |
| `planner.best.expected` | 28,210 | The starting plan: crash records expected at companies visited |
| `planner.best.crashes` | 29,872 | The starting plan: crash records that happened there |
| `planner.best.share` | 37.9% | The starting plan: the same as a share of all later crash records |
| `planner.best.against` | 0.0% | The starting plan: expected crashes against the starting plan |
| `planner.best.s1` | 1,150 | The starting plan: visits to companies with 1 to 4 trucks |
| `planner.best.s5` | 812 | The starting plan: visits to companies with 5 to 19 trucks |
| `planner.best.s20` | 1,152 | The starting plan: visits to companies with 20 to 99 trucks |
| `planner.best.s100` | 1,515 | The starting plan: visits to companies with 100 to 999 trucks |
| `planner.best.s1000` | 276 | The starting plan: visits to companies with 1,000 or more trucks |
| `planner.best.states_full` | 26 | States at their limit in the starting plan |
| `planner.list_current.visits` | 8,300 | Down the government's list: visits |
| `planner.list_current.expected` | 13,266 | Down the government's list: crash records expected at companies visited |
| `planner.list_current.crashes` | 13,956 | Down the government's list: crash records that happened there |
| `planner.list_current.share` | 17.7% | Down the government's list: the same as a share of all later crash records |
| `planner.list_current.against` | 53.0% | Down the government's list: expected crashes against the starting plan |
| `planner.list_current.s1` | 5,407 | Down the government's list: visits to companies with 1 to 4 trucks |
| `planner.list_current.s5` | 1,657 | Down the government's list: visits to companies with 5 to 19 trucks |
| `planner.list_current.s20` | 718 | Down the government's list: visits to companies with 20 to 99 trucks |
| `planner.list_current.s100` | 345 | Down the government's list: visits to companies with 100 to 999 trucks |
| `planner.list_current.s1000` | 173 | Down the government's list: visits to companies with 1,000 or more trucks |
| `planner.list_current_biggest.visits` | 5,383 | Companies the government's score flags, by trucks per hour: visits |
| `planner.list_current_biggest.expected` | 19,208 | Companies the government's score flags, by trucks per hour: crash records expected at companies visited |
| `planner.list_current_biggest.crashes` | 20,664 | Companies the government's score flags, by trucks per hour: crash records that happened there |
| `planner.list_current_biggest.share` | 26.2% | Companies the government's score flags, by trucks per hour: the same as a share of all later crash records |
| `planner.list_current_biggest.against` | 31.9% | Companies the government's score flags, by trucks per hour: expected crashes against the starting plan |
| `planner.list_current_biggest.s1` | 1,150 | Companies the government's score flags, by trucks per hour: visits to companies with 1 to 4 trucks |
| `planner.list_current_biggest.s5` | 813 | Companies the government's score flags, by trucks per hour: visits to companies with 5 to 19 trucks |
| `planner.list_current_biggest.s20` | 2,088 | Companies the government's score flags, by trucks per hour: visits to companies with 20 to 99 trucks |
| `planner.list_current_biggest.s100` | 1,159 | Companies the government's score flags, by trucks per hour: visits to companies with 100 to 999 trucks |
| `planner.list_current_biggest.s1000` | 173 | Companies the government's score flags, by trucks per hour: visits to companies with 1,000 or more trucks |
| `planner.list_biggest.visits` | 4,667 | The biggest fleets, by trucks per hour, with no score: visits |
| `planner.list_biggest.expected` | 21,223 | The biggest fleets, by trucks per hour, with no score: crash records expected at companies visited |
| `planner.list_biggest.crashes` | 22,691 | The biggest fleets, by trucks per hour, with no score: crash records that happened there |
| `planner.list_biggest.share` | 28.8% | The biggest fleets, by trucks per hour, with no score: the same as a share of all later crash records |
| `planner.list_biggest.against` | 24.8% | The biggest fleets, by trucks per hour, with no score: expected crashes against the starting plan |
| `planner.list_biggest.s1` | 1,150 | The biggest fleets, by trucks per hour, with no score: visits to companies with 1 to 4 trucks |
| `planner.list_biggest.s5` | 812 | The biggest fleets, by trucks per hour, with no score: visits to companies with 5 to 19 trucks |
| `planner.list_biggest.s20` | 692 | The biggest fleets, by trucks per hour, with no score: visits to companies with 20 to 99 trucks |
| `planner.list_biggest.s100` | 1,683 | The biggest fleets, by trucks per hour, with no score: visits to companies with 100 to 999 trucks |
| `planner.list_biggest.s1000` | 330 | The biggest fleets, by trucks per hour, with no score: visits to companies with 1,000 or more trucks |
| `planner.list_approved.visits` | 8,369 | Down the approved version's list: visits |
| `planner.list_approved.expected` | 12,371 | Down the approved version's list: crash records expected at companies visited |
| `planner.list_approved.crashes` | 12,887 | Down the approved version's list: crash records that happened there |
| `planner.list_approved.share` | 16.4% | Down the approved version's list: the same as a share of all later crash records |
| `planner.list_approved.against` | 56.1% | Down the approved version's list: expected crashes against the starting plan |
| `planner.list_approved.s1` | 5,608 | Down the approved version's list: visits to companies with 1 to 4 trucks |
| `planner.list_approved.s5` | 1,548 | Down the approved version's list: visits to companies with 5 to 19 trucks |
| `planner.list_approved.s20` | 695 | Down the approved version's list: visits to companies with 20 to 99 trucks |
| `planner.list_approved.s100` | 345 | Down the approved version's list: visits to companies with 100 to 999 trucks |
| `planner.list_approved.s1000` | 173 | Down the approved version's list: visits to companies with 1,000 or more trucks |
| `planner.list_simple.visits` | 5,040 | Down the simple rule's list, by crashes per hour: visits |
| `planner.list_simple.expected` | 26,270 | Down the simple rule's list, by crashes per hour: crash records expected at companies visited |
| `planner.list_simple.crashes` | 28,355 | Down the simple rule's list, by crashes per hour: crash records that happened there |
| `planner.list_simple.share` | 36.0% | Down the simple rule's list, by crashes per hour: the same as a share of all later crash records |
| `planner.list_simple.against` | 6.9% | Down the simple rule's list, by crashes per hour: expected crashes against the starting plan |
| `planner.list_simple.s1` | 1,150 | Down the simple rule's list, by crashes per hour: visits to companies with 1 to 4 trucks |
| `planner.list_simple.s5` | 813 | Down the simple rule's list, by crashes per hour: visits to companies with 5 to 19 trucks |
| `planner.list_simple.s20` | 1,428 | Down the simple rule's list, by crashes per hour: visits to companies with 20 to 99 trucks |
| `planner.list_simple.s100` | 1,397 | Down the simple rule's list, by crashes per hour: visits to companies with 100 to 999 trucks |
| `planner.list_simple.s1000` | 252 | Down the simple rule's list, by crashes per hour: visits to companies with 1,000 or more trucks |
| `planner.list_trees_rate.visits` | 8,783 | Down the model's list, by crashes per truck: visits |
| `planner.list_trees_rate.expected` | 16,729 | Down the model's list, by crashes per truck: crash records expected at companies visited |
| `planner.list_trees_rate.crashes` | 17,471 | Down the model's list, by crashes per truck: crash records that happened there |
| `planner.list_trees_rate.share` | 22.2% | Down the model's list, by crashes per truck: the same as a share of all later crash records |
| `planner.list_trees_rate.against` | 40.7% | Down the model's list, by crashes per truck: expected crashes against the starting plan |
| `planner.list_trees_rate.s1` | 6,849 | Down the model's list, by crashes per truck: visits to companies with 1 to 4 trucks |
| `planner.list_trees_rate.s5` | 841 | Down the model's list, by crashes per truck: visits to companies with 5 to 19 trucks |
| `planner.list_trees_rate.s20` | 575 | Down the model's list, by crashes per truck: visits to companies with 20 to 99 trucks |
| `planner.list_trees_rate.s100` | 345 | Down the model's list, by crashes per truck: visits to companies with 100 to 999 trucks |
| `planner.list_trees_rate.s1000` | 173 | Down the model's list, by crashes per truck: visits to companies with 1,000 or more trucks |
| `planner.list_trees_total.visits` | 4,766 | Down the model's list, by crashes per company: visits |
| `planner.list_trees_total.expected` | 27,409 | Down the model's list, by crashes per company: crash records expected at companies visited |
| `planner.list_trees_total.crashes` | 28,918 | Down the model's list, by crashes per company: crash records that happened there |
| `planner.list_trees_total.share` | 36.7% | Down the model's list, by crashes per company: the same as a share of all later crash records |
| `planner.list_trees_total.against` | 2.8% | Down the model's list, by crashes per company: expected crashes against the starting plan |
| `planner.list_trees_total.s1` | 1,151 | Down the model's list, by crashes per company: visits to companies with 1 to 4 trucks |
| `planner.list_trees_total.s5` | 812 | Down the model's list, by crashes per company: visits to companies with 5 to 19 trucks |
| `planner.list_trees_total.s20` | 870 | Down the model's list, by crashes per company: visits to companies with 20 to 99 trucks |
| `planner.list_trees_total.s100` | 1,630 | Down the model's list, by crashes per company: visits to companies with 100 to 999 trucks |
| `planner.list_trees_total.s1000` | 303 | Down the model's list, by crashes per company: visits to companies with 1,000 or more trucks |
| `planner.list_trees_per_hour.visits` | 5,019 | Down the model's list, by crashes per hour: visits |
| `planner.list_trees_per_hour.expected` | 27,659 | Down the model's list, by crashes per hour: crash records expected at companies visited |
| `planner.list_trees_per_hour.crashes` | 29,381 | Down the model's list, by crashes per hour: crash records that happened there |
| `planner.list_trees_per_hour.share` | 37.3% | Down the model's list, by crashes per hour: the same as a share of all later crash records |
| `planner.list_trees_per_hour.against` | 2.0% | Down the model's list, by crashes per hour: expected crashes against the starting plan |
| `planner.list_trees_per_hour.s1` | 1,151 | Down the model's list, by crashes per hour: visits to companies with 1 to 4 trucks |
| `planner.list_trees_per_hour.s5` | 812 | Down the model's list, by crashes per hour: visits to companies with 5 to 19 trucks |
| `planner.list_trees_per_hour.s20` | 1,380 | Down the model's list, by crashes per hour: visits to companies with 20 to 99 trucks |
| `planner.list_trees_per_hour.s100` | 1,422 | Down the model's list, by crashes per hour: visits to companies with 100 to 999 trucks |
| `planner.list_trees_per_hour.s1000` | 254 | Down the model's list, by crashes per hour: visits to companies with 1,000 or more trucks |
| `planner.without_states.visits` | 4,878 | With no state limits: visits |
| `planner.without_states.expected` | 29,540 | With no state limits: crash records expected at companies visited |
| `planner.without_states.crashes` | 31,459 | With no state limits: crash records that happened there |
| `planner.without_states.share` | 40.0% | With no state limits: the same as a share of all later crash records |
| `planner.without_states.against` | 4.7% | With no state limits: expected crashes against the starting plan |
| `planner.without_states.s1` | 1,150 | With no state limits: visits to companies with 1 to 4 trucks |
| `planner.without_states.s5` | 812 | With no state limits: visits to companies with 5 to 19 trucks |
| `planner.without_states.s20` | 1,058 | With no state limits: visits to companies with 20 to 99 trucks |
| `planner.without_states.s100` | 1,593 | With no state limits: visits to companies with 100 to 999 trucks |
| `planner.without_states.s1000` | 265 | With no state limits: visits to companies with 1,000 or more trucks |
| `planner.without_floor.visits` | 4,090 | With no fleet-size floor: visits |
| `planner.without_floor.expected` | 28,740 | With no fleet-size floor: crash records expected at companies visited |
| `planner.without_floor.crashes` | 30,579 | With no fleet-size floor: crash records that happened there |
| `planner.without_floor.share` | 38.8% | With no fleet-size floor: the same as a share of all later crash records |
| `planner.without_floor.against` | 1.9% | With no fleet-size floor: expected crashes against the starting plan |
| `planner.without_floor.s1` | 165 | With no fleet-size floor: visits to companies with 1 to 4 trucks |
| `planner.without_floor.s5` | 211 | With no fleet-size floor: visits to companies with 5 to 19 trucks |
| `planner.without_floor.s20` | 1,727 | With no fleet-size floor: visits to companies with 20 to 99 trucks |
| `planner.without_floor.s100` | 1,701 | With no fleet-size floor: visits to companies with 100 to 999 trucks |
| `planner.without_floor.s1000` | 286 | With no fleet-size floor: visits to companies with 1,000 or more trucks |
| `planner.without_either.visits` | 3,950 | With neither limit: visits |
| `planner.without_either.expected` | 30,463 | With neither limit: crash records expected at companies visited |
| `planner.without_either.crashes` | 32,801 | With neither limit: crash records that happened there |
| `planner.without_either.share` | 41.7% | With neither limit: the same as a share of all later crash records |
| `planner.without_either.against` | 8.0% | With neither limit: expected crashes against the starting plan |
| `planner.without_either.s1` | 148 | With neither limit: visits to companies with 1 to 4 trucks |
| `planner.without_either.s5` | 96 | With neither limit: visits to companies with 5 to 19 trucks |
| `planner.without_either.s20` | 1,565 | With neither limit: visits to companies with 20 to 99 trucks |
| `planner.without_either.s100` | 1,858 | With neither limit: visits to companies with 100 to 999 trucks |
| `planner.without_either.s1000` | 283 | With neither limit: visits to companies with 1,000 or more trucks |
| `planner.grid0.crashes` | 26,461 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid0.share` | 33.6% | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid0.visits` | 2,981 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: visits |
| `planner.grid0.s1` | 115 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid0.s5` | 169 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid0.s20` | 1,162 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid0.s100` | 1,290 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid0.s1000` | 245 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid1.crashes` | 25,969 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid1.share` | 33.0% | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid1.visits` | 3,607 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: visits |
| `planner.grid1.s1` | 863 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid1.s5` | 609 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid1.s20` | 760 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid1.s100` | 1,140 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid1.s1000` | 235 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid2.crashes` | 25,347 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid2.share` | 32.2% | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid2.visits` | 4,049 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: visits |
| `planner.grid2.s1` | 1,294 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid2.s5` | 913 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid2.s20` | 647 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid2.s100` | 970 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid2.s1000` | 225 | Visit time grows with fleet size, 75% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid3.crashes` | 27,535 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid3.share` | 35.0% | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid3.visits` | 2,877 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: visits |
| `planner.grid3.s1` | 107 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid3.s5` | 90 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid3.s20` | 1,056 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid3.s100` | 1,366 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid3.s1000` | 258 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid4.crashes` | 26,730 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid4.share` | 34.0% | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid4.visits` | 3,554 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: visits |
| `planner.grid4.s1` | 863 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid4.s5` | 609 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid4.s20` | 654 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid4.s100` | 1,180 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid4.s1000` | 248 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid5.crashes` | 26,000 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid5.share` | 33.0% | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid5.visits` | 4,044 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: visits |
| `planner.grid5.s1` | 1,294 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid5.s5` | 913 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid5.s20` | 648 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid5.s100` | 957 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid5.s1000` | 232 | Visit time grows with fleet size, 75% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid6.crashes` | 29,507 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid6.share` | 37.5% | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid6.visits` | 2,789 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: visits |
| `planner.grid6.s1` | 104 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid6.s5` | 50 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid6.s20` | 901 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid6.s100` | 1,475 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid6.s1000` | 259 | Visit time grows with fleet size, 75% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid7.crashes` | 28,162 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid7.share` | 35.8% | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid7.visits` | 3,536 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: visits |
| `planner.grid7.s1` | 863 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid7.s5` | 609 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid7.s20` | 594 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid7.s100` | 1,228 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid7.s1000` | 242 | Visit time grows with fleet size, 75% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid8.crashes` | 27,161 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid8.share` | 34.5% | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid8.visits` | 4,045 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: visits |
| `planner.grid8.s1` | 1,294 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid8.s5` | 913 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid8.s20` | 648 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid8.s100` | 959 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid8.s1000` | 231 | Visit time grows with fleet size, 75% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid9.crashes` | 29,492 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid9.share` | 37.5% | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid9.visits` | 4,241 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: visits |
| `planner.grid9.s1` | 188 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid9.s5` | 354 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid9.s20` | 1,828 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid9.s100` | 1,600 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid9.s1000` | 271 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid10.crashes` | 29,137 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid10.share` | 37.0% | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid10.visits` | 4,962 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: visits |
| `planner.grid10.s1` | 1,150 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid10.s5` | 812 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid10.s20` | 1,275 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid10.s100` | 1,459 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid10.s1000` | 266 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid11.crashes` | 28,548 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid11.share` | 36.3% | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid11.visits` | 5,469 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: visits |
| `planner.grid11.s1` | 1,725 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid11.s5` | 1,218 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid11.s20` | 930 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid11.s100` | 1,339 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid11.s1000` | 257 | Visit time grows with fleet size, 100% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid12.crashes` | 30,579 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid12.share` | 38.8% | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid12.visits` | 4,090 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: visits |
| `planner.grid12.s1` | 165 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid12.s5` | 211 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid12.s20` | 1,727 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid12.s100` | 1,701 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid12.s1000` | 286 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid13.crashes` | 29,872 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid13.share` | 37.9% | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid13.visits` | 4,905 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: visits |
| `planner.grid13.s1` | 1,150 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid13.s5` | 812 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid13.s20` | 1,152 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid13.s100` | 1,515 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid13.s1000` | 276 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid14.crashes` | 29,224 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid14.share` | 37.1% | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid14.visits` | 5,441 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: visits |
| `planner.grid14.s1` | 1,725 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid14.s5` | 1,219 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid14.s20` | 863 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid14.s100` | 1,373 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid14.s1000` | 261 | Visit time grows with fleet size, 100% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid15.crashes` | 32,801 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid15.share` | 41.7% | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid15.visits` | 3,950 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: visits |
| `planner.grid15.s1` | 148 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid15.s5` | 96 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid15.s20` | 1,565 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid15.s100` | 1,858 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid15.s1000` | 283 | Visit time grows with fleet size, 100% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid16.crashes` | 31,459 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid16.share` | 40.0% | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid16.visits` | 4,878 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: visits |
| `planner.grid16.s1` | 1,150 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid16.s5` | 812 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid16.s20` | 1,058 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid16.s100` | 1,593 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid16.s1000` | 265 | Visit time grows with fleet size, 100% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid17.crashes` | 30,445 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid17.share` | 38.7% | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid17.visits` | 5,446 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: visits |
| `planner.grid17.s1` | 1,725 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid17.s5` | 1,218 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid17.s20` | 863 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid17.s100` | 1,385 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid17.s1000` | 255 | Visit time grows with fleet size, 100% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid18.crashes` | 31,917 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid18.share` | 40.5% | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid18.visits` | 5,569 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: visits |
| `planner.grid18.s1` | 283 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid18.s5` | 661 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid18.s20` | 2,433 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid18.s100` | 1,902 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid18.s1000` | 290 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid19.crashes` | 31,544 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid19.share` | 40.1% | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid19.visits` | 6,375 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: visits |
| `planner.grid19.s1` | 1,437 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid19.s5` | 1,015 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid19.s20` | 1,900 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid19.s100` | 1,740 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid19.s1000` | 283 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid20.crashes` | 31,100 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid20.share` | 39.5% | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid20.visits` | 6,977 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: visits |
| `planner.grid20.s1` | 2,157 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid20.s5` | 1,522 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid20.s20` | 1,406 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid20.s100` | 1,613 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid20.s1000` | 279 | Visit time grows with fleet size, 125% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid21.crashes` | 33,022 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid21.share` | 41.9% | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid21.visits` | 5,402 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: visits |
| `planner.grid21.s1` | 246 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid21.s5` | 421 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid21.s20` | 2,433 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid21.s100` | 2,006 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid21.s1000` | 296 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid22.crashes` | 32,479 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid22.share` | 41.3% | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid22.visits` | 6,312 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: visits |
| `planner.grid22.s1` | 1,437 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid22.s5` | 1,015 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid22.s20` | 1,755 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid22.s100` | 1,815 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid22.s1000` | 290 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid23.crashes` | 31,835 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid23.share` | 40.4% | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid23.visits` | 6,946 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: visits |
| `planner.grid23.s1` | 2,156 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid23.s5` | 1,522 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid23.s20` | 1,333 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid23.s100` | 1,653 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid23.s1000` | 282 | Visit time grows with fleet size, 125% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid24.crashes` | 35,495 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid24.share` | 45.1% | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid24.visits` | 5,169 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: visits |
| `planner.grid24.s1` | 189 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid24.s5` | 170 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid24.s20` | 2,332 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid24.s100` | 2,174 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid24.s1000` | 304 | Visit time grows with fleet size, 125% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid25.crashes` | 34,267 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid25.share` | 43.5% | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid25.visits` | 6,267 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: visits |
| `planner.grid25.s1` | 1,437 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid25.s5` | 1,015 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid25.s20` | 1,635 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid25.s100` | 1,893 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid25.s1000` | 287 | Visit time grows with fleet size, 125% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid26.crashes` | 33,269 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid26.share` | 42.3% | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid26.visits` | 6,926 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: visits |
| `planner.grid26.s1` | 2,156 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid26.s5` | 1,522 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid26.s20` | 1,263 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid26.s100` | 1,711 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid26.s1000` | 274 | Visit time grows with fleet size, 125% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid27.crashes` | 34,755 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid27.share` | 44.1% | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid27.visits` | 6,099 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: visits |
| `planner.grid27.s1` | 61 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid27.s5` | 230 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid27.s20` | 2,611 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid27.s100` | 2,830 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid27.s1000` | 367 | Visit time the same for everyone, 75% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid28.crashes` | 34,246 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid28.share` | 43.5% | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid28.visits` | 6,099 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: visits |
| `planner.grid28.s1` | 613 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid28.s5` | 613 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid28.s20` | 1,840 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid28.s100` | 2,669 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid28.s1000` | 364 | Visit time the same for everyone, 75% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid29.crashes` | 33,683 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid29.share` | 42.8% | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid29.visits` | 6,099 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: visits |
| `planner.grid29.s1` | 920 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid29.s5` | 920 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid29.s20` | 1,389 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid29.s100` | 2,509 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid29.s1000` | 361 | Visit time the same for everyone, 75% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid30.crashes` | 35,784 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid30.share` | 45.5% | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid30.visits` | 6,128 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: visits |
| `planner.grid30.s1` | 59 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid30.s5` | 115 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid30.s20` | 2,598 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid30.s100` | 2,982 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid30.s1000` | 374 | Visit time the same for everyone, 75% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid31.crashes` | 35,026 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid31.share` | 44.5% | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid31.visits` | 6,128 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: visits |
| `planner.grid31.s1` | 613 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid31.s5` | 613 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid31.s20` | 1,776 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid31.s100` | 2,756 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid31.s1000` | 370 | Visit time the same for everyone, 75% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid32.crashes` | 34,312 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid32.share` | 43.6% | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid32.visits` | 6,128 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: visits |
| `planner.grid32.s1` | 920 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid32.s5` | 920 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid32.s20` | 1,342 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid32.s100` | 2,581 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid32.s1000` | 365 | Visit time the same for everyone, 75% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid33.crashes` | 37,885 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid33.share` | 48.1% | Visit time the same for everyone, 75% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid33.visits` | 6,128 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: visits |
| `planner.grid33.s1` | 63 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid33.s5` | 57 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid33.s20` | 2,498 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid33.s100` | 3,136 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid33.s1000` | 374 | Visit time the same for everyone, 75% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid34.crashes` | 36,587 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid34.share` | 46.5% | Visit time the same for everyone, 75% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid34.visits` | 6,128 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: visits |
| `planner.grid34.s1` | 613 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid34.s5` | 613 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid34.s20` | 1,703 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid34.s100` | 2,831 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid34.s1000` | 368 | Visit time the same for everyone, 75% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid35.crashes` | 35,666 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid35.share` | 45.3% | Visit time the same for everyone, 75% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid35.visits` | 6,128 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: visits |
| `planner.grid35.s1` | 920 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid35.s5` | 920 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid35.s20` | 1,297 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid35.s100` | 2,628 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid35.s1000` | 363 | Visit time the same for everyone, 75% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid36.crashes` | 37,721 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid36.share` | 47.9% | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid36.visits` | 8,145 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: visits |
| `planner.grid36.s1` | 103 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid36.s5` | 585 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid36.s20` | 3,845 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid36.s100` | 3,237 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid36.s1000` | 375 | Visit time the same for everyone, 100% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid37.crashes` | 37,273 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid37.share` | 47.3% | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid37.visits` | 8,145 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: visits |
| `planner.grid37.s1` | 818 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid37.s5` | 818 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid37.s20` | 3,030 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid37.s100` | 3,105 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid37.s1000` | 374 | Visit time the same for everyone, 100% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid38.crashes` | 36,689 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid38.share` | 46.6% | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid38.visits` | 8,145 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: visits |
| `planner.grid38.s1` | 1,226 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid38.s5` | 1,226 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid38.s20` | 2,372 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid38.s100` | 2,948 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid38.s1000` | 373 | Visit time the same for everyone, 100% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid39.crashes` | 38,792 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid39.share` | 49.3% | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid39.visits` | 8,171 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: visits |
| `planner.grid39.s1` | 93 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid39.s5` | 308 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid39.s20` | 4,001 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid39.s100` | 3,389 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid39.s1000` | 380 | Visit time the same for everyone, 100% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid40.crashes` | 38,019 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid40.share` | 48.3% | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid40.visits` | 8,171 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: visits |
| `planner.grid40.s1` | 818 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid40.s5` | 818 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid40.s20` | 2,986 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid40.s100` | 3,172 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid40.s1000` | 377 | Visit time the same for everyone, 100% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid41.crashes` | 37,392 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid41.share` | 47.5% | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid41.visits` | 8,171 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: visits |
| `planner.grid41.s1` | 1,226 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid41.s5` | 1,226 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid41.s20` | 2,336 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid41.s100` | 3,008 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid41.s1000` | 375 | Visit time the same for everyone, 100% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid42.crashes` | 40,967 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid42.share` | 52.0% | Visit time the same for everyone, 100% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid42.visits` | 8,171 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: visits |
| `planner.grid42.s1` | 95 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid42.s5` | 134 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid42.s20` | 4,030 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid42.s100` | 3,531 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid42.s1000` | 381 | Visit time the same for everyone, 100% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid43.crashes` | 39,753 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid43.share` | 50.5% | Visit time the same for everyone, 100% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid43.visits` | 8,171 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: visits |
| `planner.grid43.s1` | 818 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid43.s5` | 818 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid43.s20` | 2,883 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid43.s100` | 3,273 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid43.s1000` | 379 | Visit time the same for everyone, 100% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid44.crashes` | 38,774 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid44.share` | 49.3% | Visit time the same for everyone, 100% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid44.visits` | 8,171 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: visits |
| `planner.grid44.s1` | 1,226 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid44.s5` | 1,226 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid44.s20` | 2,287 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid44.s100` | 3,059 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid44.s1000` | 373 | Visit time the same for everyone, 100% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid45.crashes` | 40,096 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid45.share` | 50.9% | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid45.visits` | 10,190 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: visits |
| `planner.grid45.s1` | 174 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid45.s5` | 1,052 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid45.s20` | 5,051 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid45.s100` | 3,532 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid45.s1000` | 381 | Visit time the same for everyone, 125% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid46.crashes` | 39,775 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid46.share` | 50.5% | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid46.visits` | 10,190 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: visits |
| `planner.grid46.s1` | 1,022 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid46.s5` | 1,022 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid46.s20` | 4,327 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid46.s100` | 3,440 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid46.s1000` | 379 | Visit time the same for everyone, 125% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid47.crashes` | 39,214 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid47.share` | 49.8% | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid47.visits` | 10,190 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: visits |
| `planner.grid47.s1` | 1,533 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid47.s5` | 1,533 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid47.s20` | 3,462 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid47.s100` | 3,285 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid47.s1000` | 377 | Visit time the same for everyone, 125% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid48.crashes` | 41,187 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid48.share` | 52.3% | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid48.visits` | 10,214 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: visits |
| `planner.grid48.s1` | 144 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid48.s5` | 683 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid48.s20` | 5,321 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid48.s100` | 3,684 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid48.s1000` | 382 | Visit time the same for everyone, 125% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid49.crashes` | 40,596 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid49.share` | 51.6% | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid49.visits` | 10,214 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: visits |
| `planner.grid49.s1` | 1,022 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid49.s5` | 1,022 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid49.s20` | 4,282 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid49.s100` | 3,507 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid49.s1000` | 381 | Visit time the same for everyone, 125% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid50.crashes` | 39,926 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid50.share` | 50.7% | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid50.visits` | 10,214 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: visits |
| `planner.grid50.s1` | 1,533 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid50.s5` | 1,533 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid50.s20` | 3,438 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid50.s100` | 3,331 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid50.s1000` | 379 | Visit time the same for everyone, 125% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid51.crashes` | 43,494 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid51.share` | 55.2% | Visit time the same for everyone, 125% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid51.visits` | 10,214 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: visits |
| `planner.grid51.s1` | 138 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid51.s5` | 282 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid51.s20` | 5,564 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid51.s100` | 3,846 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid51.s1000` | 384 | Visit time the same for everyone, 125% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid52.crashes` | 42,356 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid52.share` | 53.8% | Visit time the same for everyone, 125% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid52.visits` | 10,214 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: visits |
| `planner.grid52.s1` | 1,022 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid52.s5` | 1,022 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid52.s20` | 4,213 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid52.s100` | 3,576 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid52.s1000` | 381 | Visit time the same for everyone, 125% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid53.crashes` | 41,433 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid53.share` | 52.6% | Visit time the same for everyone, 125% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid53.visits` | 10,214 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: visits |
| `planner.grid53.s1` | 1,533 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid53.s5` | 1,533 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid53.s20` | 3,387 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid53.s100` | 3,381 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid53.s1000` | 380 | Visit time the same for everyone, 125% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid54.crashes` | 19,179 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid54.share` | 24.4% | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid54.visits` | 1,537 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: visits |
| `planner.grid54.s1` | 171 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid54.s5` | 121 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid54.s20` | 485 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid54.s100` | 607 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid54.s1000` | 153 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid55.crashes` | 18,929 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid55.share` | 24.0% | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid55.visits` | 2,290 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: visits |
| `planner.grid55.s1` | 863 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid55.s5` | 471 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid55.s20` | 295 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid55.s100` | 512 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid55.s1000` | 149 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid56.crashes` | 18,404 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid56.share` | 23.4% | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid56.visits` | 2,891 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: visits |
| `planner.grid56.s1` | 1,294 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid56.s5` | 706 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid56.s20` | 389 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid56.s100` | 364 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid56.s1000` | 138 | Visit time grows twice as fast, 75% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid57.crashes` | 20,197 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid57.share` | 25.7% | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid57.visits` | 1,437 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: visits |
| `planner.grid57.s1` | 166 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid57.s5` | 70 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid57.s20` | 405 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid57.s100` | 629 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid57.s1000` | 167 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid58.crashes` | 19,636 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid58.share` | 24.9% | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid58.visits` | 2,266 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: visits |
| `planner.grid58.s1` | 864 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid58.s5` | 471 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid58.s20` | 259 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid58.s100` | 517 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid58.s1000` | 155 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid59.crashes` | 18,983 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid59.share` | 24.1% | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid59.visits` | 2,885 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: visits |
| `planner.grid59.s1` | 1,294 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid59.s5` | 707 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid59.s20` | 388 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid59.s100` | 353 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid59.s1000` | 143 | Visit time grows twice as fast, 75% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid60.crashes` | 22,297 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid60.share` | 28.3% | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid60.visits` | 1,308 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: visits |
| `planner.grid60.s1` | 138 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid60.s5` | 43 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid60.s20` | 282 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid60.s100` | 662 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid60.s1000` | 183 | Visit time grows twice as fast, 75% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid61.crashes` | 21,309 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid61.share` | 27.1% | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid61.visits` | 2,245 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: visits |
| `planner.grid61.s1` | 864 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid61.s5` | 471 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid61.s20` | 259 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid61.s100` | 482 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid61.s1000` | 169 | Visit time grows twice as fast, 75% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid62.crashes` | 20,293 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid62.share` | 25.8% | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid62.visits` | 2,873 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: visits |
| `planner.grid62.s1` | 1,294 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid62.s5` | 707 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid62.s20` | 388 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid62.s100` | 333 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid62.s1000` | 151 | Visit time grows twice as fast, 75% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid63.crashes` | 21,959 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid63.share` | 27.9% | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid63.visits` | 2,213 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: visits |
| `planner.grid63.s1` | 255 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid63.s5` | 211 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid63.s20` | 771 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid63.s100` | 800 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid63.s1000` | 176 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid64.crashes` | 21,697 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid64.share` | 27.6% | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid64.visits` | 3,145 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: visits |
| `planner.grid64.s1` | 1,150 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid64.s5` | 627 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid64.s20` | 497 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid64.s100` | 699 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid64.s1000` | 172 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid65.crashes` | 21,120 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid65.share` | 26.8% | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid65.visits` | 3,890 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: visits |
| `planner.grid65.s1` | 1,725 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid65.s5` | 941 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid65.s20` | 518 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid65.s100` | 546 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid65.s1000` | 160 | Visit time grows twice as fast, 100% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid66.crashes` | 22,927 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid66.share` | 29.1% | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid66.visits` | 2,061 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: visits |
| `planner.grid66.s1` | 233 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid66.s5` | 130 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid66.s20` | 656 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid66.s100` | 853 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid66.s1000` | 189 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid67.crashes` | 22,438 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid67.share` | 28.5% | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid67.visits` | 3,095 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: visits |
| `planner.grid67.s1` | 1,150 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid67.s5` | 628 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid67.s20` | 416 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid67.s100` | 721 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid67.s1000` | 180 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid68.crashes` | 21,927 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid68.share` | 27.9% | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid68.visits` | 3,890 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: visits |
| `planner.grid68.s1` | 1,726 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid68.s5` | 941 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid68.s20` | 519 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid68.s100` | 542 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid68.s1000` | 162 | Visit time grows twice as fast, 100% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid69.crashes` | 25,044 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid69.share` | 31.8% | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid69.visits` | 1,888 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: visits |
| `planner.grid69.s1` | 181 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid69.s5` | 62 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid69.s20` | 542 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid69.s100` | 899 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid69.s1000` | 204 | Visit time grows twice as fast, 100% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid70.crashes` | 23,984 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid70.share` | 30.5% | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid70.visits` | 3,045 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: visits |
| `planner.grid70.s1` | 1,150 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid70.s5` | 628 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid70.s20` | 346 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid70.s100` | 731 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid70.s1000` | 190 | Visit time grows twice as fast, 100% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid71.crashes` | 23,201 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid71.share` | 29.5% | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid71.visits` | 3,873 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: visits |
| `planner.grid71.s1` | 1,726 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid71.s5` | 941 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid71.s20` | 518 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid71.s100` | 515 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid71.s1000` | 173 | Visit time grows twice as fast, 100% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid72.crashes` | 24,208 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: crash records that happened at companies visited |
| `planner.grid72.share` | 30.8% | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: as a share of all of them |
| `planner.grid72.visits` | 2,938 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: visits |
| `planner.grid72.s1` | 341 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid72.s5` | 357 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid72.s20` | 1,060 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid72.s100` | 984 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid72.s1000` | 196 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid73.crashes` | 23,899 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: crash records that happened at companies visited |
| `planner.grid73.share` | 30.4% | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: as a share of all of them |
| `planner.grid73.visits` | 4,033 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: visits |
| `planner.grid73.s1` | 1,437 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid73.s5` | 785 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid73.s20` | 744 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid73.s100` | 878 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid73.s1000` | 189 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid74.crashes` | 23,462 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: crash records that happened at companies visited |
| `planner.grid74.share` | 29.8% | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: as a share of all of them |
| `planner.grid74.visits` | 4,895 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: visits |
| `planner.grid74.s1` | 2,156 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid74.s5` | 1,177 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid74.s20` | 647 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid74.s100` | 736 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid74.s1000` | 179 | Visit time grows twice as fast, 125% of the hours, room 0%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid75.crashes` | 25,366 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: crash records that happened at companies visited |
| `planner.grid75.share` | 32.2% | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: as a share of all of them |
| `planner.grid75.visits` | 2,752 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: visits |
| `planner.grid75.s1` | 309 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid75.s5` | 225 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid75.s20` | 960 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid75.s100` | 1,052 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid75.s1000` | 206 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid76.crashes` | 24,785 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: crash records that happened at companies visited |
| `planner.grid76.share` | 31.5% | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: as a share of all of them |
| `planner.grid76.visits` | 3,962 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: visits |
| `planner.grid76.s1` | 1,437 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid76.s5` | 784 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid76.s20` | 628 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid76.s100` | 915 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid76.s1000` | 198 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid77.crashes` | 24,205 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: crash records that happened at companies visited |
| `planner.grid77.share` | 30.7% | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: as a share of all of them |
| `planner.grid77.visits` | 4,884 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: visits |
| `planner.grid77.s1` | 2,157 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid77.s5` | 1,177 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid77.s20` | 648 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid77.s100` | 714 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid77.s1000` | 188 | Visit time grows twice as fast, 125% of the hours, room 25%, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.grid78.crashes` | 27,391 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: crash records that happened at companies visited |
| `planner.grid78.share` | 34.8% | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: as a share of all of them |
| `planner.grid78.visits` | 2,533 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: visits |
| `planner.grid78.s1` | 238 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: visits to companies with 1 to 4 trucks |
| `planner.grid78.s5` | 104 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: visits to companies with 5 to 19 trucks |
| `planner.grid78.s20` | 855 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: visits to companies with 20 to 99 trucks |
| `planner.grid78.s100` | 1,118 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: visits to companies with 100 to 999 trucks |
| `planner.grid78.s1000` | 218 | Visit time grows twice as fast, 125% of the hours, room any, floor 0%: visits to companies with 1,000 or more trucks |
| `planner.grid79.crashes` | 26,349 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: crash records that happened at companies visited |
| `planner.grid79.share` | 33.5% | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: as a share of all of them |
| `planner.grid79.visits` | 3,920 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: visits |
| `planner.grid79.s1` | 1,437 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: visits to companies with 1 to 4 trucks |
| `planner.grid79.s5` | 784 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: visits to companies with 5 to 19 trucks |
| `planner.grid79.s20` | 571 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: visits to companies with 20 to 99 trucks |
| `planner.grid79.s100` | 921 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: visits to companies with 100 to 999 trucks |
| `planner.grid79.s1000` | 207 | Visit time grows twice as fast, 125% of the hours, room any, floor 10%: visits to companies with 1,000 or more trucks |
| `planner.grid80.crashes` | 25,432 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: crash records that happened at companies visited |
| `planner.grid80.share` | 32.3% | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: as a share of all of them |
| `planner.grid80.visits` | 4,882 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: visits |
| `planner.grid80.s1` | 2,157 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: visits to companies with 1 to 4 trucks |
| `planner.grid80.s5` | 1,177 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: visits to companies with 5 to 19 trucks |
| `planner.grid80.s20` | 647 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: visits to companies with 20 to 99 trucks |
| `planner.grid80.s100` | 712 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: visits to companies with 100 to 999 trucks |
| `planner.grid80.s1000` | 189 | Visit time grows twice as fast, 125% of the hours, room any, floor 15%: visits to companies with 1,000 or more trucks |
| `planner.settings` | 81 | Settings the planner page can show |
| `planner.worst_gap` | 0.40% | The most any plan could still be improved, as proved by the solver |

## price

The pricing example.

| Name | Shown as | What it is |
|---|---|---|
| `price.example_step` | 1.20, 20% | How to read a factor |
| `price.one` | 1.00 | The level a factor is measured from |
| `price.base` | 2.53 | Crash records per 100 trucks a year for a fleet at every 1.00 |
| `price.average` | 1.87 | The average company in the year the GLM learned from |
| `price.spread` | 1.2 | Spread of crash counts over a Poisson's, used to widen the ranges |
| `price.factors` | 14 | Factors in the GLM |
| `price.companies` | 242,210 | Companies the GLM learned from |
| `price.crashes` | 84,145 | Crash records it learned from |
| `price.example.A` | 0.94 | Fleet A, an invented fleet: expected crash records per 100 trucks a year |
| `price.example.A_times` | 0.5 | The same against the average company |
| `price.example.B` | 5.23 | Fleet B, an invented fleet: expected crash records per 100 trucks a year |
| `price.example.B_times` | 2.8 | The same against the average company |
| `price.f1.name` | Past crashes, against the average | The factor's name |
| `price.f1.l1.relativity` | 0.54 | Past crashes, against the average, under 0.6 |
| `price.f1.l1.range` | 0.52 to 0.56 | 95% range |
| `price.f1.l1.trucks` | 44% | Share of all trucks |
| `price.f1.l1.level` | under 0.6 | The level's name |
| `price.f1.l2.relativity` | 0.90 | Past crashes, against the average, 0.6 to 0.8 |
| `price.f1.l2.range` | 0.87 to 0.93 | 95% range |
| `price.f1.l2.trucks` | 11% | Share of all trucks |
| `price.f1.l2.level` | 0.6 to 0.8 | The level's name |
| `price.f1.l3.relativity` | 1.00 | Past crashes, against the average, 0.8 to 0.95 |
| `price.f1.l3.range` |  | 95% range |
| `price.f1.l3.trucks` | 9% | Share of all trucks |
| `price.f1.l3.level` | 0.8 to 0.95 | The level's name |
| `price.f1.l4.relativity` | 1.03 | Past crashes, against the average, 0.95 to 1.1 |
| `price.f1.l4.range` | 0.99 to 1.07 | 95% range |
| `price.f1.l4.trucks` | 6% | Share of all trucks |
| `price.f1.l4.level` | 0.95 to 1.1 | The level's name |
| `price.f1.l5.relativity` | 1.22 | Past crashes, against the average, 1.1 to 1.4 |
| `price.f1.l5.range` | 1.18 to 1.26 | 95% range |
| `price.f1.l5.trucks` | 7% | Share of all trucks |
| `price.f1.l5.level` | 1.1 to 1.4 | The level's name |
| `price.f1.l6.relativity` | 1.38 | Past crashes, against the average, 1.4 to 1.8 |
| `price.f1.l6.range` | 1.34 to 1.43 | 95% range |
| `price.f1.l6.trucks` | 10% | Share of all trucks |
| `price.f1.l6.level` | 1.4 to 1.8 | The level's name |
| `price.f1.l7.relativity` | 1.55 | Past crashes, against the average, 1.8 to 2.5 |
| `price.f1.l7.range` | 1.50 to 1.61 | 95% range |
| `price.f1.l7.trucks` | 8% | Share of all trucks |
| `price.f1.l7.level` | 1.8 to 2.5 | The level's name |
| `price.f1.l8.relativity` | 1.81 | Past crashes, against the average, 2.5 to 4 |
| `price.f1.l8.range` | 1.75 to 1.88 | 95% range |
| `price.f1.l8.trucks` | 3% | Share of all trucks |
| `price.f1.l8.level` | 2.5 to 4 | The level's name |
| `price.f1.l9.relativity` | 3.38 | Past crashes, against the average, 4 or more |
| `price.f1.l9.range` | 3.20 to 3.56 | 95% range |
| `price.f1.l9.trucks` | 1% | Share of all trucks |
| `price.f1.l9.level` | 4 or more | The level's name |
| `price.f2.name` | Inspections per truck | The factor's name |
| `price.f2.l1.relativity` | 0.60 | Inspections per truck, under 0.1 |
| `price.f2.l1.range` | 0.58 to 0.62 | 95% range |
| `price.f2.l1.trucks` | 34% | Share of all trucks |
| `price.f2.l1.level` | under 0.1 | The level's name |
| `price.f2.l2.relativity` | 0.86 | Inspections per truck, 0.1 to 0.25 |
| `price.f2.l2.range` | 0.83 to 0.88 | 95% range |
| `price.f2.l2.trucks` | 21% | Share of all trucks |
| `price.f2.l2.level` | 0.1 to 0.25 | The level's name |
| `price.f2.l3.relativity` | 0.93 | Inspections per truck, 0.25 to 0.5 |
| `price.f2.l3.range` | 0.91 to 0.95 | 95% range |
| `price.f2.l3.trucks` | 18% | Share of all trucks |
| `price.f2.l3.level` | 0.25 to 0.5 | The level's name |
| `price.f2.l4.relativity` | 1.00 | Inspections per truck, 0.5 to 1 |
| `price.f2.l4.range` |  | 95% range |
| `price.f2.l4.trucks` | 16% | Share of all trucks |
| `price.f2.l4.level` | 0.5 to 1 | The level's name |
| `price.f2.l5.relativity` | 1.02 | Inspections per truck, 1 to 2 |
| `price.f2.l5.range` | 1.00 to 1.05 | 95% range |
| `price.f2.l5.trucks` | 8% | Share of all trucks |
| `price.f2.l5.level` | 1 to 2 | The level's name |
| `price.f2.l6.relativity` | 1.02 | Inspections per truck, 2 to 4 |
| `price.f2.l6.range` | 0.98 to 1.06 | 95% range |
| `price.f2.l6.trucks` | 2% | Share of all trucks |
| `price.f2.l6.level` | 2 to 4 | The level's name |
| `price.f2.l7.relativity` | 1.51 | Inspections per truck, 4 or more |
| `price.f2.l7.range` | 1.43 to 1.59 | 95% range |
| `price.f2.l7.trucks` | 1% | Share of all trucks |
| `price.f2.l7.level` | 4 or more | The level's name |
| `price.f3.name` | Trucks | The factor's name |
| `price.f3.l1.relativity` | 1.55 | Trucks, 1 |
| `price.f3.l1.range` | 1.47 to 1.63 | 95% range |
| `price.f3.l1.trucks` | 2% | Share of all trucks |
| `price.f3.l1.level` | 1 | The level's name |
| `price.f3.l2.relativity` | 1.19 | Trucks, 2 to 4 |
| `price.f3.l2.range` | 1.15 to 1.24 | 95% range |
| `price.f3.l2.trucks` | 4% | Share of all trucks |
| `price.f3.l2.level` | 2 to 4 | The level's name |
| `price.f3.l3.relativity` | 1.00 | Trucks, 5 to 19 |
| `price.f3.l3.range` |  | 95% range |
| `price.f3.l3.trucks` | 13% | Share of all trucks |
| `price.f3.l3.level` | 5 to 19 | The level's name |
| `price.f3.l4.relativity` | 0.83 | Trucks, 20 to 99 |
| `price.f3.l4.range` | 0.81 to 0.86 | 95% range |
| `price.f3.l4.trucks` | 22% | Share of all trucks |
| `price.f3.l4.level` | 20 to 99 | The level's name |
| `price.f3.l5.relativity` | 0.72 | Trucks, 100 to 999 |
| `price.f3.l5.range` | 0.70 to 0.75 | 95% range |
| `price.f3.l5.trucks` | 30% | Share of all trucks |
| `price.f3.l5.level` | 100 to 999 | The level's name |
| `price.f3.l6.relativity` | 0.65 | Trucks, 1,000 or more |
| `price.f3.l6.range` | 0.62 to 0.68 | 95% range |
| `price.f3.l6.trucks` | 30% | Share of all trucks |
| `price.f3.l6.level` | 1,000 or more | The level's name |
| `price.f4.name` | Share that are tractors | The factor's name |
| `price.f4.l1.relativity` | 0.69 | Share that are tractors, none |
| `price.f4.l1.range` | 0.67 to 0.71 | 95% range |
| `price.f4.l1.trucks` | 22% | Share of all trucks |
| `price.f4.l1.level` | none | The level's name |
| `price.f4.l2.relativity` | 0.83 | Share that are tractors, up to half |
| `price.f4.l2.range` | 0.80 to 0.85 | 95% range |
| `price.f4.l2.trucks` | 28% | Share of all trucks |
| `price.f4.l2.level` | up to half | The level's name |
| `price.f4.l3.relativity` | 0.86 | Share that are tractors, half to 90% |
| `price.f4.l3.range` | 0.83 to 0.88 | 95% range |
| `price.f4.l3.trucks` | 10% | Share of all trucks |
| `price.f4.l3.level` | half to 90% | The level's name |
| `price.f4.l4.relativity` | 1.00 | Share that are tractors, 90% or more |
| `price.f4.l4.range` |  | 95% range |
| `price.f4.l4.trucks` | 39% | Share of all trucks |
| `price.f4.l4.level` | 90% or more | The level's name |
| `price.f5.name` | Drivers per truck | The factor's name |
| `price.f5.l1.relativity` | 0.82 | Drivers per truck, under 0.8 |
| `price.f5.l1.range` | 0.80 to 0.84 | 95% range |
| `price.f5.l1.trucks` | 36% | Share of all trucks |
| `price.f5.l1.level` | under 0.8 | The level's name |
| `price.f5.l2.relativity` | 1.00 | Drivers per truck, 0.8 to 1.05 |
| `price.f5.l2.range` |  | 95% range |
| `price.f5.l2.trucks` | 38% | Share of all trucks |
| `price.f5.l2.level` | 0.8 to 1.05 | The level's name |
| `price.f5.l3.relativity` | 1.05 | Drivers per truck, 1.05 to 1.5 |
| `price.f5.l3.range` | 1.03 to 1.07 | 95% range |
| `price.f5.l3.trucks` | 18% | Share of all trucks |
| `price.f5.l3.level` | 1.05 to 1.5 | The level's name |
| `price.f5.l4.relativity` | 1.07 | Drivers per truck, 1.5 or more |
| `price.f5.l4.range` | 1.04 to 1.09 | 95% range |
| `price.f5.l4.trucks` | 8% | Share of all trucks |
| `price.f5.l4.level` | 1.5 or more | The level's name |
| `price.f6.name` | Years since registering | The factor's name |
| `price.f6.l1.relativity` | 1.17 | Years since registering, under 2 |
| `price.f6.l1.range` | 1.12 to 1.22 | 95% range |
| `price.f6.l1.trucks` | 3% | Share of all trucks |
| `price.f6.l1.level` | under 2 | The level's name |
| `price.f6.l2.relativity` | 1.07 | Years since registering, 2 to 5 |
| `price.f6.l2.range` | 1.04 to 1.10 | 95% range |
| `price.f6.l2.trucks` | 8% | Share of all trucks |
| `price.f6.l2.level` | 2 to 5 | The level's name |
| `price.f6.l3.relativity` | 1.00 | Years since registering, 5 to 10 |
| `price.f6.l3.range` |  | 95% range |
| `price.f6.l3.trucks` | 11% | Share of all trucks |
| `price.f6.l3.level` | 5 to 10 | The level's name |
| `price.f6.l4.relativity` | 0.91 | Years since registering, 10 to 20 |
| `price.f6.l4.range` | 0.88 to 0.93 | 95% range |
| `price.f6.l4.trucks` | 18% | Share of all trucks |
| `price.f6.l4.level` | 10 to 20 | The level's name |
| `price.f6.l5.relativity` | 0.89 | Years since registering, 20 or more |
| `price.f6.l5.range` | 0.87 to 0.91 | 95% range |
| `price.f6.l5.trucks` | 60% | Share of all trucks |
| `price.f6.l5.level` | 20 or more | The level's name |
| `price.f7.name` | Unsafe driving violations per truck | The factor's name |
| `price.f7.l1.relativity` | 1.00 | Unsafe driving violations per truck, none |
| `price.f7.l1.range` |  | 95% range |
| `price.f7.l1.trucks` | 28% | Share of all trucks |
| `price.f7.l1.level` | none | The level's name |
| `price.f7.l2.relativity` | 1.08 | Unsafe driving violations per truck, up to 0.1 |
| `price.f7.l2.range` | 1.04 to 1.11 | 95% range |
| `price.f7.l2.trucks` | 60% | Share of all trucks |
| `price.f7.l2.level` | up to 0.1 | The level's name |
| `price.f7.l3.relativity` | 1.15 | Unsafe driving violations per truck, 0.1 to 0.3 |
| `price.f7.l3.range` | 1.11 to 1.19 | 95% range |
| `price.f7.l3.trucks` | 10% | Share of all trucks |
| `price.f7.l3.level` | 0.1 to 0.3 | The level's name |
| `price.f7.l4.relativity` | 1.34 | Unsafe driving violations per truck, 0.3 to 0.8 |
| `price.f7.l4.range` | 1.28 to 1.40 | 95% range |
| `price.f7.l4.trucks` | 2% | Share of all trucks |
| `price.f7.l4.level` | 0.3 to 0.8 | The level's name |
| `price.f7.l5.relativity` | 1.79 | Unsafe driving violations per truck, 0.8 or more |
| `price.f7.l5.range` | 1.69 to 1.89 | 95% range |
| `price.f7.l5.trucks` | 1% | Share of all trucks |
| `price.f7.l5.level` | 0.8 or more | The level's name |
| `price.f8.name` | Driver put out of service | The factor's name |
| `price.f8.l1.relativity` | 1.00 | Driver put out of service, never |
| `price.f8.l1.range` |  | 95% range |
| `price.f8.l1.trucks` | 48% | Share of all trucks |
| `price.f8.l1.level` | never | The level's name |
| `price.f8.l2.relativity` | 1.07 | Driver put out of service, up to 5% |
| `price.f8.l2.range` | 1.05 to 1.10 | 95% range |
| `price.f8.l2.trucks` | 36% | Share of all trucks |
| `price.f8.l2.level` | up to 5% | The level's name |
| `price.f8.l3.relativity` | 1.08 | Driver put out of service, 5 to 12% |
| `price.f8.l3.range` | 1.04 to 1.11 | 95% range |
| `price.f8.l3.trucks` | 7% | Share of all trucks |
| `price.f8.l3.level` | 5 to 12% | The level's name |
| `price.f8.l4.relativity` | 1.05 | Driver put out of service, 12 to 30% |
| `price.f8.l4.range` | 1.01 to 1.09 | 95% range |
| `price.f8.l4.trucks` | 5% | Share of all trucks |
| `price.f8.l4.level` | 12 to 30% | The level's name |
| `price.f8.l5.relativity` | 1.00 | Driver put out of service, 30% or more |
| `price.f8.l5.range` | 0.96 to 1.04 | 95% range |
| `price.f8.l5.trucks` | 4% | Share of all trucks |
| `price.f8.l5.level` | 30% or more | The level's name |
| `price.f9.name` | Vehicle put out of service | The factor's name |
| `price.f9.l1.relativity` | 1.00 | Vehicle put out of service, never |
| `price.f9.l1.range` |  | 95% range |
| `price.f9.l1.trucks` | 26% | Share of all trucks |
| `price.f9.l1.level` | never | The level's name |
| `price.f9.l2.relativity` | 1.06 | Vehicle put out of service, up to 15% |
| `price.f9.l2.range` | 1.02 to 1.09 | 95% range |
| `price.f9.l2.trucks` | 29% | Share of all trucks |
| `price.f9.l2.level` | up to 15% | The level's name |
| `price.f9.l3.relativity` | 1.11 | Vehicle put out of service, 15 to 30% |
| `price.f9.l3.range` | 1.08 to 1.14 | 95% range |
| `price.f9.l3.trucks` | 26% | Share of all trucks |
| `price.f9.l3.level` | 15 to 30% | The level's name |
| `price.f9.l4.relativity` | 1.14 | Vehicle put out of service, 30 to 50% |
| `price.f9.l4.range` | 1.11 to 1.18 | 95% range |
| `price.f9.l4.trucks` | 10% | Share of all trucks |
| `price.f9.l4.level` | 30 to 50% | The level's name |
| `price.f9.l5.relativity` | 1.11 | Vehicle put out of service, 50% or more |
| `price.f9.l5.range` | 1.08 to 1.15 | 95% range |
| `price.f9.l5.trucks` | 9% | Share of all trucks |
| `price.f9.l5.level` | 50% or more | The level's name |
| `price.f10.name` | Inspections from a traffic stop | The factor's name |
| `price.f10.l1.relativity` | 1.00 | Inspections from a traffic stop, none |
| `price.f10.l1.range` |  | 95% range |
| `price.f10.l1.trucks` | 22% | Share of all trucks |
| `price.f10.l1.level` | none | The level's name |
| `price.f10.l2.relativity` | 1.16 | Inspections from a traffic stop, up to 15% |
| `price.f10.l2.range` | 1.12 to 1.20 | 95% range |
| `price.f10.l2.trucks` | 37% | Share of all trucks |
| `price.f10.l2.level` | up to 15% | The level's name |
| `price.f10.l3.relativity` | 1.23 | Inspections from a traffic stop, 15 to 40% |
| `price.f10.l3.range` | 1.19 to 1.27 | 95% range |
| `price.f10.l3.trucks` | 30% | Share of all trucks |
| `price.f10.l3.level` | 15 to 40% | The level's name |
| `price.f10.l4.relativity` | 1.12 | Inspections from a traffic stop, 40% or more |
| `price.f10.l4.range` | 1.08 to 1.16 | 95% range |
| `price.f10.l4.trucks` | 11% | Share of all trucks |
| `price.f10.l4.level` | 40% or more | The level's name |
| `price.f11.name` | Type of work | The factor's name |
| `price.f11.l1.relativity` | 1.00 | Type of work, freight for hire |
| `price.f11.l1.range` |  | 95% range |
| `price.f11.l1.trucks` | 61% | Share of all trucks |
| `price.f11.l1.level` | freight for hire | The level's name |
| `price.f11.l2.relativity` | 0.79 | Type of work, own freight and other |
| `price.f11.l2.range` | 0.77 to 0.81 | 95% range |
| `price.f11.l2.trucks` | 35% | Share of all trucks |
| `price.f11.l2.level` | own freight and other | The level's name |
| `price.f11.l3.relativity` | 1.28 | Type of work, buses |
| `price.f11.l3.range` | 1.21 to 1.35 | 95% range |
| `price.f11.l3.trucks` | 4% | Share of all trucks |
| `price.f11.l3.level` | buses | The level's name |
| `price.f12.name` | Refrigerated freight | The factor's name |
| `price.f12.l1.relativity` | 1.00 | Refrigerated freight, no |
| `price.f12.l1.range` |  | 95% range |
| `price.f12.l1.trucks` | 80% | Share of all trucks |
| `price.f12.l1.level` | no | The level's name |
| `price.f12.l2.relativity` | 1.01 | Refrigerated freight, yes |
| `price.f12.l2.range` | 1.00 to 1.03 | 95% range |
| `price.f12.l2.trucks` | 20% | Share of all trucks |
| `price.f12.l2.level` | yes | The level's name |
| `price.f13.name` | Containers | The factor's name |
| `price.f13.l1.relativity` | 1.00 | Containers, no |
| `price.f13.l1.range` |  | 95% range |
| `price.f13.l1.trucks` | 86% | Share of all trucks |
| `price.f13.l1.level` | no | The level's name |
| `price.f13.l2.relativity` | 0.95 | Containers, yes |
| `price.f13.l2.range` | 0.93 to 0.97 | 95% range |
| `price.f13.l2.trucks` | 14% | Share of all trucks |
| `price.f13.l2.level` | yes | The level's name |
| `price.f14.name` | Cars and trucks towed or hauled | The factor's name |
| `price.f14.l1.relativity` | 1.00 | Cars and trucks towed or hauled, no |
| `price.f14.l1.range` |  | 95% range |
| `price.f14.l1.trucks` | 79% | Share of all trucks |
| `price.f14.l1.level` | no | The level's name |
| `price.f14.l2.relativity` | 1.00 | Cars and trucks towed or hauled, yes |
| `price.f14.l2.range` | 0.98 to 1.01 | 95% range |
| `price.f14.l2.trucks` | 21% | Share of all trucks |
| `price.f14.l2.level` | yes | The level's name |

## model

The models.

| Name | Shown as | What it is |
|---|---|---|
| `model.tried` | 29 | Versions of the methods tried on the earlier period, with the starting points |
| `model.kept` | 3 | Changes kept |
| `model.glm.tenth1.expected` | 0.27 | the GLM, group 1 of 10: crash records expected per 100 trucks |
| `model.glm.tenth1.happened` | 0.27 | What happened |
| `model.glm.tenth2.expected` | 0.35 | the GLM, group 2 of 10: crash records expected per 100 trucks |
| `model.glm.tenth2.happened` | 0.26 | What happened |
| `model.glm.tenth3.expected` | 0.44 | the GLM, group 3 of 10: crash records expected per 100 trucks |
| `model.glm.tenth3.happened` | 0.39 | What happened |
| `model.glm.tenth4.expected` | 0.62 | the GLM, group 4 of 10: crash records expected per 100 trucks |
| `model.glm.tenth4.happened` | 0.71 | What happened |
| `model.glm.tenth5.expected` | 0.88 | the GLM, group 5 of 10: crash records expected per 100 trucks |
| `model.glm.tenth5.happened` | 1.04 | What happened |
| `model.glm.tenth6.expected` | 1.29 | the GLM, group 6 of 10: crash records expected per 100 trucks |
| `model.glm.tenth6.happened` | 1.48 | What happened |
| `model.glm.tenth7.expected` | 1.78 | the GLM, group 7 of 10: crash records expected per 100 trucks |
| `model.glm.tenth7.happened` | 2.01 | What happened |
| `model.glm.tenth8.expected` | 2.31 | the GLM, group 8 of 10: crash records expected per 100 trucks |
| `model.glm.tenth8.happened` | 2.55 | What happened |
| `model.glm.tenth9.expected` | 2.90 | the GLM, group 9 of 10: crash records expected per 100 trucks |
| `model.glm.tenth9.happened` | 3.20 | What happened |
| `model.glm.tenth10.expected` | 4.74 | the GLM, group 10 of 10: crash records expected per 100 trucks |
| `model.glm.tenth10.happened` | 4.75 | What happened |
| `model.glm.expected` | 73,574 | the GLM: crash records expected in the main test |
| `model.glm.level` | 6.5% | How far that is from what happened |
| `model.trees.tenth1.expected` | 0.09 | boosted trees, group 1 of 10: crash records expected per 100 trucks |
| `model.trees.tenth1.happened` | 0.08 | What happened |
| `model.trees.tenth2.expected` | 0.27 | boosted trees, group 2 of 10: crash records expected per 100 trucks |
| `model.trees.tenth2.happened` | 0.32 | What happened |
| `model.trees.tenth3.expected` | 0.42 | boosted trees, group 3 of 10: crash records expected per 100 trucks |
| `model.trees.tenth3.happened` | 0.44 | What happened |
| `model.trees.tenth4.expected` | 0.63 | boosted trees, group 4 of 10: crash records expected per 100 trucks |
| `model.trees.tenth4.happened` | 0.70 | What happened |
| `model.trees.tenth5.expected` | 0.91 | boosted trees, group 5 of 10: crash records expected per 100 trucks |
| `model.trees.tenth5.happened` | 0.96 | What happened |
| `model.trees.tenth6.expected` | 1.29 | boosted trees, group 6 of 10: crash records expected per 100 trucks |
| `model.trees.tenth6.happened` | 1.40 | What happened |
| `model.trees.tenth7.expected` | 1.78 | boosted trees, group 7 of 10: crash records expected per 100 trucks |
| `model.trees.tenth7.happened` | 1.95 | What happened |
| `model.trees.tenth8.expected` | 2.30 | boosted trees, group 8 of 10: crash records expected per 100 trucks |
| `model.trees.tenth8.happened` | 2.59 | What happened |
| `model.trees.tenth9.expected` | 2.92 | boosted trees, group 9 of 10: crash records expected per 100 trucks |
| `model.trees.tenth9.happened` | 3.24 | What happened |
| `model.trees.tenth10.expected` | 4.79 | boosted trees, group 10 of 10: crash records expected per 100 trucks |
| `model.trees.tenth10.happened` | 5.01 | What happened |
| `model.trees.expected` | 72,692 | boosted trees: crash records expected in the main test |
| `model.trees.level` | 7.7% | How far that is from what happened |

## rule

Rules and settings that were fixed, and dates.

| Name | Shown as | What it is |
|---|---|---|
| `rule.version` | 3.21 | Version of the score in use, June 2026 |
| `rule.close` | 0.01 | How close a measure has to be to count as a match |
| `rule.bands` | 15 | Fleet-size bands |
| `rule.draws` | 1,000 | Resamples behind each range |
| `rule.big` | 60,000 | Entries over this many trucks are left out of the main result |
| `rule.few` | 20 companies or 5 crashes | Smaller groups aren't shown |
| `rule.python` | 3.14 | Python version |
| `rule.learned` | 2024 to 2025 | Years the pricing table learned from |
| `rule.dates` | 2018, 2025, 2026, December 1, December 29, 2026, September 30, March 1, June 1 | Dates of the files, forecasts and counts |
| `rule.sizes` | 1 to 4, 5 to 19, 20 to 99, 100 to 999, 1,000 or more, 2 to 4 | Fleet-size groups |
| `rule.texas` | August 6, September 1 | Dates in the Texas records |
| `rule.planner_total` | 75%, 100%, 125% | Planner settings: total hours against last year |
| `rule.planner_room` | 0%, 25%, no limit | Planner settings: how far a state can go over last year |
| `rule.planner_floor` | 0%, 10%, 15% | Planner settings: least share of hours for each fleet size |

## run

The rebuild.

| Name | Shown as | What it is |
|---|---|---|
| `run.minutes` | 13 | Minutes to rebuild everything from the saved files |
| `run.peak_gb` | 5.5 | Most memory any step used, GB |

## source

Numbers from other people's work.

| Name | Shown as | What it is |
|---|---|---|
| `source.gao` | 2014, GAO-14-114 | The Government Accountability Office's report |
| `source.atri` | 2012 | The American Transportation Research Institute's study |
| `source.academies` | 2017 | The National Academies' review |
| `source.visits` | 2008, 2009 | Years of the field test the visit time comes from |
| `source.range` | 95% | Every range is a 95% one |
