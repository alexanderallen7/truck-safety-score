# The second tuning run

After the main test I found that two inputs were adding decimals in a different order from run to run, which moved their
last digit. They've been rounded since. I ran the same list again on the earlier period, and this is what it gave.

It kept how inspections changed lately for the boosted trees, where the first run kept reported miles per truck. The main
test scored with that version gave the trees 56.8%, and the first run gave 56.6%. I kept the settings from before the main
test, so the choice can't lean on what the main test showed. [The first run](tried.md) has those.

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
| GLM | negative binomial, spread 0.5 | 49.0% | -0.01 (-0.18 to +0.21) | no |
| GLM | negative binomial, spread 1.0 | 49.0% | -0.02 (-0.27 to +0.18) | no |
| GLM | past crashes pulled in with k = 5 | 48.8% | -0.25 (-0.40 to +0.07) | no |
| GLM | past crashes pulled in with k = 50 | 49.1% | +0.06 (-0.09 to +0.32) | no |
| GLM | five years of past crashes | 49.0% | -0.09 (-0.34 to +0.14) | no |
| trees | the settings from the rough test | 50.2% | starting point | yes |
| trees | add crashes three to five years back | 50.4% | +0.20 (-0.03 to +0.37) | no |
| trees | add crashes with recent ones counted more | 50.4% | +0.15 (-0.03 to +0.29) | no |
| trees | add the number of different trucks seen at inspections | 50.4% | +0.18 (+0.03 to +0.35) | yes |
| trees | add how inspections changed lately | 50.6% | +0.18 (+0.03 to +0.34) | yes |
| trees | add inspections done after a crash | 50.6% | -0.03 (-0.18 to +0.11) | no |
| trees | add reported miles per truck | 50.7% | +0.15 (-0.02 to +0.33) | no |
| trees | smaller steps, more of them | 50.6% | +0.04 (-0.10 to +0.16) | no |
| trees | 15 leaves | 50.4% | -0.17 (-0.32 to -0.02) | no |
| trees | 63 leaves | 50.6% | +0.00 (-0.16 to +0.11) | no |
| trees | at least 1,000 companies in a leaf | 50.6% | +0.02 (-0.15 to +0.12) | no |
| trees | at least 100 companies in a leaf | 50.6% | +0.04 (-0.11 to +0.15) | no |
| trees | 120 rounds | 50.5% | -0.05 (-0.19 to +0.05) | no |
| trees | 350 rounds | 50.6% | -0.02 (-0.13 to +0.09) | no |
| trees | a penalty on large steps | 50.6% | -0.00 (-0.14 to +0.13) | no |
