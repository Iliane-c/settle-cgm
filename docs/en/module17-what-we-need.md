# Module 17: what do we need to settle the sensor result?

Written 23 December 2026. A calculation on study size, not a result about the body.

## Why
Modules 14 and 15 suggest that a sensor carries information on the response to sugar behind normal blood tests. It rests on 38 people. A new analysis of the same 38 people cannot settle it. How many are needed, and who has them?

## Method
Two questions, each with the effect seen in Hall et al., then three quarters and half of it, because first results are often too large.
1. Does the sensor add to age, body mass index, fasting glucose and HbA1c? (0.37 in Hall)
2. Does the sensor follow the 2-hour glucose better than fasting glucose does? (0.25 in Hall)

Question 1 uses the Fisher approximation for a rank correlation. Question 2 scales the interval of module 14 to the new size.

## Results
| Question | True effect | People needed (80% chance) | Kobe (64 at most) | Maastricht (about 470) |
|---|---|---|---|---|
| 1. Adds to known facts | 0.37 | 61 | 82% | 100% |
| | 0.28 | 107 | 56% | 100% |
| | 0.19 | 239 | 28% | 98% |
| 2. Beats fasting glucose | 0.25 | 233 | 31% | 98% |
| | 0.19 | 413 | 20% | 85% |
| | 0.12 | 929 | 11% | 51% |

![Module 17](../../results/module17_what_we_need.png)

**Reading.** A cohort of about 240 people with normal blood tests is needed. Kobe can only confirm question 1 if the effect is as large as in Hall. Maastricht can answer question 1 even if the effect is half as large.

## The cohorts
| Cohort | Sensor and sugar drink | Limit |
|---|---|---|
| **Maastricht Study** | 851 people with a sensor and a laboratory sugar test, 470 with normal glucose metabolism ([Foreman 2020](https://doi.org/10.1089/dia.2019.0385)) | External requests: 5,000 euros without VAT, in collaboration with a member of the management team ([procedure, 2023](https://www.demaastrichtstudie.nl/sites/maastrichtstudie/files/2023-07/Procedure%20Data%20Materials_2023_V1AW.pdf)) |
| **Kobe** | 64 people without known diabetes | Too small if the effect is smaller than in Hall |
| **AEGIS** | 581 people with a sensor, insulin, later diabetes | No sugar drink test found in the papers read. Answers another question: who gets diabetes later? |
| **Duke** (Singh 2025, preprint) | 116 people, 35 with normal HbA1c | The 2-hour value appears to come from the sensor itself, not from blood, so it cannot check the sensor. Data announced on PhysioNet |

Maastricht has already published how sensor measures follow the sugar test in all 851 people together. In the abstracts read, nothing is reported for people whose HbA1c and fasting glucose are both normal. To be checked with the team.

## Limits
- 470 is not the exact number we need. That group is defined with the sugar test itself. We need everyone with normal HbA1c and fasting glucose, whatever the sugar test shows. Only the team can count them.
- The effects come from 38 people and are uncertain.
