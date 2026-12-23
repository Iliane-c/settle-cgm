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
