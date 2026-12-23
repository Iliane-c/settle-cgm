# Pre-specified analysis plan: free-living CGM and gold-standard insulin resistance

Written 2026-12-22 21:53 UTC, before any CGM feature was compared with SSPG by us.
This is a repository-level record, not a public registration.

## What we already knew when writing this
- Hall 2018 and Sugimoto 2025 already report associations between CGM measures and SSPG in the Hall cohort (e.g. AC_Var r about 0.48 as published by Sugimoto).
- In our own earlier work, the night slope was not associated with HbA1c or fasting glucose in Hall.

## Question
Do simple features of free-living CGM predict insulin resistance measured by the insulin suppression test (SSPG)
better than HbA1c, fasting glucose and BMI, in people who were not used to fit the model?

## Data
- Cohort A: Hall et al. 2018 (GlucoBench copy), Dexcom G4.
- Cohort B: Metwally et al. 2025 (authors' GitHub repository), 2017-2023.
- Included: SSPG available and at least 3 days with 80% CGM coverage. Readings "Low"/"High" set to 40/400 mg/dL.

## Features (six, fixed)
mean glucose; coefficient of variation; percent time above 140 mg/dL; night mean (00:00-06:00);
night slope (median over nights of the linear slope 00:00-06:00, mg/dL/h); day-to-day SD of the night mean.

## Models (ridge regression, penalty chosen by leave-one-out inside the training cohort only)
M0 clinical: HbA1c, fasting glucose, BMI category. M1 CGM only. M2 clinical + CGM.
BMI is coded in the categories published for cohort B, in both cohorts.

## Primary test
Train on A, test on B: difference in Spearman correlation with SSPG, M2 minus M0, bootstrap 95% CI (10,000 resamples of the test cohort).
A positive result requires the interval to exclude 0.

## Secondary
Train on B, test on A. AUROC for SSPG >= 120 mg/dL. Per-feature Spearman and partial Spearman (given M0 variables) in each cohort.

## Limits known in advance
Small cohorts (tens of people). Both recruited at Stanford: overlap of participants cannot be ruled out, so this is not fully independent validation.
Cohort B wore sensors during study food challenges, so daytime features are not purely free-living.
