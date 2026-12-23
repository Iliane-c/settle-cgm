# Results so far

All results are from small or unverified data. None is a clinical claim.

## 1. Free-living CGM and insulin resistance (main result, negative)
Plan written before looking: [analysis-plan-insulin-resistance.md](analysis-plan-insulin-resistance.md). Code: `scripts/insulin_resistance.py`.

Full table: [cross_cohort_models.csv](cross_cohort_models.csv).

Trained in cohort A (Hall, n=40), tested in cohort B (Metwally, n=29, 13 insulin resistant):

| Model | Spearman with SSPG (95% CI) | AUROC for SSPG >= 120 (95% CI) |
|---|---|---|
| HbA1c, fasting glucose, BMI | 0.54 (0.16 to 0.80) | 0.78 (0.58 to 0.94) |
| Sensor only | 0.14 (-0.21 to 0.46) | 0.60 (0.38 to 0.81) |
| Both | 0.45 (0.07 to 0.76) | 0.74 (0.53 to 0.91) |

- Primary test: adding the sensor changes the correlation by -0.08 (95% CI -0.33 to 0.13). **No added value shown.**
- Reversed direction (B to A): same pattern (0.41, 0.09, 0.27).
- Time above 140 mg/dL was associated with SSPG beyond blood tests in cohort A (partial correlation 0.38, p=0.02) but not in B (-0.05). One of 12 tests, not corrected for multiplicity.

**Limits.** Wide intervals: a small benefit cannot be ruled out. Both cohorts were recruited at Stanford and overlap cannot be excluded. Cohort B wore sensors during study food challenges and for much longer (median 33 days versus 5). Different sensor generations. BMI known only by category in cohort B. 15 people in cohort A were excluded for missing values coded -1.

Full numbers: [cross_cohort_models.csv](cross_cohort_models.csv), [feature_associations.csv](feature_associations.csv).

## 2. Night slope and later diabetes (exploratory, do not cite)
Colas, 208 people, 17 cases. Primary pre-specified marker (AC_Var): hazard ratio 1.06 (0.61 to 1.86), negative. Night slope, found afterwards: 2.05 per SD (1.19 to 3.53). The published univariable results cannot be reproduced with the public copy, so curve-to-record linkage is unverified. Details (French): `../resultats-colas.md`.

## 3. Return speed at night (negative)
- CGMacros: median return time often reaches the 600-minute search limit; agreement between odd and even nights 0.33 (Dexcom) and 0.41 (Libre), against 0.93 and 0.98 for mean glucose.
- Simulation: with one night, 27% to 52% of estimates fall within a factor 1.5 of the truth; with ten nights, 79% to 94%. The simulation is optimistic (data follow the model exactly).
