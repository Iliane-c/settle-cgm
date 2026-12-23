# What a compensation model predicts for a glucose sensor

Model prediction only, no participant data. Code: `src/settle/compensation.py`, `scripts/module6_model.py`. Tests: `tests/test_compensation.py`.

## Question
In people whose HbA1c and fasting glucose are normal, how much of the sensor's blind spot is explained by the pancreas compensating for resistance, and what should we expect from fasting insulin?

## What is already known (do not claim as new)
- In the beta-cell, insulin and glucose model of Karin et al. 2016 ([doi:10.15252/msb.20167216](https://doi.org/10.15252/msb.20167216)), a change in insulin sensitivity is compensated by beta-cell mass, so the glucose response to a meal stays the same. The authors note that their evidence on insulin comes from group averages.
- A structural-identifiability analysis showed that, without measuring insulin and beta-cell mass, insulin sensitivity cannot be recovered from glucose alone in such models ([PMC5724898](https://pmc.ncbi.nlm.nih.gov/articles/PMC5724898/)). Read from the search summary, not the full text.
- Sugimoto et al. propose an equation that links glucose intake and glucose trajectory to a regulatory-capacity vector ([medRxiv, not peer reviewed](https://www.medrxiv.org/content/10.1101/2025.09.30.25337012v2.full)). It does not claim to see compensated resistance.

So the idea that exact compensation hides resistance from glucose is not new. The new part is the quantitative question for real, imperfect compensation and for people selected by normal blood tests.

## Method
Virtual people with different insulin sensitivity. Compensation is a single number k: beta-cell mass is multiplied by (reference sensitivity / own sensitivity) to the power k. At k = 1 compensation is exact, at k = 0 there is none. Each person also has scatter that beta cells do not compensate (liver glucose production, meal size, sensor error, HbA1c not explained by glucose, lab noise). The least sensitive third counts as resistant. We keep people with HbA1c below 5.7% and fasting glucose below 100 mg/dL and ask how well mean sensor glucose and fasting insulin separate resistant from sensitive people (AUROC, and the share of resistant people found when 90% of sensitive people are left alone).

All spreads are assumptions chosen here, not measurements. They are listed at the top of `compensation.py`.

## Result (6000 virtual people per row)
| k | Sensor AUROC, everyone | Sensor AUROC, normal tests | Insulin AUROC, normal tests | Resistant found by sensor | Chance of 3 of 11 or fewer in a Hall-sized study |
|---|---|---|---|---|---|
| 0 | 0.94 | 0.87 | 0.85 | 53% | 0.11 |
| 0.5 | 0.83 | 0.76 | 0.91 | 34% | 0.38 |
| 0.75 | 0.71 | 0.65 | 0.93 | 19% | 0.68 |
| 1 | 0.51 | 0.51 | 0.94 | 10% | 0.90 |

![Model prediction](../../results/module6_model.png)

1. The better the compensation, the less the sensor sees, down to chance at exact compensation.
2. Fasting insulin behaves the other way: it gets better as compensation improves. In this model the sensor and insulin cross at a low k, near 0.1.
3. Keeping only people with normal blood tests lowers the sensor AUROC by 0 to 0.08 depending on k. Compensation, not the selection, does most of the work.
4. A sensor-and-insulin comparison in people with normal blood tests therefore has a clear prediction: if compensation is good, insulin should find resistant people that the sensor misses.

## Does it depend on the assumed spreads?
At k = 0.5 and k = 1, halving or doubling all scatter (file `results/module6_assumptions.csv`):

| Scatter | Sensor AUROC, k = 0.5 | Sensor AUROC, k = 1 | Insulin AUROC, k = 0.5 | Insulin AUROC, k = 1 |
|---|---|---|---|---|
| x 0.5 | 0.87 | 0.51 | 0.97 | 0.98 |
| x 1 | 0.76 | 0.51 | 0.91 | 0.94 |
| x 2 | 0.64 | 0.51 | 0.80 | 0.84 |

The ordering (insulin above sensor when compensation is good, sensor near chance at k = 1) holds in every row. The sizes of the numbers do not carry over to real people.

## Contact with data (exploratory, Hall et al. 2018, same people as module 1)
- Sensor mean AUROC is 0.78 in all 41 people (19 resistant) and 0.75 in the 29 with normal blood tests (11 resistant): the selection effect is small here, as in the model.
- Finding 3 of 11 or fewer has a chance of 0.11 at k = 0, 0.38 at k = 0.5 and 0.90 at k = 1. The Hall result therefore cannot tell which k is true. It rules out none of the values.
- Earlier result in the same cohort (module 4): fasting insulin found 5 of 9 resistant people and the sensor 1 of 9. This points the way the model predicts, with very wide uncertainty.

## What this does not show
- It is a model with chosen scatter, not a measurement of real compensation.
- Fasting glucose is not used as a predictor here because insulin resistance is defined from insulin and glucose in real data.
- Beta-cell mass is fixed per person, so slow changes over months are not simulated.

## Test that would count
In a cohort with a clamp or SSPG, fasting insulin and a sensor, among people with normal blood tests: the model predicts that insulin finds more resistant people than the sensor does. The plan for the confirmation cohort is in `preregistration.md` (H3 uses the disposition index). Insulin is not in that cohort, so a cohort with fasting insulin, such as the Kobe data, is needed for this test.
