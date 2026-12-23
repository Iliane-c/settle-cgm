# Analysis plan: the blind spot of glucose sensors

Written before the analysis below was run. Not yet deposited in a public registry.

## Question
How much insulin resistance does a glucose sensor miss in people whose blood tests look normal?

## Population
Normal blood tests: HbA1c below 5.7% and fasting glucose below 100 mg/dL.
Insulin resistance: steady-state plasma glucose (SSPG) of 120 mg/dL or more.

## Data and roles
| Cohort | Role | Rule |
|---|---|---|
| Hall et al. 2018 | Development | Explore freely, report as exploratory |
| Metwally et al. 2025 | Confirmation | Do not run this analysis until this plan is deposited |

Disclosure: daily-life sensor features were already compared with SSPG in both cohorts (all glucose levels together) in the pilot. The subgroup with normal blood tests has not been analysed.

## Measures
- Primary sensor measure: mean glucose in daily life (days with at least 80% of readings, at least 3 days).
- Secondary: percentage of time above 140 mg/dL, coefficient of variation.
- Comparator: body mass index (BMI).

## Primary results
1. Share of insulin-resistant people detected by mean glucose when 90% of insulin-sensitive people are correctly left alone.
2. Area under the ROC curve (AUROC), 95% bootstrap interval. Same two numbers for BMI.

## Reading rules
- "The sensor sees it": lower bound of the AUROC interval above 0.5.
- "The sensor misses it": upper bound of the AUROC interval below 0.70.
- Otherwise: undetermined. A non-significant result is never read as blindness.

## Architecture
| Step | Content |
|---|---|
| 1. Load | One table per cohort: person, time, glucose, SSPG, blood tests, BMI |
| 2. Select | Normal blood tests |
| 3. Describe the trace | Primary and secondary measures, frozen above |
| 4. Measure the blind spot | Detection share and AUROC, sensor against BMI |
| 5. Check | Other SSPG cut-off (150), shuffled labels, each sensor model separately |
| 6. Confirm | Same code, unchanged, on the second cohort |

## Limits
One sensor model per cohort, small samples, and a cut-off on a continuous measure.
