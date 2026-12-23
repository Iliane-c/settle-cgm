# Module 21: who should take the sugar test?

Exploratory. Rules written 23 December 2026, before the calculations.

## Why
The sugar test finds the hidden cases, but it takes over 2 hours. About 1 adult in 14 with normal blood tests is a hidden case, so testing everyone means about 14 tests for one case. Can facts a doctor already has point to the right people?

## People
NHANES 2005 to 2016, normal HbA1c and fasting glucose, sugar drink, survey weights. Hidden case: 2-hour glucose of 140 mg/dL or more.

## Three ways to choose
1. **Score.** Logistic model with age, sex, body mass index, fasting glucose and HbA1c. Every person is scored by a model that did not see them (10 groups of whole sampling units).
2. **Score with insulin.** Same, plus fasting insulin with a curved effect (module 15).
3. **Points, countable by hand.** One point each, limits fixed now and not adjusted: age 50 or more, body mass index 30 or more, fasting glucose 95 or more, HbA1c 5.5 or more.

## Measures
- Share of hidden cases found when the 10, 20, 30 and 50% of people with the highest score are tested.
- Number of people to test to find one case.
- Intervals: jackknife over sampling units.
- Check on another survey: the points, unchanged, in NHANES III phase 1 (ages 40 to 74).

## Rules
- "A doctor can target the test": testing the 30% with the highest score finds at least half of the cases, and the lower limit is above 40% (chance alone gives 30%).
- "Insulin helps to choose": the interval of the difference in cases found, at 30% tested, is above 0.

# Results (23 December 2026)
![Module 21](../../results/module21_who_to_test.png)

4,517 people, 397 hidden cases, 7.3% with survey weights. Testing everyone: 13.6 tests for one case.

| People tested (highest score first) | Cases found, score | Tests for one case | Cases found, score with insulin |
|---|---|---|---|
| 10% | 23% (15 to 31) | 6.0 | 24% (13 to 35) |
| 20% | 40% (30 to 50) | 6.8 | 41% (27 to 56) |
| **30%** | **54% (47 to 62)** | **7.5** | 57% (46 to 67) |
| 50% | 71% (61 to 80) | 9.7 | 72% (62 to 83) |

**By the rules**
- A doctor **can target the test**: 30% of people tested, 54% of cases found, lower limit 47%.
- **Not shown that insulin helps to choose**: 3 points more at 30% tested (-8 to 13).

## Points counted by hand: they do not travel well
| Data | Rule | People tested | Cases found | Tests for one case |
|---|---|---|---|---|
| NHANES 2005 to 2016 | 2 points or more | 29% | 51% (45 to 58) | 7.8 (6.6 to 9.5) |
| Same, ages 40 to 74 | 2 points or more | 44% | 58% (50 to 67) | 8.6 (7.0 to 11.2) |
| **NHANES III, phase 1, ages 40 to 74** | 2 points or more | 37% | **43% (32 to 55)** | 6.7 (4.9 to 10.6) |

In the recent survey the points do almost as well as the score. In the older survey they find 43% of cases by testing 37% of people: no better than chance is shown. That sample is small (98 cases) and 15 to 25 years older, so this is a warning, not a proof of failure. **The points must not be used in practice.**

## Reading
- Choosing halves the work: about 7 or 8 tests for one case in place of 14.
- It still misses almost half of the cases. No set of fasting facts finds these people well. This is the space where a sensor could help, if it is confirmed.

## Close prior work
A tool for the same question, in people with normal fasting glucose and HbA1c, already exists for a 2-hour glucose of 200 mg/dL or more: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9492843/ (only the abstract was read). The question is therefore not new. What we add is a national sample, the limit of 140, the test of insulin, and a check on another survey.

## Limits
- One sugar test per person. Part of the "cases" would be normal on another day.
- The score was checked on people it had not seen, but from the same survey.
- Nothing here shows that finding these people improves their health.
