# Module 22: do hidden cases already have damage in the eyes?

Exploratory. Rules written 23 December 2026, before the eye files were downloaded.

## Why
Module 20 used deaths, which have many causes. Small damage in the retina is closer to glucose. It is also the damage that was used to choose the limit of 6.5% for HbA1c.

## Data
NHANES 2005 to 2008, ages 40 and over, no known diabetes, sugar drink. Photographs of the retina, read by graders who did not know who had diabetes (file OPXRET). Blood pressure (file BPX), because it also damages the retina.

## How many people (counted before any eye data)
| | People | 2-hour glucose of 140 or more |
|---|---|---|
| Normal HbA1c and fasting glucose | 720 | **116 hidden cases** |
| Everyone | 2,135 | 760 |

Some will have no readable photograph. If 80% have one and 7% of the others have damage, the smallest ratio that has an 80% chance to be seen is about **3.1** among people with normal tests, and **1.75** among everyone.

**So the first question can only see a very large effect. A result "not shown" will not mean "no damage".**

## Damage
Retinopathy level 14 or more in the worse eye (variable OPDURET), the definition used by the CDC. Level 13 (questionable) counts as no damage. Level 12 (another eye disease) is left out.

## Calculations
Logistic model, survey weights of the sugar drink, adjusted for age, sex and systolic blood pressure (mean of the readings available). Jackknife over sampling units.
1. **Hidden cases:** among people with normal tests, 140 or more against below.
2. **Which test goes best with damage?** Everyone: HbA1c, fasting glucose and 2-hour glucose, each alone, per standard deviation, then the three together.
3. Check: other limit for damage (level 20 or more, small bulges in the vessels, the most typical sign).

## Rules
- Question 1, "more damage in hidden cases": the whole interval of the odds ratio is above 1. "A large excess is excluded": the upper limit is below 3. Otherwise undetermined.
- Question 2, "this test goes with damage": the whole interval is above 1. Best test: described only, no winner is declared unless its interval alone is above 1.

## Already known
- 6.7% of US adults without diabetes have signs of retinopathy (same survey): https://pubmed.ncbi.nlm.nih.gov/31317610/
- Among 1,066 people of the 2005 to 2006 survey, damage rises from an HbA1c of about 5.5%, and HbA1c separates better than fasting glucose: https://spiral.imperial.ac.uk/entities/publication/6fd1e946-cfbd-4766-be08-7784062e9a83
- In 9.9% of people with impaired glucose tolerance and no diabetes: https://onlinelibrary.wiley.com/doi/10.1111/j.1464-5491.2007.02043.x

What we have not found in this short search: a result for people whose HbA1c and fasting glucose are both normal.

# Results (23 December 2026)
![Module 22](../../results/module22_eyes.png)

Of 2,135 people, 206 have no readable photograph, 39 have another eye disease and 21 have no blood pressure reading. 1,869 are left, 166 with damage.

## Question 1: hidden cases
| | People | With damage |
|---|---|---|
| Normal tests, below 140 | 540 | 42 (8%) |
| Hidden cases, 140 or more | 101 | 5 (5%) |

Counts without survey weights. Adjusted odds ratio: **0.71 (0.18 to 2.86)**.

**By the rule:** no sign of more damage, and an excess of 3 times or more is excluded. This is a narrow pass: the limit was 3 and the interval ends at 2.86. With the stricter definition of damage (level 20) only 3 hidden cases have damage and the interval goes up to 9.1. With 5 people, an interval is itself unreliable. The fair reading: **no sign of damage, and too few people to say more.**

## Question 2: which test goes with damage?
Odds ratio per standard deviation, everyone.

| | Alone | With the two others | Level 20, with the two others |
|---|---|---|---|
| **HbA1c** | 1.34 (1.15 to 1.57) | **1.35 (1.01 to 1.81)** | 1.74 (1.24 to 2.45) |
| Fasting glucose | 1.26 (1.05 to 1.50) | 0.88 (0.58 to 1.35) | 0.78 (0.47 to 1.28) |
| 2-hour glucose | 1.32 (1.07 to 1.61) | 1.19 (0.81 to 1.74) | 1.07 (0.68 to 1.68) |

**By the rule:** each test goes with damage. Together, only HbA1c keeps a link. It is the one that goes best with eye damage here, in agreement with an earlier study on part of the same survey (AUROC 0.71 for HbA1c, 0.65 for fasting glucose). This is not an independent confirmation: the people overlap.

None of them separates people well: AUROC 0.60 (0.55 to 0.66) for HbA1c, 0.55 for fasting glucose, 0.57 for 2-hour glucose.

## Reading
- HbA1c is weak for finding a poor response to sugar (module 19) and the best of the three for damage already there. Each test answers a different question. HbA1c reflects months of glucose, which is what small vessels receive.
- For the project, this is a result against our idea, or at least not for it. Module 20 pointed to a higher risk of death in hidden cases, without proof. The eyes show nothing. A short rise after sugar, with a normal HbA1c, may do little harm to the retina. We cannot tell.

## Limits
- One moment in time. Damage takes years, and hidden cases may be recent.
- Damage of this kind also comes from blood pressure and age. The model accounts for them only in part.
- One photograph session, one sugar test per person.
