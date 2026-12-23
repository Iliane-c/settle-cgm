# Hidden behind normal blood tests
**What could reveal a poor response to sugar when HbA1c and fasting glucose are both normal?**

Iliane Chikhaoui, independent researcher, France. Summary of 23 December 2026. All results are exploratory.

## The problem
Diabetes is usually looked for with HbA1c and fasting glucose. Some people pass both tests and still have a high glucose 2 hours after a sugar drink. In a US national survey, about 1 in 14 adults with normal tests is in this case (7.3%, 6.4 to 8.2%). The sugar test that finds them takes over 2 hours and is rarely done. We ask whether something simpler could reveal them.

## Two candidates
**1. Fasting insulin.** Often proposed as an early warning sign.
**2. A glucose sensor worn for a few days.** It sees daily life, not one morning.

Both are judged the same way: what do they add to what a doctor already knows (age, body mass index, fasting glucose, HbA1c)?

## What we found
| Candidate | Data | People | Adjusted link with the 2-hour glucose |
|---|---|---|---|
| Fasting insulin | NHANES 2005 to 2016 | 4,519 | 0.12 (0.09 to 0.15) |
| Sensor, mean glucose | Hall et al. 2018 | 38 | 0.34 (-0.01 to 0.62) |

*Rank correlation from 0 (no link) to 1, with 95% interval.*

- **Insulin adds little.** The link is real but small. For finding hidden cases, the gain is 0.001 on the AUROC (-0.009 to 0.011). It stayed below 0.02 in every variant tested, while the same method clearly saw the effect of age (0.063).
- **The share of people with "high insulin" depends on the definition.** From 9% to 27% of adults with normal tests, according to the cutoff.
- **The sensor looks more promising, but is not proven.** With 38 people, the interval includes zero.

## What is missing
One cohort with a sensor, a laboratory sugar test and enough people with normal blood tests. About 240 are needed if the true link is half the one first seen. The Maastricht Study is the best fit we have found.

## What we propose
One question, one main test, decided in advance:
- **People:** normal HbA1c and fasting glucose, at least 3 complete sensor days.
- **Sensor measure:** mean glucose, chosen because it is the most stable from day to day (0.74 on a scale of 0 to 1), not because it gives the best result.
- **Main test:** does it add to age, body mass index, fasting glucose and HbA1c?
- **Three possible answers, all published:** adds, adds little or nothing, undetermined.
- **Checked in advance:** in simulations on real survey data, the test gives a false alarm in about 2% of studies. With 240 people it finds a link of 0.19 in 81% of them.

The plan will be registered publicly before any data arrive. The code is written, tested and can run at the data owner's site, so that no personal data need to leave it.

## Why it matters
Glucose sensors are now sold to people without diabetes. It is not clear what they add to a normal blood test. A yes would open a simple way to look for early trouble. A no would spare many people an unnecessary device.

## Limits
Small sensor sample from one city. One moment in time: we do not show that these people later develop diabetes. The survey weights are not used in the figures of the table. The sugar test changes from day to day: we estimate that a second test would confirm about half of the hidden cases, or a little less.

## What we are looking for
A researcher willing to guide the project, and access to a suitable cohort.
