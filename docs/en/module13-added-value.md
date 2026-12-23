# Module 13: what does insulin add to what a doctor already knows?

Exploratory. Plan written 23 December 2026 before running it. It comes from a pattern seen twice (modules 10 and 12): once body weight is known, little seems left for fasting insulin.

## Question
Among people with normal HbA1c and fasting glucose, a doctor already knows age, sex, body mass index and the exact values of both tests. Does fasting insulin help find those whose glucose is 140 mg/dL or more 2 hours after a sugar drink?

## Method
- Logistic model with the five known facts, then the same with fasting insulin (log scale, no cutoff). Survey weights.
- Measure: gain in AUROC, on people not used to fit the model (10 groups made of whole sampling units, fixed seed). Interval: jackknife over sampling units.
- Two datasets: NHANES 2005 to 2016 (module 10) and NHANES III phase 1 (1988 to 1991, ages 40 to 74).

## Reading rule, fixed now
A gain below 0.02 is considered too small to matter. This limit is a choice.
- "Adds little": the whole 95% interval is below 0.02.
- "Adds": the whole interval is above 0.
- Otherwise undetermined. If both are true, the gain is real but too small to matter.

# Results (23 December 2026)
**Softened by [module 15](module15-attacks.md):** insulin adds little, not nothing. With a curved effect the gain is 0.018 (-0.004 to 0.040).

| Data | People | Hidden cases | AUROC, known facts | Gain from insulin | Gain if weight is unknown |
|---|---|---|---|---|---|
| NHANES 2005 to 2016 | 4,517 | 397 | 0.67 (0.62 to 0.71) | 0.001 (-0.009 to 0.011) | 0.015 (-0.008 to 0.039) |
| NHANES III, phase 1 | 605 | 98 | 0.53 (0.39 to 0.66) | 0.001 (-0.15 to 0.15) | 0.02 (-0.11 to 0.16) |

**By the rule written before.** In NHANES 2005 to 2016, insulin **adds little**: the whole interval is below 0.02. In NHANES III phase 1 the result is undetermined, the sample is too small.

## Reading
- For this purpose, fasting insulin tells a doctor almost nothing new once weight, age, sex and the two usual tests are known.
- The known facts are not good either: 0.67. Nothing measured in a fasting state finds these people well. The problem appears after sugar, so it may have to be looked for after sugar: a sugar drink, or a glucose sensor worn during meals.
- This result has no arbitrary insulin cutoff, unlike module 8.

## Limits
- One outcome at one moment. Insulin could still help predict diabetes years later.
- The limit of 0.02 is a choice.
- Module 10 used the same people, so this is not an independent confirmation of it.

## Close prior work
- In children, insulin added to body mass index and glucose for predicting adult diabetes: https://pmc.ncbi.nlm.nih.gov/articles/PMC7576414/. This is evidence on the other side and must be cited.
- For insulin resistance measured by a clamp, body mass index (AUROC 0.75) did as well as fasting insulin (0.74): https://journals.sagepub.com/doi/10.1177/193229681300700112.

## What a confirmation would need
A cohort never used here, with normal tests, body mass index, insulin and a sugar drink test, and at least a few hundred hidden cases. NHANES III phase 2 is too small for this (intervals of about 0.15 on each side in phase 1). NHANES 2021 to 2023 has no sugar drink test. To be searched.
