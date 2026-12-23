# How much insulin resistance does a glucose sensor miss when blood tests look normal?

Research proposal. SETTLE project. Iliane Chikhaoui. Version of 22 December 2026, revision 2.

## Main question
In people with normal HbA1c and fasting glucose, how many insulin-resistant people (measured by SSPG) does a glucose sensor leave undetected, and does it do better than body mass index?

- Frozen rules, measures and architecture: [analysis-plan-blind-spot.md](analysis-plan-blind-spot.md)
- First exploratory result (development cohort): [results-blind-spot.md](results-blind-spot.md)
- Next: deposit the plan, then run the same code on the confirmation cohort.

The sections below give the physiological background. Their tests T1 to T4 are the follow-up that asks why the sensor misses people.

---

## Background: can a glucose curve see insulin resistance, or only the failure to compensate for it?

## 1. Summary

Glucose sensors are increasingly used to estimate insulin resistance. Physiology gives a reason to doubt that this can work: when the pancreas fully compensates resistance by releasing more insulin, glucose can look exactly like that of an insulin-sensitive person. We propose to test this directly, with gold-standard measurements, in three settings (clinic glucose test, home glucose test, daily life), and to find which single extra measurement reveals the people that glucose cannot see.

**Research question.** Once beta-cell compensation is accounted for, does a glucose trace carry any information about insulin resistance?

![Model prediction](../../results/module6_model.png)

*Model simulation, not patient data (parameters from Karin et al. 2016; meals chosen for illustration). Code: `scripts/module6_model.py`.*

## 2. State of the art

Reading depth is marked: **[full]** main text consulted (in parts for long papers), **[partial]** an automatic summary of part of the text, **[abstract]** abstract only. Searches were targeted, not systematic.

### 2.1 The theory
- [Karin et al. 2016](https://doi.org/10.15252/msb.20167216) **[full]**: in a model where beta-cell mass slowly adapts to glucose, the glucose response to a meal is exactly the same across insulin sensitivities ("dynamical compensation"). Insulin, not glucose, differs. The authors support it with published group data on insulin.
- [Sontag 2017](https://doi.org/10.1371/journal.pcbi.1005447) **[abstract]**: this property is a case of parameters that cannot be identified from the output.
- [Sugimoto et al., preprint](https://doi.org/10.1101/2025.09.30.25337012) **[partial]**: the glucose trace determines, with known food input, a combination of sensitivity and secretion that behaves like the disposition index, not each one separately. Closest work to ours in theory.
- [Mari et al. 2010](https://doi.org/10.1007/s00125-009-1647-6) **[abstract]**: in a large cohort, beta-cell glucose sensitivity, which was independent of insulin sensitivity, was the main determinant of glucose tolerance.

### 2.2 What glucose traces have been reported to predict
- [Metwally et al. 2025](https://doi.org/10.1038/s41551-024-01311-6), Stanford **[full]**: the shape of the glucose tolerance curve predicts muscle insulin resistance (measured by SSPG), including from home sensor curves (AUC 0.88, 29 people). In the same cohort, beta-cell dysfunction and muscle resistance were correlated (r = 0.6).
- [Sugimoto et al. 2025](https://doi.org/10.1038/s43856-025-00819-5) **[abstract]**: a sensor autocorrelation index predicts the clamp disposition index.
- [Schiavon et al. 2025](https://doi.org/10.1152/ajpendo.00407.2024) and [Marchiori et al. 2026](https://doi.org/10.1007/s00125-026-06895-z) **[abstract]**: disposition index can be estimated from glucose alone during a meal or glucose test.
- [Jovanova et al. 2026, preprint](https://doi.org/10.64898/2026.05.20.26353669) **[partial]**: daily-life sensor data predict HOMA-IR, without comparison with HbA1c or fasting glucose.
- [Hall et al. 2018](https://doi.org/10.1371/journal.pbio.2005143) **[abstract]**: daily-life glucose patterns ("glucotypes") differ between people, including some with normal standard tests.

### 2.3 The gap
These two lines do not meet. Theory says glucose may be blind to compensated resistance. Applied work reports that glucose curves predict resistance. A possible explanation is that resistant participants also tend to compensate less well, so a curve could detect the failure and be read as detecting resistance. We found no study that separates the two against a gold standard, and no such analysis in the main text of Metwally et al. (supplements not checked).

## 3. Hypotheses and tests

Measured quantities: **R**, insulin resistance (SSPG, mg/dL); **S**, early insulin secretion rate during the clinic glucose test; **G**, frozen description of the glucose trace. In the Stanford data the disposition index is defined as S divided by R. Because R is inside it, the analysis uses ln R and ln S as separate terms rather than the index.

| Test | Hypothesis | Analysis | What would refute it |
|---|---|---|---|
| T1 Blindness | G says nothing about R once compensation is known | Partial association of G with R given the ratio S/R; same for the published muscle resistance score | A clear association remains |
| T2 Balance | R and S act on G only through their ratio | G = b0 + bR ln R + bS ln S; test bR + bS = 0 | bR + bS clearly differs from 0 |
| T3 Challenge | A glucose drink reveals more of R than daily life | Compare T1 for clinic, home and daily-life traces | No difference, or the reverse |
| T4 Second signal | One added non-glucose measure finds the hidden resistant | Among people with near-normal glucose, compare fasting insulin, C-peptide, triglyceride to HDL ratio, waist | None improves on BMI |

T2 is a working hypothesis motivated by the model, not a theorem: real compensation can be incomplete, and glucose disposal that does not depend on insulin is not compensated.

**Primary outcomes, fixed in advance:** G = mean glucose (daily life) and incremental area under the curve from 0 to 180 minutes (glucose tests). Other features are secondary and corrected for multiple testing. "Blindness" is claimed only if the confidence interval of the partial correlation lies within plus or minus 0.3 (equivalence test). A non-significant result alone will not count.

**Why any result is useful.** If glucose is blind, sensor-based "insulin resistance" scores need re-reading, and the right second sensor becomes the question. If glucose keeps information at fixed compensation, the compensation is measurably incomplete in humans, and we will know which part of the curve carries resistance.

## 4. Feasibility and power

Public Stanford data ([repository](https://github.com/aametwally/Metabolic_Subphenotype_Predictor)), counted on 22 December 2026. Participants overlap between rows.

| Trace | People with R and S | Smallest partial correlation detectable (80% power) |
|---|---|---|
| Clinic glucose test | 44 | 0.42 |
| Daily-life sensor | 29 | 0.51 |
| Home glucose test | 21 | 0.59 |

The public data can therefore only show **strong** effects. Showing blindness within 0.3 needs about **93 people**. This is the reason to collaborate.

**What has already been seen.** We have looked at daily-life sensor features against SSPG in these participants (weak associations, see [results.md](results.md)). We have not looked at anything involving insulin secretion or the disposition index, or at the glucose test curves.

## 5. Project architecture

Current structure of the project: [architecture.md](architecture.md).

| Module | Content | Status |
|---|---|---|
| Data | One loader per cohort, common table: person, test type, time, glucose; reference measures; context | Loaders exist for Hall and Stanford sensor data |
| Features | Level, excursion, recovery speed, curve shape; list frozen before analysis | Partly written |
| Model | Compensation model with a partial compensation parameter; predicted pattern and power | First simulation done |
| Tests | T1 to T4, one script each, same output format | To write |
| Checks | Recovery of known effects in simulation, shuffled labels, second cohort, days of wear, excluding diabetes range | To write |
| Plan | Dated analysis plan, deposited publicly (for example on OSF) before the tests | To do first |

Planned repository layout (only `scripts/compensation_model.py` and `scripts/insulin_resistance.py` exist today):

```
data/            local only, never committed
src/settle/      loaders.py, features.py, model.py, tests.py, checks.py
scripts/         t1_blindness.py, t2_balance.py, t3_challenge.py, t4_second_signal.py
docs/en/         proposal, analysis plan, results
```

## 6. Order of work

1. Write and publicly deposit the analysis plan for T1 to T3.
2. Run T1 to T3 on the public Stanford data as a pilot, and report intervals, not only p-values.
3. Contact Stanford with the plan and the pilot.
4. Extend: more people with a gold standard (Stanford full data; the Tokyo and Kobe group, who have clamp and sensor data).
5. AI-READI for T4 at scale. It has no SSPG and no secretion rate, so it can only use surrogates and must be presented as such.

## 7. Risks

- **Small sample.** Stated above; the pilot cannot prove blindness.
- **Same-test coupling.** Secretion is measured during the clinic glucose test, which also gives that curve. Home and daily-life traces come from other days and are the cleaner test.
- **Measurement error** in SSPG and secretion can leave a false residual association. This will be simulated.
- **Theory is not new.** The new part is the direct human test against a gold standard and the comparison of settings.
- **Model assumptions** (slow beta-cell adaptation) are debated; the tests T1 and T2 do not require the model to be true.

## 8. Message to Stanford (draft, not sent)

**Subject:** Does the glucose curve see insulin resistance, or the failure to compensate it?

Dear Professor McLaughlin and Professor Snyder,

Your public data show that the shape of the glucose tolerance curve predicts muscle insulin resistance. Models of beta-cell compensation suggest that a fully compensated resistant person should have the same glucose curve as a sensitive one. These two statements can be reconciled if the curve mainly detects incomplete compensation, which your cohort allows one to test, since it has both SSPG and insulin secretion.

I have written an analysis plan with pre-specified tests and an equivalence criterion. The public sample is enough for a pilot only. Would you be open to discussing it, and to a collaboration on a larger set of participants?

With thanks,
Iliane Chikhaoui, [affiliation]

*Send this after the plan is deposited and the pilot is run.*
