# Plan version 2: does a sensor reveal what normal blood tests miss?

**Status, 23 December 2026: draft, not registered.** It becomes frozen on the day of its registration on OSF, before any data of the new cohort arrive. Author: Iliane Chikhaoui.

It replaces hypotheses A1 and A2 of [version 1](frozen-plan.md), which depended too much on the insulin cutoff ([module 11](module11-robustness.md)). The NHANES 2021 to 2023 files stay unopened.

## Question
Among people whose HbA1c and fasting glucose are both normal, does the glucose seen by a sensor in daily life tell more about the response to sugar than age, body mass index and the two normal tests already do?

## What the exploration showed
| | People | Adjusted link with the 2-hour glucose |
|---|---|---|
| Sensor mean | 38 | 0.34 (-0.01 to 0.62): undetermined |
| Fasting insulin | 4,519 | 0.12 (0.09 to 0.15): real, small |

## Cohort
A cohort never used here, with a sensor, a laboratory sugar test (75 g, 2-hour plasma glucose), HbA1c and fasting glucose.
1. **Maastricht Study** (first choice, about 470 people with normal glucose metabolism).
2. **Kobe** (64 people at most). Enough only if the effect is as large as in the exploration.

If both arrive, Maastricht decides and Kobe is reported beside it. The two are not pooled.

## People
Included: adults without known diabetes or glucose-lowering drugs, HbA1c below 5.7%, fasting glucose below 100 mg/dL, at least 3 complete sensor days (80% of readings), all variables below present. The result of the sugar test is never used to choose people. No outlier is removed. No missing value is filled in.

## Measures
- **Sensor:** mean glucose of all complete days. Chosen for its stability from day to day, not for its link with the outcome ([module 18](module18-measure-and-days.md)). If the sugar drink was taken with the sensor on, that day is removed.
- **Outcome:** plasma glucose 2 hours after the drink, as a continuous value.
- **Known facts:** age, body mass index, fasting glucose, HbA1c.

## Tests
| | Test | Decision |
|---|---|---|
| **P1 (primary, alone decides)** | Rank correlation of sensor mean and 2-hour glucose, adjusted for the known facts, 95% Fisher interval | **Adds:** whole interval above 0. **Adds little or nothing:** whole interval below 0.10. Otherwise **undetermined** |
| S1 | Rank correlation of the sensor minus that of fasting glucose, bootstrap interval | Better if the whole interval is above 0 |
| S2 | Same test as P1 for fasting insulin | Described beside P1 |

The limit of 0.10 is a choice: it is close to the link of insulin (0.12), which changed detection very little.

If P1 is "adds", the report also gives, as description: the share of people with a 2-hour glucose of 140 or more, and how many of them are in the highest tenth of the sensor mean.

## Chance to conclude
| True link | 64 people | 240 people | 470 people |
|---|---|---|---|
| 0.19 | 27% | 81% | 98% |
| 0.28 | 54% | 99% | 100% |
| 0.37 | 81% | 100% | 100% |

False alarms in simulation: 2.0 to 2.3%.

## Rules
1. `scripts/confirm_sensor.py` runs once on the new data. It refuses to run without the link of the registration. It was rehearsed on data already seen.
2. The result is published whatever it shows.
3. Any change after registration is reported as a deviation.
4. Anything else done with the new data is labelled exploratory.

## What each answer would mean
- **Adds:** a few days of sensor carry information that normal blood tests do not. Next question: does it matter for later diabetes?
- **Adds little or nothing:** the sensor mostly repeats the blood tests. Useful too, since sensors are now sold to people without diabetes.
- **Undetermined:** reported as such, with the interval.

A link does not show that a sensor should be used for screening, nor that it prevents diabetes.

## To settle before registration
- Exact number of eligible people in the cohort.
- Whether the sensor was worn during the sugar test.
- Sensor model and interval between readings.
- Whether some people took the sugar test twice. If so, the mean of both is the outcome ([module 23](module23-second-test.md)).
