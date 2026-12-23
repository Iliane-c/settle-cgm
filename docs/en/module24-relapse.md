# Module 24: what comes first in relapse, weight or metabolism?

Exploratory. Rules written 23 December 2026, before the data file was downloaded.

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
