# Module 23: would our hidden cases still be cases on another day?

Exploratory. Rules written 23 December 2026, before the calculations.

## Why
A hidden case is defined by one sugar test. This test changes a lot from day to day in the same person. Some hidden cases may only have had a bad day. This attacks the definition used in modules 10, 13, 15, 16, 20, 21 and 22.

## What is published
| Measure | Variation within a person | Source |
|---|---|---|
| **2-hour glucose** | **16.7% (15.0 to 18.3)** | [Selvin 2007](https://doi.org/10.1001/archinte.167.14.1545), repeated tests in NHANES III |
| 2-hour glucose | 13.8% | [ADDITION, Denmark](https://pubmed.ncbi.nlm.nih.gov/18082284/) |
| Fasting glucose | 5.7% | Selvin 2007 |
| HbA1c | 3.6% | Selvin 2007 |

## Method
- NHANES 2005 to 2016, normal tests, survey weights.
- Each measured value = usual level of the person x variation of the day (log scale, bell curve).
- The spread of usual levels is estimated from the measured values with no assumed shape (maximum likelihood, EM algorithm).
- From there: chance that a second test is also 140 or more, share of hidden cases whose usual level is 140 or more, share of all people whose usual level is 140 or more.
- Variation of 16.7% (main), 13.8% and 20%.
- **Ceiling:** the best AUROC that a perfect measure of the usual level could reach against one single test. Modules 13 and 21 must be read against this ceiling, not against 1.

## Rules (at 16.7%)
- "Hidden cases mostly last": the lower limit of the chance of a second positive test is above 50%.
- "Hidden cases are mostly a bad day": the upper limit is below 50%.
- Otherwise undetermined.

## Check of the method
In everyone without known diabetes, the same model predicts how many people with 140 to 199 stay between 140 and 199 on a second test. Published: 33 to 48% ([AHRQ review](https://www.ncbi.nlm.nih.gov/sites/books/NBK11923/)). If the prediction is far outside, the model is wrong and the result is not used.

# Results (23 December 2026)
![Module 23](../../results/module23_second_test.png)

4,550 people with normal tests.

| Day-to-day variation | Second test also 140 or more | Usual level 140 or more, among hidden cases | Usual level 140 or more, everyone | Best possible AUROC |
|---|---|---|---|---|
| 13.8% | 52% (47 to 58) | 54% (40 to 67) | 6% (4 to 8) | 0.96 |
| **16.7% (main)** | **44% (39 to 50)** | 46% (31 to 62) | 5% (3 to 8) | 0.94 |
| 20% | 36% (31 to 41) | 37% (24 to 50) | 5% (3 to 7) | 0.90 |

**By the rule:** most hidden cases would not be found again on a second test. The upper limit is 49.5%, so the rule is met by very little, and it is not met with a variation of 13.8%. The safe wording: **about half of the hidden cases, or a little less, would be confirmed.**

The value of the first test matters: at 140 the chance of a second positive test is 29%, at 160 45%, at 180 57%, at 200 68%.

**Check of the method.** The model predicts that 48% of people with 140 to 199 stay there on a second test. Published: 33 to 48%. Inside, at the upper edge. Real tests may be a little less stable than the model says.

## What this changes
1. **The number.** "7% of adults with normal tests are hidden cases" describes one test. For a lasting problem, it is about 5% (3 to 8).
2. **Modules 20 and 22.** Hidden cases are a mix of lasting and one-day cases. A real extra risk would look smaller than it is. This can hide an effect. It does not prove that there is one.
3. **Modules 13 and 21.** The noise of the test does **not** explain why known facts find these people so badly: a perfect measure would still reach an AUROC of about 0.94, and known facts reach 0.67.
4. **Plan version 2.** It already uses the 2-hour glucose as a continuous value, which loses less than a cutoff. The noise still lowers every link. If a cohort has two sugar tests per person, their mean should be used. To be asked before registration.

## Limits
- The variation comes from everyone in NHANES III. It may differ in people with normal tests.
- The same relative variation is assumed for all levels.
- Fasting glucose and HbA1c also vary from day to day. Some people would move in or out of "normal tests". Not modelled.
- The model gives 7.8% of people at 140 or more, the data 7.4%: a small misfit.
