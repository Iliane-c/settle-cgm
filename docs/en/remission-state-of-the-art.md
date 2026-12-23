# Remission of type 2 diabetes: state of the art and the open gap

Written 23 December 2026 from abstracts and summaries found by web search, not from full texts. Numbers below are as reported there. Check each against the paper before reuse.

## Question
After type 2 diabetes has set in, can glucose regulation be restored for good? What made it fail, and what separates people who recover from people who relapse?

## Definition
Remission: HbA1c below 6.5% at least 3 months after stopping glucose-lowering drugs. International consensus report: https://doi.org/10.2337/dci21-0034. The authors state that how long remission lasts and what drives relapse are not well known.

## What works, and how often
| Setting | Result reported |
|---|---|
| DiRECT, diet, 2 years | 46% in remission at 1 year, 36% at 2 years. 64% of those who lost more than 10 kg were in remission at 2 years. https://www.ncl.ac.uk/media/wwwnclacuk/newcastlemagneticresonancecentre/files/DiRECT%20-%202%20year%20results.pdf (2-year results, proof version) |
| DiRECT extension, 5 years | 11 of 85 (13%) in remission at 5 years, against 5 of 93 (5%) in the comparison group. https://pubmed.ncbi.nlm.nih.gov/38423026/ |
| Bariatric surgery | Long-term remission 50 to 70% in several series. One cohort: a third of those in remission at 2 years had relapsed by 5 years. https://pmc.ncbi.nlm.nih.gov/articles/PMC7947785, https://doi.org/10.1159/000552002 |
| Routine care, 556,758 people | 2.9% reached remission within 3 years, 36.9% of them relapsed. https://doi.org/10.2337/dc25-0530 |

## Mechanism
- Twin cycle hypothesis (R. Taylor): fat in liver and pancreas impairs both organs. Removing it can restore function. https://pmc.ncbi.nlm.nih.gov/articles/PMC6399621
- Personal fat threshold: each person tolerates a different amount of fat. Supported in people with a normal BMI. https://pmc.ncbi.nlm.nih.gov/articles/PMC10472166
- Reversible beta-cell dedifferentiation after weight loss. https://diabetesjournals.org/care/article/39/11/2080/37234
- After gastric bypass, recovery of beta-cell function, not weight loss or insulin sensitivity, tracked remission. https://pmc.ncbi.nlm.nih.gov/articles/PMC8914419
- Short insulin therapy early in type 2 diabetes can give temporary remission, because part of beta-cell dysfunction is reversible (Retnakaran). https://utppublishing.com/doi/10.25011/cim.v37i6.22247
- Recovery of beta-cell function is central to remission of prediabetes. https://pubmed.ncbi.nlm.nih.gov/40812331

## Who recovers: predictors disagree
- Reviews state that short duration, low medication need and preserved beta-cell function favour remission. https://pmc.ncbi.nlm.nih.gov/articles/PMC7947785
- Inside DiRECT (everyone under 6 years of diabetes), weight loss predicted remission; baseline duration, fasting insulin and C-peptide did not. https://core.ac.uk/download/327951063.pdf
- Both can be true: DiRECT restricted duration. Correction of an earlier statement in this project that duration drives remission within DiRECT.
- Predicting relapse after surgery: models perform poorly. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7467912/

## Mathematical models (do not claim these as new)
- Karin et al. 2016: compensation by beta-cell mass; no glucotoxic death term, no reversal. https://doi.org/10.15252/msb.20167216
- Ha, Satin, Sherman 2016: threshold between normal and diabetic states (bistability); explains why prevention is easier than cure; simulates early lifestyle change that restores normoglycaemia and late change that gives only temporary improvement. Equations are in the supplement. https://pmc.ncbi.nlm.nih.gov/articles/PMC4733125
- Ridout et al. 2024 (eLife): reversible beta-cell inactivation, remission and its failure. https://doi.org/10.7554/eLife.100193
- Ha and Sherman 2020: longitudinal model from normal tolerance to diabetes. https://pmc.ncbi.nlm.nih.gov/articles/PMC7473907
- Beta-cell carrying capacity, HOMA-C: https://pmc.ncbi.nlm.nih.gov/articles/PMC13638054

## Open gap (our candidate contribution; search was quick, not exhaustive)
**Correction, 23 December 2026:** the gap is much narrower than written below. Sugimoto et al. 2025 (https://doi.org/10.1038/s43856-025-00819-5) already use the autocorrelation of sensor glucose, a classic sign of critical slowing down, and simulate why it changes before fasting glucose. See architecture.md.

The Ha 2016 summary says it derives no early-warning signal from the model. We found no study applying critical slowing down (slower return of glucose after a meal, rising variance or autocorrelation) to a glucose sensor near the threshold. Only a molecular network biomarker study of prediabetes and a deep-learning classifier turned up.

Question: in a bistable model of the glucose and beta-cell system, which fast-scale measures (return time, variance, mean glucose, fasting insulin) change before the threshold is crossed, and which tell a person who can still recover from one who cannot?

Caution from this project's own simulations: a single overnight return time was unreliable in real sensor data, so any early-warning claim must first show that the measure is reproducible in real traces.

## Plan
1. Implement the Ha 2016 model from its supplement or the authors' public code (needs access to the supplement; not obtained yet).
2. Simulate slow loss of insulin sensitivity with and without early intervention, add sensor noise, compare the four measures for lead time before the threshold and for separating recoverable from non-recoverable states.
3. Plan the check on real data before running it: cohorts with repeated sensor wear and later outcome are rare. Candidate partners: Retnakaran (Toronto), Taylor (Newcastle).
