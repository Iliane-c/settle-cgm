# Results so far

Exploratory, small samples. Nothing here is confirmed on a second cohort yet.

## Module 1: the blind spot
29 people had normal HbA1c and fasting glucose; 11 of them were insulin resistant (SSPG 120 mg/dL or more).

| Measure | AUROC (95% interval) | Resistant detected |
|---|---|---|
| Sensor mean glucose | 0.75 (0.55 to 0.91) | 3 of 11 |
| Body mass index | 0.72 (0.49 to 0.91) | 2 of 11 |

"Detected" means above a threshold that leaves 90% of insulin-sensitive people alone.

![Module 1](results/module1_blind_spot.png)

## Module 4: other measures
Each measure is compared with the sensor on the same people.

| Measure | People | Detected | Sensor, same people | AUROC (95% interval) |
|---|---|---|---|---|
| Fasting insulin | 26 | 5 of 9 | 1 of 9 | 0.78 (0.57 to 0.95) |
| Triglycerides / HDL | 29 | 3 of 11 | 3 of 11 | 0.81 (0.64 to 0.96) |
| Triglycerides | 29 | 1 of 11 | 3 of 11 | 0.77 (0.58 to 0.92) |
| Body mass index | 29 | 2 of 11 | 3 of 11 | 0.72 (0.49 to 0.91) |
| Glucose 2 h after sugar drink | 29 | 0 of 11 | 3 of 11 | 0.61 (0.39 to 0.80) |

No measure is shown to be better than the sensor: every interval of the AUROC difference includes zero.

![Module 4](results/module4_other_measures.png)

## Module 5: two sensors on the same person
10 people with normal blood tests (CGMacros, HOMA-IR instead of SSPG). Rank correlation with HOMA-IR: Dexcom 0.83, Libre 0.31. Dexcom reads a median 33 mg/dL above Libre.

![Module 5](results/module5_two_sensors.png)

## Module 6: what a compensation model predicts (simulation, no patient data)
If the pancreas compensates resistance well, a sensor should find few resistant people with normal blood tests, while fasting insulin should find more. In a model with assumed scatter, sensor AUROC falls from 0.87 (no compensation) to 0.51 (exact compensation); fasting insulin rises from 0.85 to 0.94. The Hall result (3 of 11 found) fits any degree of compensation, so it cannot tell which is true. Details, assumptions and limits: [docs/en/model-prediction.md](docs/en/model-prediction.md).

![Module 6](results/module6_model.png)

## Module 7: one insulin cutoff, many laboratories (what-if calculation)
![Module 7](results/module7_laboratories.png)

With the median disagreement between insulin assays (CV 24%), one shared cutoff finds 3 of 9 resistant people in a laboratory that reads low and 7 of 9 in one that reads high (Hall data), with 1 and 8 false alarms among 17 sensitive people. Details and limits: [docs/en/module7-one-cutoff-many-labs.md](docs/en/module7-one-cutoff-many-labs.md).

## Module 8: normal blood tests and high insulin in US adults (NHANES)
![Module 8](results/module8_population.png)

27% (24 to 30%) of adults with normal HbA1c and fasting glucose have insulin of 10 uU/mL or more. Changing only the assay moves 6% of them across the cutoff. Whether they die earlier is undetermined: hazard ratio 1.11 (0.95 to 1.30) per doubling of insulin. Plan written before opening the data: [docs/en/module8-nhanes-plan.md](docs/en/module8-nhanes-plan.md).

## Module 9: beta cells before and after diabetes (organ donors, exploratory)
![Module 9](results/module9_islets.png)

Beta cells make up 55% of endocrine cells without diabetes, 57% in prediabetes and 42% in type 2 diabetes. Details: [docs/en/module9-islets.md](docs/en/module9-islets.md).

## Module 10: is high insulin behind normal tests a warning? (NHANES)
![Module 10](results/module10_sugar_drink.png)

Among people with normal blood tests, a high glucose 2 hours after a sugar drink is twice as common with high insulin (12% against 6%). But insulin ranks these people no better than body mass index, and worse than age. This does not support adding fasting insulin to blood tests for this purpose. Plan written first: [docs/en/module10-sugar-drink.md](docs/en/module10-sugar-drink.md).

## Module 11: can we break the 27%? (exploratory)
![Module 11](results/module11_robustness.png)

The share of adults with normal tests and high insulin goes from 9% to 27% depending on the definition. Day-to-day variation of insulin changes it little (27% to 25%). A hypothesis built on one cutoff is too fragile, so the confirmation plan is being revised. Details: [docs/en/module11-robustness.md](docs/en/module11-robustness.md).

## Module 12: thirty years later (NHANES III, phase 1)
![Module 12](results/module12_thirty_years.png)

1,642 people with normal tests, 17 later deaths with diabetes on the certificate. Per doubling of insulin, hazard ratio 1.44 (0.70 to 2.94) once body mass index is known: undetermined. By the rule written before, phase 2 stays sealed. Details: [docs/en/module12-thirty-years.md](docs/en/module12-thirty-years.md).

## Module 13: what does insulin add to what a doctor already knows? (exploratory)
![Module 13](results/module13_added_value.png)

For finding people whose glucose stays high after sugar although both blood tests are normal, fasting insulin adds 0.001 (-0.009 to 0.011) to an AUROC of 0.67 reached with age, sex, body mass index and the two test values. Details: [docs/en/module13-added-value.md](docs/en/module13-added-value.md).

## Module 14: does a sensor follow the response to sugar? (exploratory)
![Module 14](results/module14_after_meals.png)

In 38 people with normal blood tests, sensor glucose follows the glucose 2 hours after a sugar drink (Spearman 0.53, 0.24 to 0.76). Fasting glucose: 0.29 (-0.08 to 0.58). That the sensor does better is not shown (difference 0.25, -0.18 to 0.67). Details: [docs/en/module14-after-meals.md](docs/en/module14-after-meals.md).

## Module 15: attacks on modules 13 and 14 (exploratory)
![Module 15](results/module15_attacks.png)

Fasting insulin adds little in every variant (point estimates below 0.02), while age, the positive control, is clearly seen (0.063). With a curved effect the gain is 0.018 (-0.004 to 0.040), so "little", not "nothing". The sensor result holds in every variant, and falls to 0.37 (0.04 to 0.68) after adjustment. Details: [docs/en/module15-attacks.md](docs/en/module15-attacks.md).

## Module 16: is the risk lowest in the middle? (exploratory)
![Module 16](results/module16_u_shape.png)

A U shape seen in NHANES 2005 to 2016 is not seen again in NHANES III phase 1 (0.06, -0.11 to 0.24), which is too small to exclude it. Details: [docs/en/module16-u-shape.md](docs/en/module16-u-shape.md).

## Module 17: what do we need to settle the sensor result? (study size)
![Module 17](results/module17_what_we_need.png)

About 240 people with normal blood tests, a sensor and a sugar test are needed if the true effect is half the one seen in 38 people. The Maastricht Study could answer. Kobe only if the effect is as large as in Hall. Details: [docs/en/module17-what-we-need.md](docs/en/module17-what-we-need.md).

## Module 18: which sensor measure, and is the planned test honest?
![Module 18](results/module18_measure_and_days.png)

The mean is the most stable sensor measure from day to day (0.74). False alarms of the planned test stay near 2%. On the same yardstick, insulin has a small link with the 2-hour glucose (0.12, 0.09 to 0.15, 4,519 people). The sensor looks better (0.34) but its interval includes 0 (-0.01 to 0.62, 38 people): undetermined. Details: [docs/en/module18-measure-and-days.md](docs/en/module18-measure-and-days.md).

## Module 19: is HbA1c itself a good test? (exploratory, checks known facts)
![Module 19](results/module19_hba1c.png)

HbA1c of 6.5 or more finds 29% (25 to 34) of people with a 2-hour glucose of 200 or more, fasting glucose of 126 or more finds 43%. At equal alerts, fasting glucose finds 6 points more (1 to 11). For later deaths, HbA1c is undetermined (1.26, 0.91 to 1.73, alone). Details: [docs/en/module19-hba1c.md](docs/en/module19-hba1c.md).

## Module 20: does the hidden problem matter? (exploratory)
![Module 20](results/module20_does_it_matter.png)

Among people with normal tests, those with 140 mg/dL or more after sugar have a risk of death of 1.42 (0.96 to 2.11), 247 deaths: undetermined by the rule. Every variant points the same way, and two independent studies agree. Details: [docs/en/module20-does-it-matter.md](docs/en/module20-does-it-matter.md).

## Module 21: who should take the sugar test? (exploratory)
![Module 21](results/module21_who_to_test.png)

Testing the 30% of people with the highest score (age, sex, body mass index, both tests) finds 54% (47 to 62) of hidden cases, with 7.5 tests for one case in place of 13.6. Insulin is not shown to help. A simple points rule did not travel to NHANES III. Details: [docs/en/module21-who-to-test.md](docs/en/module21-who-to-test.md).

## Module 22: do hidden cases already have damage in the eyes? (exploratory)
![Module 22](results/module22_eyes.png)

No sign of it: 5 of 101 hidden cases have damage against 42 of 540 others, odds ratio 0.71 (0.18 to 2.86), too few people to say more. Among the three tests, HbA1c is the only one that keeps a link with eye damage when they are taken together (1.35, 1.01 to 1.81). Details: [docs/en/module22-eyes.md](docs/en/module22-eyes.md).

## Module 23: would hidden cases still be cases on another day? (exploratory)
![Module 23](results/module23_second_test.png)

With the published day-to-day variation of the sugar test (16.7%), a second test would confirm 44% (39 to 50) of hidden cases. A lasting problem concerns about 5% (3 to 8) of adults with normal tests, not 7%. The noise of the test does not explain why known facts find them badly (best possible AUROC 0.94, reached 0.67). Details: [docs/en/module23-second-test.md](docs/en/module23-second-test.md).

## Module 24: what comes first in relapse, weight or metabolism? (exploratory)
![Module 24](results/module24_relapse.png)

Public data of the Newcastle part of DiRECT, 13 people who relapsed and 20 who stayed in remission. Before relapse, no measure clearly separates them. Weight regain from 5 to 12 months: 4.5 kg against 1.9 kg, AUROC 0.69 (0.44 to 0.91), undetermined. Fasting insulin at 5 months says nothing (0.52). Details: [docs/en/module24-relapse.md](docs/en/module24-relapse.md).
