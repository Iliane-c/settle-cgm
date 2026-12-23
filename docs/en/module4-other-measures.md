# Module 4: which other measure finds the resistant people with normal blood tests?

Written before this comparison was run. Exploratory: development cohort only (Hall).

Population and outcome: as in analysis-plan-blind-spot.md (normal HbA1c and fasting glucose; SSPG 120 mg/dL or more).
Candidates: fasting insulin, triglyceride to HDL ratio, triglycerides, 2 hour glucose after a sugar drink. References: sensor mean glucose, BMI.
Measures: same as module 1 (AUROC with 95% bootstrap interval; share detected with 90% of sensitive people left alone).
A candidate counts as better than the sensor only if the 95% interval of the AUROC difference excludes zero.
Many candidates are compared in a small sample, so a winner here is a hypothesis to test on new people.

## Result (added after the run)

Numbers: [module4_hall.csv](module4_hall.csv). `found` is the number of resistant people detected with 90% of sensitive people left alone.

On the 26 people who have an insulin value (9 resistant): sensor mean glucose found 1, fasting insulin 5, triglyceride to HDL ratio 2. No candidate met the rule for being better than the sensor: every difference interval includes zero.

Post hoc, not planned: an alert from either the sensor or insulin found 6 of 9 and wrongly flagged 3 of 17.

Fasting insulin and lipid ratios are already known markers of insulin resistance (McLaughlin et al. 2003). The comparison with a sensor in people with normal blood tests is what this module adds.
