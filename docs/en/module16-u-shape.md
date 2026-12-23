# Module 16: is the risk lowest in the middle?

Written 23 December 2026, after module 15 showed a U shape in NHANES 2005 to 2016 and before looking for it in NHANES III phase 1.

## Why it matters
Two opposite problems could hide behind normal blood tests: a lot of insulin because the body resists it, or little insulin because the pancreas releases less. A straight line through both would show almost nothing, as in module 13.

## Test
Logistic model for a 2-hour glucose of 140 or more, with the known facts (age, sex, body mass index, fasting glucose, HbA1c), log insulin, and the square of log insulin (centred on the mean, one unit = one standard deviation). A positive coefficient for the square means a U shape. Interval: jackknife over sampling units.
- NHANES 2005 to 2016: where the idea came from. Shown for size only.
- NHANES III phase 1, ages 40 to 74: the test.

Rule: "seen again" if the whole interval in NHANES III phase 1 is above 0. Only 98 cases, so a real effect can easily be missed.

# Results (23 December 2026)
| Data | People | Cases | Curve (above 0 = U shape) |
|---|---|---|---|
| NHANES 2005 to 2016 (idea) | 4,517 | 397 | 0.14 (0.07 to 0.20) |
| NHANES III, phase 1 (test) | 605 | 98 | 0.06 (-0.11 to 0.24) |

**By the rule: not seen again.** The interval in NHANES III includes 0. It also includes 0.14, so the U shape is not excluded: the test was too small. In thirds of insulin, the older survey rises slowly (0.82, 1.05, 1.14) and shows no dip in the middle.

The U shape stays an idea. It fits studies in Asia where poor insulin release, or low fasting insulin, goes with high glucose after sugar: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4693016/ and https://pubmed.ncbi.nlm.nih.gov/16990663/.
