# Plan for the confirmation, version 1

**Replaced on 23 December 2026 by [version 2](plan-v2-sensor.md). Kept for the record.**

**Status, 23 December 2026: draft, not registered, under revision.** [Module 11](module11-robustness.md) showed that A1 and A2 depend too much on the chosen cutoff. The confirmation data have not been opened.

Author: Iliane Chikhaoui. Written 23 December 2026. Becomes frozen when registered on OSF. After that, any change is reported as a deviation, never made silently.

## Two phases
- **Exploration (done, modules 1 to 10).** It produced the hypotheses below. Its results are reported as exploratory, whatever they show.
- **Confirmation (this plan).** Each hypothesis is tested once, on data never used to form it.

## Confirmation A: a whole population
**Data.** NHANES August 2021 to August 2023, public files. Not downloaded and not opened when this plan was written. Only the documentation pages were read (methods, variable names, file sizes).
**Why it fits.** Same insulin assay (Tosoh) and same laboratory as the 2013 to 2018 data used in exploration.
**People.** Adults 20 or older, fasting subsample with a positive weight, not pregnant, no known diabetes, no insulin or diabetes pills, with HbA1c, fasting glucose and insulin. Normal blood tests: HbA1c below 5.7% and fasting glucose below 100 mg/dL. High insulin: 10 uU/mL or more.

| | Hypothesis | Exploration, 2013 to 2018 | Supported if | Contradicted if |
|---|---|---|---|---|
| **A1 (primary)** | At least 1 in 5 adults with normal blood tests has high insulin | 27% (24 to 30%) | whole 95% interval above 20% | whole interval below 20% |
| **A2 (secondary)** | At least 1 in 4 of these people is not obese (body mass index below 30) | 40% (35 to 44%) | whole interval above 25% | whole interval below 25% |

Otherwise: undetermined. The limits of 20% and 25% are choices, set below the exploration results so that a real but smaller share can still be confirmed.

**Precision expected.** One cycle gives an interval of about 5 to 6 points on each side for A1, and 7 to 9 for A2, judging from each earlier cycle alone. If the true share is 27%, A1 may still end undetermined.

**Known differences.** The survey changed its sampling after the pandemic, response rates fell, and the HbA1c instrument changed during the cycle. No correction is applied. Unknown effect on the result.

**Analysis.** `python scripts/confirm_nhanes.py <registration link>`, run once. Survey weights, Taylor intervals.

## Confirmation B: the glucose sensor
Metwally et al. 2025, 14 eligible people. Full plan: [preregistration.md](preregistration.md), unchanged. Main question: does mean sensor glucose rank resistant people above the others?

## Waiting for data, not frozen here
A separate plan will be registered before any of these data arrive.
- **AEGIS** (sensor, insulin, 5 years): does high insulin behind normal tests come before diabetes?
- **Kobe** (sensor, insulin, clamp): does insulin find resistant people better than the sensor?

## Not a hypothesis any more
"Adding fasting insulin finds people with a failing response to sugar better than body mass index does." Module 10 did not support it. It is reported as such and not tested again here.

## Rules
1. A1 is the only primary hypothesis of confirmation A. It decides the conclusion.
2. Each script runs once on the confirmation data. The output is published whatever it shows.
3. New ideas go on being explored on the old data, labelled exploratory. They need new data to be confirmed.
4. Code checksums at registration: [frozen-checksums.txt](frozen-checksums.txt).
