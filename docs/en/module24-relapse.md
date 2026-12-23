# Module 24: what comes first in relapse, weight or metabolism?

Exploratory. Rules written 23 December 2026, before the data file was opened (it was downloaded at about the same minute).

## Where the question comes from
In a message of 23 December 2026, Professor Roy Taylor (Newcastle) wrote that relapse in DiRECT was mostly due to human factors and not to metabolic differences, and that people who relapsed did not differ in fasting insulin or C-peptide. We ask what the measurements show **before** relapse.

## Data
Original data of the figures of Al-Mrabeh et al. 2020, Cell Metabolism (https://doi.org/10.1016/j.cmet.2019.11.018), public, licence CC BY 4.0: https://doi.org/10.17632/8z6jfmvdtf.1
Newcastle part of the DiRECT trial. 13 people reached remission and relapsed by 24 months, 20 stayed in remission. Measured at 0, 5, 12 and 24 months.

## Already seen
The averages of Table 1 and Figure 6 of the article. In particular: between 5 and 24 months, people who relapsed regained 11.3 kg and the others 6.6 kg. At 12 months their average weight was 90.2 kg against 85.5 kg. So the direction for weight is known. What is not known: whether the values of one person can separate the two groups before relapse.

## Questions
1. **At 5 months**, when everyone is in remission, do the two groups differ?
2. **From 5 to 12 months**, among people still in remission at 12 months, does weight move first, or liver fat, blood fats, pancreas fat, or the first insulin response?

## Method
- For each measure: AUROC between people who relapse later and people who do not, with a 95% bootstrap interval.
- Main measure: weight change from 5 to 12 months. The others are secondary and shown together.
- If the file does not link the values of one person across measures or visits, question 2 is limited to what can be linked, and this is reported.

## Rules
- "Separates before relapse": the whole interval is above 0.5 (in the expected direction).
- "Weight comes first": the main measure separates, and no metabolic measure does better with an interval of the difference above 0.
- Otherwise undetermined.

## Limits known in advance
About 9 people who relapse are still in remission at 12 months. Only a very large difference can be seen. An absence of difference will not mean "no difference". One city, 98% white participants. Nothing on the life of the people: family, work, eating habits. This is the part that Professor Taylor considers the most important, and it is not in these data.

# Results (23 December 2026)
![Module 24](../../results/module24_relapse.png)

**Linking.** The file has no person number. Visits were linked by the baseline values of all measures. All 33 people could be linked, and the average weight regain matches the article (11.3 and 6.6 kg).

**People.** 13 relapsed by 24 months, 20 stayed in remission. At 12 months, 8 of the 13 were still in remission by both limits. The article counts 4 people already back to diabetes at 12 months, we count 5 above at least one limit.

AUROC, 0.5 means no difference, above 0.5 means worse in people who relapse later:

| Measure | At 5 months | Change from 5 to 12 months |
|---|---|---|
| **Weight (main: change)** | 0.53 (0.32 to 0.72) | **0.69 (0.44 to 0.91)** |
| Liver fat | 0.40 (0.20 to 0.61) | 0.52 (0.26 to 0.76) |
| Pancreas fat | 0.34 (0.17 to 0.54) | 0.72 (0.47 to 0.93) |
| Fat sent out by the liver | 0.53 (0.32 to 0.74) | 0.54 (0.29 to 0.79) |
| Fat from the liver in blood | 0.59 (0.39 to 0.79) | 0.53 (0.32 to 0.72) |
| Triglycerides | 0.67 (0.46 to 0.87) | 0.40 (0.19 to 0.63) |
| Fasting insulin | 0.52 (0.31 to 0.73) | 0.67 (0.41 to 0.89) |
| First insulin response | 0.62 (0.41 to 0.80) | 0.57 (0.32 to 0.81) |
| Fasting glucose | 0.65 (0.45 to 0.84) | 0.59 (0.34 to 0.81) |
| HbA1c | 0.65 (0.46 to 0.84) | 0.51 (0.29 to 0.74) |

Median weight regain from 5 to 12 months: 4.5 kg before relapse, 1.9 kg in people who stay in remission.

**By the rules: undetermined for both questions.** No interval is entirely above 0.5. "Weight comes first" is not shown.

## Reading
- At 5 months, just after weight loss, weight and fasting insulin are almost the same in the two groups (0.53 and 0.52). This agrees with what Professor Taylor wrote: fasting insulin does not tell who will relapse. With so few people, a moderate difference could still be missed.
- Between 5 and 12 months, the largest differences are in weight, pancreas fat and fasting insulin. They go in the direction expected by the authors' hypothesis. This is a pattern to test elsewhere, not a result.
- Twenty comparisons were made. One or two apparent differences would be expected by chance.

## What would settle it
With the difference seen for weight (0.69), about 24 people who relapse after 12 months and 60 who do not would be needed. For a smaller difference (0.60), about 93 and 232. DiRECT as a whole had 15 relapses between 12 and 24 months, as Professor Lean wrote. A larger remission programme is needed.

The life of the people (family, work, season) is not in these data.
