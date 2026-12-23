# State of the art: continuous glucose monitoring (CGM) before diabetes

22 December 2026. Targeted searches (PubMed and web), **not a systematic review**. Most papers were read as abstracts or search summaries, not in full. Read each in full before citing it in a manuscript.

## 1. Short answer
- Predicting insulin resistance from wearables is an active field in 2025 and 2026. "CGM plus machine learning predicts insulin resistance" is **not** a new claim.
- The gap we can see: few tests of **free-living** CGM against a **gold-standard** measure, in an **independent cohort**, asking what the sensor **adds** to routine blood tests.
- Our first test of that question is negative (see [results.md](results.md)).

## 2. CGM and insulin resistance or beta-cell function

| Work | What it did | What it leaves open |
|---|---|---|
| [Hall et al. 2018](https://doi.org/10.1371/journal.pbio.2005143) | "Glucotypes" from free-living CGM, with insulin suppression test (SSPG) in part of 57 people | No external cohort |
| [Metwally et al., Nat Biomed Eng](https://doi.org/10.1038/s41551-024-01311-6) | Shape of the curve during glucose tolerance tests, including at home, predicts muscle insulin resistance and beta-cell deficiency | Needs a standardized glucose drink |
| [Wu et al. 2025, Nat Med](https://doi.org/10.1038/s41591-025-03719-2) | Responses to different carbohydrate meals differ with metabolic subtype | Standardized meals |
| [Park et al. 2025, npj Digit Med](https://doi.org/10.1038/s41746-025-01728-6) | Diet, sleep and activity habits versus metabolic subtypes | Focus on lifestyle, small cohort |
| [Sugimoto et al. 2025, Commun Med](https://doi.org/10.1038/s43856-025-00819-5) | Autocorrelation of glucose (AC_Mean, AC_Var) correlates with SSPG (reuses Hall data) | Single cohort, no added value test over blood tests that we know of |
| [Sugimoto et al. 2026, Commun Med](https://doi.org/10.1038/s43856-026-01523-8) | 8,025 adults without diabetes: mean, variance and autocorrelation summarise most variation | Cross-sectional |
| [Jovanova et al. 2026, preprint](https://doi.org/10.64898/2026.05.20.26353669) | AI-READI: free-living CGM predicts HOMA-IR, developed in 97 people, validated in 61 (AUROC 0.87) | HOMA-IR, not a gold standard. Compared with body measures only, not with HbA1c or fasting glucose |
| [Metwally et al. 2026, Nature](https://doi.org/10.1038/s41586-026-10179-2) | WEAR-ME, 1,165 people: smartwatch plus routine blood tests predict HOMA-IR | Smartwatch, not CGM |
| [Metwally et al. 2026, J Diabetes Sci Technol](https://doi.org/10.1177/19322968261431860) | Review of CGM-based metabolic subtyping by the Stanford group | Review |

Foundation models for CGM also appeared in 2026 ([CGM-JEPA](https://arxiv.org/abs/2605.00933), [GlucoFM](https://arxiv.org/abs/2605.30865), preprints). Competing on model size is not realistic for us.

## 3. CGM and future diabetes

| Work | Finding |
|---|---|
| [Colas et al. 2019](https://doi.org/10.1371/journal.pone.0225817) | 208 people, 17 incident cases: a complexity index (DFA) predicts type 2 diabetes. We cannot reproduce the published coefficients with the public copy |
| [Rodriguez Garcia et al. 2025](https://doi.org/10.1515/almed-2025-0011) | AEGIS, 497 people, 25 cases: glucose SD separates future cases (AUC 0.81), without adjustment for blood tests |
| [Matabuena et al. 2025](https://doi.org/10.1038/s41598-025-18119-2) | AEGIS: the full glucose distribution predicts later HbA1c better than classic metrics |
| [AEGIS reproducibility 2023](https://doi.org/10.1038/s41598-023-40949-1) | In people without diabetes, CGM results repeat poorly between days |

## 4. Night and dawn
- [Kitzis et al. 2026, preprint](https://doi.org/10.64898/2026.11.30.26369250): 6,196 adults; the dawn rise is unstable and does not predict prediabetes beyond fasting glucose.
- [Naskinova et al. 2026](https://doi.org/10.3390/metabo16110915): joint model of meal response and between-meal process. Close to our original "return speed" idea.

## 5. Where the gap is
1. **Incremental value.** What does a sensor add to HbA1c, fasting glucose and BMI? Rarely asked directly.
2. **Transport across cohorts.** Associations are usually reported inside one cohort.
3. **Gold standard.** Large studies use HOMA-IR. SSPG or clamp data with CGM are small.
4. **Free living versus challenge.** How much information does a standardized glucose drink add in the same people?
