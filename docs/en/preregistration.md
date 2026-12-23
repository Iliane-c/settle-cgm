# Preregistration: the blind spot of glucose sensors, confirmation step

Author: Iliane Chikhaoui. Written 23 December 2026, before the confirmation analysis. Template: secondary data preregistration.

## Question
When HbA1c and fasting glucose are normal, how much insulin resistance does a glucose sensor miss?

## Development result (already known, exploratory)
Hall et al. 2018: 29 people with normal blood tests, 11 insulin resistant. Mean sensor glucose: AUROC 0.75 (95% interval 0.55 to 0.91), 3 of 11 detected with 90% of sensitive people left alone.

## Confirmation data
Metwally et al. 2025, public files of github.com/aametwally/Metabolic_Subphenotype_Predictor, commit 94d6479.
14 people have normal blood tests (HbA1c below 5.7%, fasting glucose below 100 mg/dL), an SSPG value and at least 3 complete sensor days.

## What the author has already seen
- Daily-life sensor features were compared with SSPG in this cohort at all glucose levels together (pilot: 29 people, 13 resistant).
- The subgroup with normal blood tests has not been analysed. Its number of resistant people has not been counted.
- The disposition index has not been compared with any variable.
- To write this plan, the files were opened to check formats, repeated visits and the number of eligible people.
- Both cohorts come from Stanford. Overlap between participants cannot be ruled out from the public identifiers.

## Fixed handling rules
- Insulin resistance: SSPG of 120 mg/dL or more.
- Sensor day used if at least 80% of readings are present; at least 3 days.
- Sensor readings "Low" and "High" are set to 40 and 400 mg/dL.
- People with two visits: values averaged.
- BMI is published as a class only. The classes are ranked and used as the score. This differs from the development step, which used the exact BMI.
- Detection threshold: set within the cohort so that 90% of sensitive people are left alone.
- All complete sensor days are used, including days with food challenges.

## Hypotheses and reading rules
**H1 (primary). Mean sensor glucose ranks resistant above sensitive people.** AUROC with 95% bootstrap interval, and number detected.
"The sensor sees it": lower bound above 0.5. "The sensor misses it": upper bound below 0.70. Otherwise undetermined.

**H2 (secondary). BMI class or glucose 2 hours after a sugar drink does better than the sensor.** Accepted only if the 95% interval of the AUROC difference excludes zero.

**H3 (secondary). Higher sensor glucose goes with weaker beta-cell compensation.** Spearman correlation between mean sensor glucose and disposition index, all 14 people. Supported if the whole 95% interval is below zero, contradicted if wholly above, otherwise undetermined. The disposition index is derived from a glucose tolerance test, so it is not independent of glucose. Its values in missed and detected resistant people are described, not tested.

## What this sample can show
Simulation, 4,000 runs per line, assuming 5 resistant and 9 sensitive people.

| True AUROC | "Sees it" | "Misses it" | Undetermined |
|---|---|---|---|
| 0.50 | 4% | 22% | 74% |
| 0.75 | 40% | 1% | 59% |
| 0.90 | 87% | 0% | 13% |

If the truth is close to the development result, the most likely outcome is "undetermined". The result will be reported whatever it is. A larger cohort is needed for a firm answer.

## Not testable here
The public files contain no fasting insulin and no lipids. The following is therefore registered for a future cohort: among people with normal blood tests, fasting insulin ranks resistant people better than mean sensor glucose. Accepted only if the 95% interval of the AUROC difference excludes zero.

## Code
`python scripts/confirm_metwally.py <registration link>`, run once. Files are expected in `data/metwally/`. Any later change is reported as a deviation. Checksums of the code at registration are listed in `preregistration-checksums.txt`.
