# Text for the OSF registration

**Draft, not to be used yet:** this text follows plan version 1. It will be rewritten from [version 2](plan-v2-sensor.md) once the cohort is known.

Template: Secondary Data Preregistration. One block per field. The wording of a field on the site may differ slightly.

## Title
Hidden behind normal blood tests: high insulin in US adults and the blind spot of glucose sensors (confirmation)

## Description
Confirmation step of an exploratory project. Part A tests, in NHANES August 2021 to August 2023, how many adults with normal HbA1c and fasting glucose have high fasting insulin. Part B tests, in a public Stanford cohort, whether a glucose sensor detects insulin resistance in people with normal blood tests. The full plans and code checksums are attached.

## Research questions
A. Among US adults whose HbA1c and fasting glucose are normal, how many have high fasting insulin, and how many of these are not obese?
B. When HbA1c and fasting glucose are normal, how much insulin resistance does a glucose sensor miss?

## Hypotheses
A1 (primary). At least 20% of adults with normal blood tests have fasting insulin of 10 uU/mL or more.
A2 (secondary). At least 25% of these people have a body mass index below 30.
B1 (primary for part B). Mean sensor glucose ranks insulin-resistant people above insulin-sensitive people.
Secondary hypotheses of part B: see the attached preregistration.md.

## Datasets used
A. National Health and Nutrition Examination Survey (NHANES), August 2021 to August 2023, public files DEMO_L, GHB_L, GLU_L, INS_L, BMX_L, DIQ_L.
B. Metwally et al. 2025, public files, github.com/aametwally/Metabolic_Subphenotype_Predictor, commit 94d6479.

## Data availability and access
Both are public and free to download. A: https://wwwn.cdc.gov/nchs/nhanes/. B: the repository above.

## Data access date
A. Not downloaded yet. It will be downloaded after this registration is public.
B. Already downloaded once during the pilot described below. The planned analysis has not been run.

## Data collection procedures
A. National survey of the US population with interview, examination and blood sample. Fasting subsample aged 12 or older. Insulin measured on the Tosoh AIA assay at the University of Missouri-Columbia, as in 2013 to 2018. Sampling changed after the pandemic and the HbA1c instrument changed during the cycle.
B. Volunteers with a glucose sensor and a steady-state plasma glucose (SSPG) test at Stanford.

## Codebook
A. https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/INS_L.htm and the matching page of each file.
B. See the attached preregistration.md.

## Manipulated variables
None. Observational data.

## Measured variables
A. Fasting insulin (LBXIN, uU/mL), fasting glucose (LBXGLU, mg/dL), HbA1c (LBXGH, %), body mass index (BMXBMI), age, pregnancy, known diabetes, insulin or diabetes pills.
Normal blood tests: HbA1c below 5.7% and fasting glucose below 100 mg/dL. High insulin: 10 uU/mL or more.
B. Mean sensor glucose, SSPG (resistant: 120 mg/dL or more), body mass index class, disposition index.

## Inclusion and exclusion
A. Included: age 20 or older, fasting weight above zero, HbA1c, glucose and insulin present. Excluded: pregnancy, known diabetes, insulin or diabetes pills.
B. See the attached preregistration.md.

## Unit of analysis
One person.

## Missing data
A. People without HbA1c, fasting glucose or insulin are left out. The fasting weights of the survey are used as published, with no imputation. For A2, people without body mass index are left out.
B. See the attached preregistration.md.

## Outliers
None removed.

## Sampling weights
A. Fasting subsample weight WTSAF2YR, with strata SDMVSTRA and sampling units SDMVPSU.
B. None.

## Prior publication or dissemination
None by the author. Exploratory results and code: https://github.com/Iliane-c/settle-cgm

## Prior knowledge of the data
A. The 2021 to 2023 data have not been downloaded or opened. The author has read the documentation pages (methods, variable names, number of insulin results) and one published abstract giving the prevalence of diabetes in this cycle. Earlier cycles (2005 to 2018) were analysed: the share was 27% (24 to 30%) for A1 and 40% (35 to 44%) for A2 in 2013 to 2018. The hypotheses come from these results. The cutoff of 10 comes from a published study.
B. In a pilot, sensor measures were compared with SSPG in this cohort at all glucose levels together (29 people). The subgroup with normal blood tests has not been analysed, and its number of resistant people has not been counted.

## Statistical models
A. Weighted share with a 95% interval (Taylor linearisation, t distribution). Two estimates, no model.
B. AUROC with a 95% bootstrap interval.

## Effect size
A. The limits of 20% and 25% are the smallest shares considered worth reporting as common. They are a choice, set below the exploratory results.
B. Lower bound above 0.5 for "the sensor sees it", upper bound below 0.70 for "the sensor misses it".

## Statistical power
A. Simulation, 200,000 draws per line, with the precision seen in single earlier cycles.
A1: chance of "supported" 72% if the true share is 27%, 95% if 30%, 31% if 24%, 2% if 20%.
A2: chance of "supported" 95% if the true share is 40%, 67% if 35%, 2% if 25%.
B. 14 eligible people. If the true AUROC is 0.75, the chance of an undetermined result is 59%.

## Inference criteria
A. Supported: the whole 95% interval is above the limit. Contradicted: the whole interval is below it. Otherwise undetermined. A1 alone decides the conclusion of part A. A2 is secondary and is not corrected for multiple testing.
B. As written in the attached preregistration.md.

## Assumption violation or model failure
A. If a file or variable differs from its documentation, the change needed is reported as a deviation.
B. Same rule.

## Reliability and robustness
A. The code gives the expected result on simulated data and was rehearsed on 2017 to 2018, already analysed. No other cutoff is tested as part of the confirmation. Other cutoffs may be shown and will be labelled exploratory.
B. See the attached preregistration.md.

## Exploratory analysis
Anything not listed above is exploratory and will be labelled so.

## Other
Each script is run once: `scripts/confirm_nhanes.py` and `scripts/confirm_metwally.py`. Results are reported whatever they show.

## Files to attach
frozen-plan.md, preregistration.md, frozen-checksums.txt, scripts/confirm_nhanes.py, scripts/confirm_metwally.py
