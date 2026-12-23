# Module 20: does the hidden problem matter?

Exploratory. Rules written 23 December 2026, before the calculations. The number of deaths in the group has not been looked at.

## Why
We look for people whose HbA1c and fasting glucose are normal and whose glucose is 140 mg/dL or more 2 hours after sugar. If they run no higher risk later, finding them is of little use. The project assumes that they matter. This module can prove the assumption wrong.

## People
NHANES 2005 to 2016, normal tests, no known diabetes, sugar drink, known smoking status, linked deaths. Survey weights of the sugar drink, intervals by jackknife over sampling units.

## Calculations
Cox model, age as time scale, adjusted for sex, body mass index and smoking.
1. **Main:** hidden cases (140 or more) against the others.
2. 2-hour glucose as a continuous value, per 20 mg/dL.
3. Attacks on the main result: also adjusted for fasting glucose, HbA1c and insulin; without deaths of the first 2 years (an illness already there could raise glucose); people of 40 and over.
4. For comparison, the same model in people with abnormal tests: 140 or more against below 140.

## Rules
- "They run a higher risk": the whole interval of the main result is above 1.
- "A large extra risk is excluded": the upper limit is below 1.5.
- Otherwise undetermined.
- An association does not show that the glucose causes the deaths, nor that treating it would help.

# Results (23 December 2026)
![Module 20](../../results/module20_does_it_matter.png)

4,507 people with normal tests, 396 hidden cases, median follow-up 8.8 years. 247 deaths, 70 among hidden cases.

| | People | Deaths | Risk of death |
|---|---|---|---|
| **Main: 140 or more against below** | 4,507 | 247 | **1.42 (0.96 to 2.11)** |
| Also adjusted for fasting glucose, HbA1c, insulin | 4,507 | 247 | 1.53 (1.06 to 2.20) |
| Without the first 2 years | 4,468 | 208 | 1.59 (1.01 to 2.50) |
| 40 and over | 2,173 | 228 | 1.46 (0.97 to 2.21) |
| Per 20 mg/dL of 2-hour glucose | 4,507 | 247 | 1.10 (1.01 to 1.21) |
| Abnormal tests: 140 or more | 5,884 | 736 | 1.21 (0.98 to 1.48) |

**By the rule: undetermined.** The main interval starts at 0.96. It is not allowed to choose, afterwards, the variants whose interval is above 1.

## Reading
- Every variant points the same way, from 1.42 to 1.59, and the size does not shrink when more facts are added.
- Hidden cases are older (median 49 years against 38). Age is accounted for in the model.
- Independent studies agree:
  - Guangzhou, 12,258 older adults with normal fasting glucose: a high 2-hour glucose alone goes with 43% more deaths. https://academic.oup.com/jcem/article/105/3/e181/5611199
  - Two European cohorts: men with a 2-hour glucose of 140 or more, among those without diabetes by fasting glucose and HbA1c, 1.35 (1.03 to 1.78). https://cris.maastrichtuniversity.nl/en/publications/two-prospective-studies-found-that-elevated-2-hr-glucose-predicte/
- So the idea that hidden cases matter is plausible and supported elsewhere. It is not proven by our data alone, and it is not new.

## Limits
- 70 deaths only among hidden cases. One sugar test per person, whose result changes from day to day.
- Not accounted for: physical activity, education, blood pressure, other illnesses. Low physical activity or illness can raise the 2-hour glucose and the risk of death.
- Nothing here shows that finding or treating these people would help them.

**Added after [module 22](module22-eyes.md):** the eyes of hidden cases show no sign of more damage (few people). The idea that hidden cases matter stays open.
