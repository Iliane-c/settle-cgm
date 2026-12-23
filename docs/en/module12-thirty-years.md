# Module 12: thirty years later, who had diabetes?

Plan written 23 December 2026, before downloading any NHANES III survey file. Only documentation was read. Step 5 of the [architecture](architecture.md).

## Why
Modules 8 and 10 could not say if high insulin behind normal blood tests leads to diabetes. NHANES III (1988 to 1994) measured fasting insulin, and insulin 2 hours after a sugar drink. Deaths are known up to the end of 2019, and the files say if diabetes is mentioned on the death certificate. This is the closest open measure of later diabetes that we have found.

## Two halves, one of them sealed
The survey has two phases, each representative of the country.
- **Phase 1 (1988 to 1991): exploration.** Used now.
- **Phase 2 (1991 to 1994): sealed.** The code refuses to load it without the link of a public registration.

## People
20 to 79 years, examined in a morning session, fasted 8 to 24 hours, no known diabetes, no insulin or diabetes pills, not pregnant, with HbA1c, fasting glucose, insulin and body mass index. Normal blood tests: HbA1c below 5.7% and glucose below 100 mg/dL.

## Outcome
Death with diabetes mentioned anywhere on the certificate. Other deaths end the follow-up.

## Main question (no cutoff)
Does fasting insulin, as a continuous measure (per doubling), go with later death with diabetes? Weighted Cox model with age as time scale, adjusted for sex, ethnicity, body mass index, HbA1c and fasting glucose. Interval: jackknife over sampling units. Also shown: the same model without body mass index, and death from any cause.

**Rule.** If the 95% interval is wholly above 1 in the adjusted model, the hypothesis is registered and tested once on phase 2. If not, it is not.

## Second question: the reserve of the pancreas (phase 2 only)
Insulin after the drink was measured only from 1991 to 1994, at ages 40 to 74. The measure is fixed here, before seeing any value: how much insulin a person releases at 2 hours compared with what is expected from their glucose at 2 hours and their fasting insulin (residual of a linear regression of log insulin at 2 hours on the logs of the two others). Hypothesis: a low reserve goes with more later deaths with diabetes. Cannot be explored in phase 1, so it can only be a secondary hypothesis.

## Limits known in advance
- Diabetes is often left out of death certificates, so many cases are missed.
- People who became diabetic and are alive are not seen.
- Few events are expected. An uncertain result is likely.
- HbA1c was measured with the methods of that time. The limit of 5.7% may not mean exactly the same.
- Insulin was measured with an old assay. This does not matter for a result per doubling, but values cannot be compared with modules 8 to 11.

## Is NHANES III too old?
Its age is what makes it useful: 25 to 31 years of follow-up exist only for people examined that long ago. How insulin and the pancreas work has not changed. What has changed: more obesity, other treatments, other laboratory methods, another mix of people. So it can show if a link exists over time. It cannot say how many people are concerned today: module 8 (2013 to 2018) does that. A result here would still need a recent cohort, such as AEGIS.

## Prior work to cite
- HOMA-IR and mortality in NHANES III, follow-up to 2000: https://diabetesjournals.org/care/article/33/6/1179/27131/Insulin-Resistance-Predicts-Mortality-in
- Fasting insulin and mortality in NHANES III, 25 years: https://www.sciencedirect.com/science/article/abs/pii/S1262363624000582
- Preprint of July 2026 on fasting insulin in NHANES 2007 to 2018, with a group with normal tests: https://www.medrxiv.org/content/10.64898/2026.07.27.26358997v1.full. Its group with normal tests has 2,913 people and is used only as a reference for insulin levels: no share with high insulin and no death result is reported for it. It also converts the insulin assays. Read through an automatic summary.
- Not found so far: later death with diabetes among people whose HbA1c and fasting glucose were normal.

# Results, phase 1 (23 December 2026, plan above committed before the analysis)
1,642 people with normal blood tests, 464 deaths, 17 with diabetes on the certificate, up to 31 years of follow-up.

| Analysis | Events | Hazard ratio per doubling of insulin |
|---|---|---|
| Main, adjusted including body mass index | 17 | 1.44 (0.70 to 2.94) |
| Same, without body mass index | 17 | 3.27 (1.74 to 6.17) |
| Death from any cause, adjusted | 464 | 0.96 (0.77 to 1.20) |

**Decision by the rule.** The interval of the main analysis includes 1. The hypothesis is not registered and phase 2 stays sealed.

**Reading.** Without body mass index, high insulin goes with more later deaths with diabetes. Once body mass index is in the model (hazard ratio 1.19 per unit, 1.13 to 1.26), nothing clear is left for insulin. With 17 events and 8 variables the model is overloaded and its numbers are unstable: this shows neither a link nor its absence.

**The reserve of the pancreas** cannot be answered this way either: phase 2 would give about as few events, in a smaller age group. It should not be spent on this question.
