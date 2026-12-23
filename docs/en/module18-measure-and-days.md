# Module 18: which sensor measure, and is the test honest?

Rules written 23 December 2026, before the calculations. Already known: in Hall et al. the mean and the 95th percentile follow the 2-hour glucose equally well (0.54 and 0.53).

## Part 1. Which measure, how many days?
The measure for the confirmation is chosen on its stability from day to day, never on its link with the 2-hour glucose. Choosing on the link would favour luck.
- People with normal blood tests, complete days only, at least 3 days: Hall et al. (one sensor) and CGMacros (two sensors).
- Measures of one day: mean, 95th percentile, share of time above 140 mg/dL, standard deviation, mean from midnight to 6 am.
- Stability: share of the variation of one day that comes from differences between people (intraclass correlation). Days needed for a stability of 0.8: Spearman-Brown formula.
- **Rule:** the measure with the highest stability of one day, averaged over the three sensor data sets. If the mean is within 0.05 of the best, take the mean, the simplest.

## Part 2. Is the test honest?
The planned test is a rank correlation between the sensor and the 2-hour glucose, adjusted for age, body mass index, fasting glucose and HbA1c, with a Fisher interval.
- Real people of NHANES with normal blood tests are drawn at random (real age, tests and 2-hour glucose). Only the sensor is invented.
- No true link: the invented sensor depends on the known facts only. The test should say "link" about 2.5% of the time (upper side).
- True link of 0.19, 0.28 and 0.37: how often is it seen, with 64, 240 and 470 people?
- **Rule:** the test is kept if false alarms stay below 3.5% at every size. Otherwise it is changed before the plan is registered.

## Part 3. Same yardstick for sensor and insulin (added after parts 1 and 2, before this calculation)
Module 13 gave the gain of insulin as an AUROC, module 15 gave the sensor as a correlation. They cannot be compared. Here the planned test is applied to both: the mean of the sensor (Hall), fasting insulin (Hall), fasting insulin (NHANES, survey weights not used). No rule: description only.

# Results (23 December 2026)
![Module 18](../../results/module18_measure_and_days.png)

## Part 1: the mean
| Measure | Hall (38 people) | CGMacros, Dexcom (10) | CGMacros, Libre (10) | Average | Days for 0.8 |
|---|---|---|---|---|---|
| **Mean** | 0.71 | 0.73 | 0.77 | **0.74** | **2** |
| Night mean | 0.57 | 0.67 | 0.53 | 0.59 | 3 |
| 95th percentile | 0.58 | 0.49 | 0.65 | 0.57 | 3 |
| Time above 140 | 0.35 | 0.81 | 0.31 | 0.49 | 5 |
| Standard deviation | 0.35 | 0.31 | 0.38 | 0.34 | 8 |

By the rule, the mean is chosen. Two complete days are enough for a stability of 0.8 on average, so the minimum of 3 days is safe. This agrees with the Maastricht Study, where two days were enough for the mean (https://doi.org/10.1089/dia.2019.0385).

## Part 2: the test is honest
False alarms: 2.0% with 64 people, 2.3% with 240, 2.2% with 470. Kept by the rule.

| True link | 64 people | 240 people | 470 people |
|---|---|---|---|
| 0.19 | 27% | 81% | 98% |
| 0.28 | 54% | 99% | 100% |
| 0.37 | 81% | 100% | 100% |

These simulations agree with the formula of module 17.

## Part 3: sensor and insulin on the same yardstick
| Measure | People | Adjusted link with the 2-hour glucose |
|---|---|---|
| Sensor mean, Hall | 38 | 0.34 (-0.01 to 0.62) |
| Insulin, Hall | 35 | 0.06 (-0.31 to 0.42) |
| Insulin, NHANES | 4,519 | 0.12 (0.09 to 0.15) |

- The link of insulin is real but small. This refines module 13.
- The link of the sensor looks larger, but its interval includes 0 and also 0.12. **With 38 people we cannot say that the sensor adds to the known facts, nor that it does better than insulin.**
- Module 15 gave 0.37 (0.04 to 0.68) with the 95th percentile and a bootstrap interval. With the measure chosen on stability and the interval of the plan, the result is just undetermined. The earlier result must be read as fragile.

## Limits
Ten people only in CGMacros. The invented sensor of part 2 has a simple shape. NHANES weights are not used in parts 2 and 3. Sex is not in the known facts of the plan.
