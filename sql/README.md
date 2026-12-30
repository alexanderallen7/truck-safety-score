# The scoring rules, in SQL

`score/` is the score in use (version 3.21, June 2026). `new_score/` is the approved version that isn't in use yet.
There is one file per category. Each rule has the page it comes from:

- Score in use: [SMS Methodology](https://csa.fmcsa.dot.gov/Documents/SMSMethodology.pdf). "p. 3-12" is the page printed at the top of the sheet.
- Approved version: [Foundational Document](https://csa.fmcsa.dot.gov/Documents/New_Methodology_for_Prioritization_Foundational_Document_112222_508.pdf) ("FD p. 12") and the [Approved Changes Guide](https://csa.fmcsa.dot.gov/Documents/FMCSA-SMS-Approved-Updates-Guide.pdf) ("Guide p. 4").

One page reference is off. `new_score/setup.sql` gives Guide p. 4 for a group's weight having no cap, and that part is on
the twelfth page of the Foundational Document's PDF. I left the comment alone because the file is part of the freeze.

Every file reads the same five tables, whether they come from the government's scoring input, from the raw
inspection files on a past date, or from the made-up companies in the tests:

| Table | One row per | Columns |
|---|---|---|
| `run` | one row | `as_of` |
| `inspections` | inspection | `inspection_id, company, day, level, placarded, tank` |
| `violations` | violation written up | `inspection_id, category, code, weight, oos` |
| `crashes` | truck in a crash | `company, day, hurt, spill, not_preventable` |
| `companies` | company | `company, trucks_now, trucks_6, trucks_18, combination, miles, us_based, interstate_or_hazmat, passenger, hazmat_permit` |

Each category file makes a table called `measured_<category>` with the same columns: `company`, `measure`, `events`
(what decides its peer group), `peer_group`, `ranked` (it goes into the ranking) and `kept` (its percentile stays).
`percentiles.sql` ranks them and `flags.sql` applies the cutoffs.
