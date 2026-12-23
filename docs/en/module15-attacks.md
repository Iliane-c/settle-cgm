# Module 15: attacking our two main results

Exploratory. List written 23 December 2026 before running it. All attacks are reported, whatever they show.

## Result 1 (module 13): insulin adds almost nothing to known facts
Known facts: age, sex, body mass index, fasting glucose, HbA1c. Outcome: 2-hour glucose of 140 mg/dL or more. NHANES 2005 to 2016.

| Attack | Why |
|---|---|
| Other limits for the outcome: 120 and 160 mg/dL | 140 is a convention |
| Outcome as a continuous value | A yes or no loses information |
| Under 40, 40 and over | In children, insulin was reported to help |
| Body mass index below 30, 30 or more | Insulin could matter in people who are not obese |
| Curved effect of insulin (log, square, cube) | A straight line could hide a real effect |
| One insulin assay only (2013 to 2016) | Three assays were converted to one scale |
| 20 other random splits | The result should not depend on one split |
| **Positive control:** gain from age, measured the same way | If the method cannot see a useful measure, its "no" means nothing |

Rule: result 1 is solid if insulin stays below a gain of 0.02 (point estimate) in every attack and the positive control is seen (whole interval above 0).

## Result 2 (module 14): a sensor follows the response to sugar
Hall et al., 38 people with normal blood tests, Spearman of the 95th percentile with 2-hour glucose.

| Attack | Why |
|---|---|
| Remove the day with the highest peak of each person | A sugar drink taken while wearing the sensor would create the link |
| Remove the 3 people at 140 or more | A few people could create the link |
| Leave out one person at a time | Same |
| Adjust for age, body mass index, fasting glucose, HbA1c (partial correlation of ranks) | The sensor may only repeat what is known |

Rule: result 2 is solid if the whole interval stays above 0 in every attack.

# Results (23 December 2026)

## Result 1: holds by its rule, but its wording must be softened
| Attack | People | Gain from insulin |
|---|---|---|
| Main (module 13) | 4,517 | 0.001 (-0.009 to 0.011) |
| Outcome 120 / 160 | 4,517 | 0.007 (-0.002 to 0.016) / -0.004 (-0.013 to 0.005) |
| Under 40 / 40 and over | 2,339 / 2,178 | -0.006 (-0.022 to 0.009) / 0.001 (-0.021 to 0.023) |
| Body mass index below 30 / 30 or more | 3,379 / 1,138 | -0.004 (-0.012 to 0.003) / 0.018 (-0.023 to 0.058) |
| Curved effect | 4,517 | 0.018 (-0.004 to 0.040) |
| One assay, 2013 to 2016 | 1,439 | 0.011 (-0.017 to 0.039) |
| Continuous outcome (gain in R2) | 4,517 | 0.010 (0.004 to 0.016) |
| 20 other splits | 4,517 | from 0.000 to 0.003 |
| **Positive control: age** | 4,517 | **0.063 (0.031 to 0.096)** |

Every point estimate is below 0.02 and the method does see age. But:
- the gain with a curved effect is close to the limit, and its interval goes up to 0.04;
- with a continuous outcome, insulin adds a real but tiny 1% of explained variance.

So: "fasting insulin adds little", not "nothing".

## Added after the fact: the shape
Observed hidden cases divided by those expected from the known facts, by fifth of insulin: 1.11 (0.90 to 1.31), 0.85, 0.73 (0.51 to 0.95), 0.85, 1.42 (1.25 to 1.59). The risk is lowest in the middle and highest in the top fifth. People in the top fifth have 42% more hidden cases than their age, weight and tests suggest. Tested in module 16.

## Result 2: holds
**Softened by [module 18](module18-measure-and-days.md):** with the sensor mean and the interval of the plan, the adjusted link is 0.34 (-0.01 to 0.62), undetermined.

| Attack | People | Correlation |
|---|---|---|
| Main (module 14) | 38 | 0.53 (0.24 to 0.76) |
| Without each person's highest day | 37 | 0.51 (0.19 to 0.74) |
| Without the 3 people at 140 or more | 35 | 0.46 (0.12 to 0.75) |
| Adjusted for known facts | 38 | 0.37 (0.04 to 0.68) |
| One person left out | 37 | from 0.49 to 0.61 |

Hall et al. also write that the clinic tests were usually done without the sensor (https://pmc.ncbi.nlm.nih.gov/articles/PMC6057684/). The adjusted interval nearly touches 0: 38 people remain too few to say how much the sensor adds.
