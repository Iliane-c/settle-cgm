# Why the diagnostic thresholds are what they are, and the three-layer research architecture

Written 23 December 2026 from abstracts and summaries found by web search, not from full texts. Check each number against its paper before reuse.

## 1. Where the thresholds come from
| Step | What was done | Source |
|---|---|---|
| Before 1997 | Fasting plasma glucose (FPG) cut point of 140 mg/dL, from the 1979 national and later WHO reports | https://www.jci.org/references/scholar/27258/B84 |
| 1997 | Expert committee lowered FPG to 126 mg/dL (7.0 mmol/L). Basis: the observed link between glucose and retinopathy in three cross-sectional studies | https://pmc.ncbi.nlm.nih.gov/articles/2797382 |
| 2009 | International Expert Committee added HbA1c 6.5%, based on the relation between glucose levels and retinopathy | https://pmc.ncbi.nlm.nih.gov/articles/PMC2699715 |
| Caveat | Most HbA1c and retinopathy studies are cross-sectional and longitudinal studies are needed. For other complications no threshold could be identified | https://pmc.ncbi.nlm.nih.gov/articles/PMC3848642 |

Reading: the cut points mark the glucose level where an eye complication becomes detectable. They were not set to mark where insulin resistance or beta-cell compensation begins, so by construction they detect a late consequence. This is our reading of the sources above, not a statement made by those papers.

## 2. What the thresholds miss
- HbA1c 6.5% classifies about one third fewer people than FPG 126. https://pmc.ncbi.nlm.nih.gov/articles/PMC3086708
- NHANES III: sensitivity of HbA1c 6.5% was 47% against one fasting glucose of 126 or more, 67% against repeated fasting glucose. https://pmc.ncbi.nlm.nih.gov/articles/PMC3005486
- Against the oral glucose tolerance test, sensitivity 24.2% in one US analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC4366186
- These numbers compare glucose tests with other glucose tests. They say nothing about people with normal glucose who are insulin resistant, which is the question of module 1. There, in the data of Hall et al. 2018, the blood tests find 0 of 11 resistant people by construction (normal tests are the selection rule). The figure of 3 of 11 is our own calculation for the glucose sensor, not a result stated in the paper and not a blood test result.

## 3. Cell level: what to draw
Healthy beta cell: glucose enters, is metabolised, ATP rises, the K-ATP channel closes, calcium enters, insulin granules are released. Compensation: more cells and more secretion per cell, so glucose stays normal.

Failing beta cell, as described in reviews: glucotoxicity, lipotoxicity, amyloid and cytokines act through oxidative stress, inflammation and endoplasmic reticulum stress (https://pmc.ncbi.nlm.nih.gov/articles/PMC4008003). Sustained stress adds mitochondrial dysfunction and loss of cell mass. Cells can dedifferentiate, described as potentially reversible (https://pmc.ncbi.nlm.nih.gov/articles/PMC10474037, https://pmc.ncbi.nlm.nih.gov/articles/PMC8428079).

Diagrams planned: healthy, compensating, stressed, dedifferentiated, recovery. Each arrow needs a source before a figure goes into a paper.

## 4. Architecture: three layers crossed
**Replaced by [architecture.md](architecture.md).** Kept here as a record.

| Layer | Question | Output | Status |
|---|---|---|---|
| Theory | Why do thresholds miss early disease, and what changes in the cell at each stage? | This note, cell diagrams, reading list | started |
| Simulation | What would a better detector see, and what separates recoverable from non-recoverable states? | Module 6 (compensation), module 7 (one cutoff, many laboratories), module 8 (bistability, early warning) | 6 and 7 done, 8 planned |
| Data | Do real sensor and insulin data show it? | Module 1 on the confirmation set after the public plan, modules 4 and 5 exploratory | module 1 waits for the OSF deposit |

Crossing rule: a simulation result becomes a data hypothesis only if it states a number that real data could contradict. A data result is explained by theory only if the simulation reproduces it without being tuned to it.

## 5. Candidate better detectors (to test, not claimed)
1. Fasting insulin, since compensation shows there first in the module 6 simulation.
2. Sensor shape features (return time after meals, variability), only if reproducible in real traces.
3. A combination, judged against clamp or SSPG, not against another glucose test.

## 6. Open points
- No cohort yet with sensor, fasting insulin and a reference measure of insulin resistance in the same people.
- Thresholds based on future diabetes already exist, so this idea is not new. Examples: Framingham Offspring (https://pmc.ncbi.nlm.nih.gov/articles/PMC2519012), Peru, HOMA-IR 2.8 (https://doi.org/10.1155/2018/7434918), China, 15 years (https://pmc.ncbi.nlm.nih.gov/articles/PMC5033570). Framingham found no natural threshold: risk rises steadily. In the Hoorn Study, fasting glucose was more strongly linked to later diabetes than fasting insulin (https://doi.org/10.1007/s00125-017-4452-7). This is evidence against insulin as a simple replacement and must be cited.
- One practical obstacle is that laboratories do not measure insulin alike: see module7-one-cutoff-many-labs.md.
