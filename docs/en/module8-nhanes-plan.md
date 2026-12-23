# Module 8: normal blood tests and high insulin in a whole population (NHANES)

Plan written 23 December 2026, before downloading or opening any NHANES data file. Steps 3, 4 and 5 of the [architecture](architecture.md).

## Data
NHANES 2005 to 2018, public files of the US National Center for Health Statistics, and deaths up to 31 December 2019. Download: `bash scripts/download_nhanes.sh`.

People kept: 20 years or older, fasting subsample, not pregnant, no known diabetes and no diabetes drug, with HbA1c, fasting glucose and fasting insulin.
Normal blood tests: HbA1c below 5.7% and fasting glucose below 100 mg/dL, as in module 1.

NHANES has no reference measure of insulin resistance. High insulin is a sign of it, not a proof. We therefore write "high insulin", never "insulin resistant".

## Question 1 (step 4, main). How many people have normal blood tests and high insulin?
- High insulin: 10 uU/mL or more, on the Tosoh assay scale. This cutoff comes from a published NHANES study (https://pmc.ncbi.nlm.nih.gov/articles/PMC11601873), not from our data.
- Result: weighted share with 95% interval, cycles 2013 to 2018 (one assay, no conversion needed).
- Also shown: every cutoff from 6 to 20, so the reader sees how much the answer depends on it.

## Question 2 (step 3). How many people change side when only the assay changes?
- The assay changed from Roche (2011-2012) to Tosoh (2013-2014). 237 samples were measured with both, and the survey publishes the conversion (https://wwwn.cdc.gov/Nchs/data/nhanes/Public/2013/DataFiles/INS_H.htm).
- Take the same people of 2013-2014. Count those at 10 or more with their Tosoh value, then with its Roche equivalent. The difference is due to the assay alone.
- Do not compare the raw 2011-2012 and 2013-2014 shares: the people differ too.
- Limit: a conversion equation gives the average shift. It hides disagreement person by person, so this is a lower bound.

## Question 3 (step 5). Do these people die earlier?
- Cox model, age as time scale, from the examination to death or end of 2019. Exposure: insulin on the Tosoh scale, per doubling. People with normal blood tests only.
- Model A: sex, ethnicity, education, smoking. Model B: the same plus body mass index. Both are reported. Body mass index may be a cause of high insulin, so model B may remove part of a real effect.
- Main result: model A. First two years of follow-up removed as a check, since illness can change insulin.
- Death is not diabetes. NHANES sees each person once, so it cannot say who became diabetic. AEGIS could.
- Already known: in people without diabetes, a meta-analysis linked HOMA-IR, but not fasting insulin, to mortality (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6448479/). A null result is plausible and will be reported.

## Rules
- Survey weights, strata and sampling units are used everywhere.
- Question 1 is the main result. Nothing is added after looking without the label "exploratory".
- To settle from the documentation before computing: how the 2009-2010 file mixes two insulin assays, and the changes of glucose instrument. If the 2009-2010 values cannot be put on one scale, that cycle is left out of question 3.

## Settled from the documentation and file structure, before any result (23 December 2026)
- Insulin scales. 2005 to 2010 files are on the Mercodia scale (the 2010 values were already converted by the survey), 2011-2012 on Roche, 2013 to 2018 on Tosoh. For question 3, Mercodia is converted to Roche, then Roche to Tosoh, with the survey's published equations.
- Glucose is used as released. Check: 2015 to 2018 values converted back to the earlier instrument with the published equation.
- Known diabetes: told by a doctor, or takes insulin or diabetes pills. Fasting weight above zero required.
- Intervals for shares: Taylor linearisation with strata and sampling units. For the Cox model: jackknife, leaving out one sampling unit at a time.
- Question 3 keeps people aged 20 to 79, because older ages are grouped in the public files.
- Education in three groups, smoking as never, former, current. People with a missing covariate are left out and counted.

## What is not new
The rise of high insulin in US adults without diabetes from 1999 to 2018 is published (same study as the cutoff). We have not found the share limited to people with both tests normal, nor the count of people who change side with the assay. This was a quick search.

# Results (23 December 2026, plan above unchanged)
14,388 adults kept, 6,079 with normal blood tests.

**1. High insulin behind normal tests (main).** 2013 to 2018, 2,407 people with normal tests: 27% (95% interval 24 to 30%) have insulin of 10 uU/mL or more. That is about 23 million US adults. The share depends strongly on the cutoff: 57% at 6, 11% at 15, 5% at 20. Of all adults without known diabetes who have high insulin, 28% (25 to 30%) have normal blood tests.

**2. The assay alone.** Same 1,019 people of 2013-2014: 28% are above the cutoff on the Tosoh assay, 35% on its Roche equivalent. 6.1% (3.8 to 8.3%) change side with no change in their body.

**3. Deaths: undetermined.** 5,854 people, 222 deaths. Hazard ratio per doubling of insulin: 1.11 (0.95 to 1.30). With body mass index: 1.21 (0.98 to 1.50). Without the first two years: 1.14 (0.95 to 1.38). The data fit no effect as well as a moderate one. We cannot say that these people die earlier.

## Limits
- High insulin is a sign of insulin resistance, not a measure of it.
- The cutoff of 10 is a convention. No natural limit exists.
- One blood sample per person. People with a missing covariate are left out of question 3.
- Death is a late outcome. The missing piece is who develops diabetes, which NHANES cannot say.
- 58 files, results in results/module8_*.csv. The Cox code was checked against the lifelines library on simulated data.
