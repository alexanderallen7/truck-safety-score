# Everything tried

All of this used the earlier period only: a forecast date of December 1, 2024 and crashes from then to
November 2025, with companies kept whole across five folds. The number is the share of later crashes at the
companies picked. A change was kept only if the 95% range of its gain stayed above zero, and each one was
compared with the best version of the same method so far.

| Method | What was tried | Share picked | Gain, points (95% range) | Kept |
|---|---|---|---|---|
| simple rule | two years of crashes, k = 20 | 46.7% | starting point | yes |
| simple rule | k = 5 | 46.7% | -0.00 (-0.04 to +0.05) | no |
| simple rule | k = 10 | 46.7% | -0.00 (-0.04 to +0.04) | no |
| simple rule | k = 40 | 46.7% | +0.01 (-0.07 to +0.09) | no |
| simple rule | k = 80 | 46.7% | +0.01 (-0.10 to +0.11) | no |
| simple rule | one year of crashes | 45.8% | -0.89 (-1.15 to -0.54) | no |
| simple rule | five years of crashes | 46.7% | -0.02 (-0.33 to +0.35) | no |
| simple rule | five years, with a crash counting half as much each year back | 47.4% | +0.73 (+0.49 to +0.91) | yes |
| GLM | Poisson, fourteen banded factors | 49.1% | starting point | yes |
| GLM | negative binomial, spread 0.5 | 49.1% | -0.00 (-0.22 to +0.19) | no |
| GLM | negative binomial, spread 1.0 | 49.0% | -0.06 (-0.29 to +0.17) | no |
| GLM | past crashes pulled in with k = 5 | 48.8% | -0.25 (-0.41 to +0.03) | no |
| GLM | past crashes pulled in with k = 50 | 49.1% | +0.06 (-0.11 to +0.29) | no |
| GLM | five years of past crashes | 49.0% | -0.10 (-0.37 to +0.12) | no |
| trees | the settings from the rough test | 50.2% | starting point | yes |
| trees | add crashes three to five years back | 50.4% | +0.20 (-0.03 to +0.37) | no |
| trees | add crashes with recent ones counted more | 50.4% | +0.14 (-0.04 to +0.30) | no |
| trees | add the number of different trucks seen at inspections | 50.4% | +0.18 (+0.03 to +0.35) | yes |
| trees | add how inspections changed lately | 50.5% | +0.11 (-0.04 to +0.26) | no |
| trees | add inspections done after a crash | 50.4% | -0.05 (-0.17 to +0.11) | no |
| trees | add reported miles per truck | 50.7% | +0.32 (+0.15 to +0.51) | yes |
| trees | smaller steps, more of them | 50.7% | -0.08 (-0.16 to +0.10) | no |
| trees | 15 leaves | 50.6% | -0.14 (-0.28 to +0.01) | no |
| trees | 63 leaves | 50.6% | -0.11 (-0.22 to +0.06) | no |
| trees | at least 1,000 companies in a leaf | 50.6% | -0.08 (-0.22 to +0.06) | no |
| trees | at least 100 companies in a leaf | 50.7% | -0.04 (-0.14 to +0.11) | no |
| trees | 120 rounds | 50.6% | -0.10 (-0.21 to +0.03) | no |
| trees | 350 rounds | 50.7% | -0.02 (-0.14 to +0.07) | no |
| trees | a penalty on large steps | 50.7% | +0.02 (-0.13 to +0.15) | no |

What was chosen is in `src/tss/chosen.json`.

The same list was run a second time after the main test, once two sums were rounded, and it kept a different input for
the trees. Those settings weren't used. [That run](tried_again.md) has its own page, and entry 16 of the plan says why.
