# Research questions, ranked

## Q1 (recommended). What does a glucose sensor add to routine tests for detecting insulin resistance?
- **Design:** pre-specified models (routine tests; sensor; both), fitted in one cohort and tested in another. Report the difference with confidence intervals, not only the sensor's accuracy.
- **Done:** pilot with gold-standard SSPG (40 and 29 people). No added value seen, intervals are wide.
- **Next:** AI-READI (large, public after agreement). The Jovanova preprint did not compare against HbA1c. **Care:** HOMA-IR is computed from fasting glucose and insulin, so fasting glucose as a predictor would be partly circular. Compare against HbA1c, BMI, age and waist, and report fasting glucose separately.
- **Contribution:** tells clinicians and users whether a sensor is worth wearing for this purpose. Publishable whether the answer is yes or no, if the sample is large enough.

## Q2. Free living versus a home glucose tolerance test in the same people
- **Design:** the Stanford repository holds both for some participants. Compare what each tells about SSPG and disposition index.
- **Contribution:** how much a standardized challenge is worth.
- **Limit:** about 20 to 30 people. Needs the authors, and a pre-written plan.

## Q3. Can sensor features be trusted from one week to the next, and how many days are needed?
- **Design:** split-half and week-to-week agreement for each feature, then the effect of unreliability on prediction.
- **Contribution:** methodological. **Less new:** AEGIS already showed poor reproducibility of standard metrics.

## Q4. Night glucose slope and later diabetes
- **Design:** confirm in a cohort with follow-up (AEGIS or Human Phenotype Project), plan written first.
- **Status:** exploratory signal in Colas (hazard ratio 2.05 per SD, 1.19 to 3.53), found after looking, 17 cases, and the link between curves and records is unverified. **Do not cite it.**
- **Contribution:** potentially the most original. Also the riskiest.

## Not recommended now
Return speed (tau) from single 6-hour nights (not reliable), remission or relapse (no open data), training a new foundation model.

## What to do before contacting anyone
1. Get the AI-READI access and run Q1 at scale.
2. Run sensitivity analyses of the pilot (days of wear, excluding diabetes-range participants).
3. Have one person who knows clinical research read the plan.
