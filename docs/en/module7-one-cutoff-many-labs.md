# Module 7: one insulin cutoff, many laboratories

## Question
Fasting insulin finds resistant people that glucose tests cannot see (modules 4 and 6). If one national cutoff were used, how much would detection depend on which laboratory measured the blood?

## Method (written before the first run)
- Each laboratory multiplies every insulin value by its own constant factor, drawn from a log-normal distribution with median 1 and a coefficient of variation (CV) between laboratories.
- CV values: 0, 12, 24 and 66%. The last three are the lowest, median and highest between-assay CVs of the American Diabetes Association workgroup (Marcovina et al. 2007, read in abstract).
- The cutoff is set once, with no laboratory error, to leave 90% of sensitive people without an alert. It then stays fixed.
- Two groups with normal blood tests: Hall et al. 2018 (real data, people with an insulin value) and the module 6 virtual people (k = 0.5 and k = 1).
- Outcome: share of resistant people found and share of false alarms, in a laboratory that reads low (10th percentile), a typical one (median) and one that reads high (90th percentile).
- No statistical test: this is a what-if calculation. Hall is small, so its numbers move in steps of one person.

## Results
Shares found and false alarms with one fixed cutoff. Full table: results/module7_laboratories.csv.

| Group | Lab disagreement (CV) | Lab reads low: found / false alarms | Typical lab | Lab reads high |
|---|---|---|---|---|
| Hall, 9 resistant, 17 sensitive | 12% | 4 of 9 / 1 of 17 | 5 of 9 / 2 of 17 | 6 of 9 / 4 of 17 |
| Hall | 24% | 3 of 9 / 1 of 17 | 5 of 9 / 2 of 17 | 7 of 9 / 8 of 17 |
| Hall | 66% | 2 of 9 / 0 of 17 | 5 of 9 / 2 of 17 | 9 of 9 / 13 of 17 |
| Model, k = 0.5 | 24% | 27% / 1% | 70% / 10% | 94% / 37% |
| Model, k = 1 | 24% | 46% / 1% | 81% / 10% | 97% / 37% |

Reading: with the median disagreement of the workgroup (24%), the same blood sent to two laboratories can lead to very different answers. In the model, a resistant person is found 27% of the time in a low-reading laboratory and 94% in a high-reading one (k = 0.5).

## What is not new
- Insulin assays disagree, and this changes HOMA-IR cutoffs: Marcovina et al. 2007 (https://experts.umn.edu/en/publications/standardization-of-insulin-immunoassays-report-of-the-american-di/), Manley et al. 2008 (https://pmc.ncbi.nlm.nih.gov/articles/PMC2518363), Tohidi et al. 2017 (https://pubmed.ncbi.nlm.nih.gov/28150502/), Matli et al. 2021 (https://doi.org/10.1515/cclm-2021-0643).
- Still true in 2025: Rohlfing et al. (https://doi.org/10.1515/cclm-2025-0552) call for standardization.
- What we did not find in a quick search: the cost of this disagreement counted in missed people, measured against SSPG, among people with normal blood tests. This needs a proper search before any claim.

## Limits
- Each lab error is a constant factor. Real assays also disagree person by person, and more at low values, so the true loss may be larger.
- The CVs come from 12 methods tested before 2007, read in an abstract. Today's laboratories may agree better.
- A laboratory that uses its own cutoff avoids most of this problem. The calculation is about one shared cutoff.
- Hall has 26 people. The cutoff was set and tested on the same people, so the detection shares are optimistic.
