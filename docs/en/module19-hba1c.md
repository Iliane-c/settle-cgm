# Module 19: is HbA1c itself a good test?

Exploratory. Rules written 23 December 2026, before the calculations. So far HbA1c was used to choose people and never judged.

## Two different questions
1. **Does it find a poor response to sugar today?** Judged against the 2-hour glucose, a different measure from both HbA1c and fasting glucose.
2. **Does it say something about the future?** Judged against deaths over the years that follow.

A test can be poor for the first and good for the second.

## People
NHANES adults without known diabetes, survey weights, intervals by jackknife over sampling units. Question 1: 2005 to 2016 (sugar drink). Question 2: 2005 to 2018, deaths up to the end of the public follow-up.

## Calculations
1. Share of people with a 2-hour glucose of 200 or more (diabetes by this test), and of 140 or more, found by: HbA1c 6.5, fasting glucose 126, HbA1c 5.7, fasting glucose 100, either of the last two. Also the share of the others alerted.
2. Ranking (AUROC) of HbA1c, fasting glucose and age for a 2-hour glucose of 140 or more. Gain of each when added to age, sex and body mass index, on people not used to fit the model.
3. Deaths: Cox model with age as time scale, sex, body mass index, smoking. Classes of HbA1c (below 5.0, 5.0 to 5.6 as reference, 5.7 to 6.4, 6.5 or more) and of fasting glucose (below 100 as reference, 100 to 125, 126 or more), together in the same model.

## Rules
- "HbA1c 6.5 misses most cases": the upper limit of the share found (2-hour glucose of 200 or more) is below 50%.
- "HbA1c does better or worse than fasting glucose": the interval of the difference in AUROC excludes 0.
- "HbA1c says something about the future beyond fasting glucose": the interval for HbA1c 6.5 or more is above 1 in the common model.

## Already known
- NHANES 2005 to 2010: HbA1c 6.5 finds 28% of people with a 2-hour glucose of 200 or more, and 43% of those with a fasting glucose of 126 or more. https://pmc.ncbi.nlm.nih.gov/articles/PMC4997021
- ARIC, 11,092 adults: HbA1c predicts heart disease and death better than fasting glucose, with a J-shaped curve for death. https://pubmed.ncbi.nlm.nih.gov/20200384/

So this module checks known facts on our data. It is not presented as new.

# Results (23 December 2026)
![Module 19](../../results/module19_hba1c.png)

## Today
10,409 people. 717 have a 2-hour glucose of 200 or more, 2,527 have 140 or more.

| Test | Finds, 200 or more | Others alerted | Finds, 140 or more | Others alerted |
|---|---|---|---|---|
| HbA1c 6.5 | **29% (25 to 34)** | under 1% | 9% | under 1% |
| Fasting glucose 126 | 43% (39 to 47) | 1% | 15% | 1% |
| HbA1c 5.7 | 76% (72 to 80) | 21% | 51% | 18% |
| Fasting glucose 100 | 92% (89 to 94) | 42% | 76% | 36% |
| HbA1c 5.7 or glucose 100 | 96% (94 to 98) | 49% | 83% | 44% |

Ranking for 140 or more (AUROC): HbA1c 0.725, fasting glucose 0.774, age 0.705. Difference between HbA1c and fasting glucose: -0.049 (-0.068 to -0.030). Added to age, sex and body mass index, HbA1c gains 0.031 (0.023 to 0.039) and fasting glucose 0.068 (0.058 to 0.079). Once fasting glucose is known, HbA1c gains 0.003 (0.001 to 0.006).

**By the rules:** HbA1c 6.5 misses most cases. HbA1c ranks people less well than fasting glucose.

Check added after the results, with the same share of people alerted (fasting glucose about 106 in place of 100): HbA1c finds 76%, fasting glucose 82%, difference 6 points (1 to 11). The advantage is real but modest.

## Later
14,183 people, 1,272 deaths, median follow-up 7.5 years. Risk of death compared with a normal value:

| | Both tests together | Each test alone (added after the results) |
|---|---|---|
| HbA1c below 5.0 | 1.43 (1.00 to 2.06) | 1.45 (1.02 to 2.06) |
| HbA1c 5.7 to 6.4 | 0.99 (0.84 to 1.18) | 1.04 (0.89 to 1.21) |
| HbA1c 6.5 or more | 0.86 (0.56 to 1.32) | 1.26 (0.91 to 1.73) |
| Fasting glucose 100 to 125 | 1.02 (0.87 to 1.19) | 1.00 (0.86 to 1.17) |
| Fasting glucose 126 or more | 1.73 (1.16 to 2.56) | 1.60 (1.18 to 2.18) |

**By the rule:** not shown that HbA1c says something about death beyond fasting glucose. It is not shown to be useless either: 81 deaths only at 6.5 or more, and wide intervals. ARIC, followed for about twice as long, found the opposite. Our result does not overturn it.

The higher risk with a low HbA1c agrees with the J-shaped curve of ARIC. A low value may reflect another illness or a blood disorder, not good health.

Neither test shows a higher risk of death in the prediabetes range here.

## Limits
- Fasting and 2-hour glucose are measured the same morning, by the same method. This favours fasting glucose.
- The 2-hour glucose varies from one day to another and was measured once. It is not a perfect reference.
- Deaths from any cause only. No data here on kidneys or later diabetes. For the eyes, see [module 22](module22-eyes.md): HbA1c does best there.

## Reading
HbA1c is practical (no fasting) and rarely wrong when high. A normal value does not rule out a problem. This is why the project looks at people with normal tests.
