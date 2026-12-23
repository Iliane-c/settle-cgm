# Module 10: is high insulin behind normal tests a warning, or harmless?

Plan written 23 December 2026, after module 8 and before any glucose drink value was looked at (only the column names of the files were read). Step 5 of the [architecture](architecture.md).

## Why
Module 8 could not say if people with normal blood tests and high insulin die earlier. A closer sign of trouble exists in the same survey: glucose 2 hours after a sugar drink (oral glucose tolerance test), measured from 2005 to 2016. At 140 mg/dL or more, the body fails to clear sugar although both usual tests are normal.

## People
As in module 8: adults 20 or older, no known diabetes, not pregnant, HbA1c below 5.7%, fasting glucose below 100 mg/dL. In addition: a 2-hour glucose value and a positive weight for this test. Insulin on the Tosoh scale. Survey weights of the glucose drink subsample.

## Main question
Is a 2-hour glucose of 140 or more commoner when insulin is 10 uU/mL or more than when it is lower? Result: the two weighted shares and their difference, with 95% interval (jackknife over sampling units).

## Second question
Which measure ranks these hidden cases best? Weighted AUROC for fasting insulin, body mass index, age, fasting glucose and HbA1c. The comparison that matters: insulin minus body mass index, since body mass index is free.

## Third question
If insulin of 10 or more raised an alert, what share of the hidden cases would it find, and what share of the others would be alerted for nothing?

## What would count against our idea
- No difference in the main question: high insulin behind normal tests is not a sign of a failing response.
- Insulin no better than body mass index or age: measuring it adds little for this purpose.

## Limits known in advance
- One moment in time. It shows what goes together, not what comes first.
- The 2-hour value varies from day to day in the same person.
- High fasting insulin and high 2-hour glucose are both related to insulin resistance, so a link is expected. The size matters, not its existence.

# Results (23 December 2026, plan above unchanged)
4,517 people with normal blood tests, 397 with a 2-hour glucose of 140 mg/dL or more ("hidden cases").

**Main.** Hidden cases: 12% (9 to 14%) with insulin of 10 or more, 6% (5 to 7%) below. Difference 6 points (3 to 8). High insulin goes with about twice as many hidden cases.

**Which measure ranks them best.** All are weak: age 0.64 (0.60 to 0.68), fasting glucose 0.59, body mass index 0.58, insulin 0.57 (0.53 to 0.61), HbA1c 0.57. Insulin minus body mass index: -0.01 (-0.04 to 0.02). Insulin minus age: -0.07 (-0.13 to -0.01).

**As an alert.** Insulin of 10 or more finds 37% (31 to 44%) of hidden cases and alerts 23% of the others.

**Decision by the rule written in the plan.** One of the two results that count against our idea happened: insulin is no better than body mass index, and worse than age. For finding hidden cases at one moment, adding fasting insulin to a blood test is not supported by these data.

**Exploratory, added afterwards.** At the same weight class, high insulin still goes with more hidden cases in people with a body mass index of 30 or more (13% against 8%, difference 5 points, 2 to 9). Below 30 the difference is unclear.

## Reading (a hypothesis, not a result)
High fasting insulin may mark a pancreas that still compensates. A high 2-hour glucose marks one that begins to fail. They are two stages, so one does not find the other well. In that case the useful measure is the reserve: how much insulin the body can still add when sugar arrives, compared with what it needs. This needs insulin measured during the test, which these files do not hold.

## Close prior work to cite
- High insulin with normal glucose and HbA1c in young adults in Mumbai: 30.5% (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10186728/).
- Clinical series: 77% of people with normal glucose had some sign of insulin resistance on a wide panel (https://pmc.ncbi.nlm.nih.gov/articles/PMC4137169/).
- US adults without diabetes, all glucose levels together (https://pmc.ncbi.nlm.nih.gov/articles/PMC11601873/), and US adolescents without prediabetes (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12069839/).
- Not found after five searches: the share in US adults with both tests normal (module 8), nor this comparison of insulin with body mass index and age. The searches read abstracts and summaries.
