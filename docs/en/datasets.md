# Datasets

Checked 22 December 2026. Licences and access rules change: read them again before use. Do not commit participant data to this repository.

## Added 23 December 2026, for the chain of losses (see architecture.md)

| Dataset | Content | Access | Step |
|---|---|---|---|
| **NHANES** | US population survey: HbA1c, fasting glucose, fasting insulin. The insulin assay changed between 2011-2012 and 2013-2014, with 237 samples measured by both methods and published conversion equations | Open download: [survey](https://wwwn.cdc.gov/nchs/nhanes/), [insulin 2013-2014](https://wwwn.cdc.gov/Nchs/data/nhanes/Public/2013/DataFiles/INS_H.htm) | 3, 4 |
| **NHANES deaths** | Death follow-up to end of 2019 for 1999-2018 participants. Some values altered for privacy | Open download: [files](https://ftp.cdc.gov/pub/health_statistics/NCHs/datalinkage/linked_mortality/), [description](https://www.cdc.gov/nchs/linked-data/mortality-files/) | 5 |
| **NHANES III** (1988 to 1994) | Fasting insulin, insulin 2 hours after sugar (1991 to 1994, ages 40 to 74), deaths to end of 2019 with mention of diabetes | Open download: [survey](https://wwwn.cdc.gov/nchs/nhanes/nhanes3/), `bash scripts/download_nhanes3.sh` | 5 |
| **HumanIslets** | Islets from 547 donors with and without diabetes, insulin secretion, gene and protein data | Open: [site](https://www.humanislets.com/), [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12577030). Terms of use not found, read them first | 1 |
| **Islet single-cell atlas** | 245,878 cells, 48 donors: no diabetes, prediabetes, type 2 | Open: [Zenodo](https://zenodo.org/records/14656366) | 1 |
| **AEGIS** | 499 people without diabetes, sensor, HOMA-IR, 5 years, 22 new cases of diabetes | On request: marcos.pazos@usc.es ([article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9772988)) | 2, 5 |
| **Kobe** | 64 people without known diabetes, sensor and clamp | Sensor data public ([GitHub](https://github.com/HikaruSugimoto/CGM_AC)); the rest on request: ogawa@med.kobe-u.ac.jp, skuroda@bs.s.u-tokyo.ac.jp | 1, 2 |
| **DiRECT** | Diet trial, remission | Data sharing agreement, through Mike Lean (Mike.Lean@glasgow.ac.uk) or Roy Taylor (roy.taylor@newcastle.ac.uk). [Statement](https://link.springer.com/article/10.1007/s00125-023-06019-x) | 6 |

NIDDK repository (DPP, DPPOS, Look AHEAD): the lead applicant must be a permanent employee of an institution, with a signing official and ethics approval ([rules](https://repository.niddk.nih.gov/faq/)). Closed to us until there is a supervisor.

## Please download (or request), in this order

| Priority | What | How | Why |
|---|---|---|---|
| 1 | **AI-READI** | Create an account and accept the data licence yourself at [fairhub.io](https://fairhub.io/datasets/2) ([documentation](https://docs.aireadi.org/)). Ask for CGM and clinical laboratory data | Large test of Q1 |
| 2 | **Stanford study archive** | [metabolic_subphenotypes_db.zip](https://storage.googleapis.com/gbsc-gcp-project-ipop_public/metabolic_subphenotype_db/metabolic_subphenotypes_db.zip) | May hold more laboratory values than the GitHub tables (not inspected) |
| 3 | **Colas S1 File** | Open the [article](https://doi.org/10.1371/journal.pone.0225817), Supporting information | Fixes the link between curves and records |

## Already obtained

| Dataset | Content | Licence | Link |
|---|---|---|---|
| Stanford, Metwally | CGM, SSPG, disposition index; 29 people with CGM and SSPG usable | Code MIT; no separate data licence found | [GitHub](https://github.com/aametwally/Metabolic_Subphenotype_Predictor), [related page](https://cgmdb.stanford.edu/data/) |
| Stanford, Hall 2018 | 57 people, CGM; 40 with complete data used | See article (CC BY) | [article](https://doi.org/10.1371/journal.pbio.2005143), [GlucoBench copy](https://github.com/IrinaStatsLab/GlucoBench) |
| Colas 2019 | 208 people, 48 h, 17 later diabetes | See article | [GlucoBench copy](https://github.com/IrinaStatsLab/GlucoBench) |
| CGMacros | 45 people, meals logged, about 10 days | CC BY-NC-SA 4.0 | [PhysioNet](https://doi.org/10.13026/3z8q-x658) |

## Other open data

| Dataset | Content | Link |
|---|---|---|
| BIG IDEAs | Normal glucose and prediabetes, CGM and wristband | [PhysioNet](https://doi.org/10.13026/zthx-5212) |
| Shanghai T2DM | 100 people with type 2 diabetes | [figshare](https://doi.org/10.6084/m9.figshare.c.6310860) |

## On request (institution usually required)

| Dataset | Content | How |
|---|---|---|
| AEGIS (Spain) | About 500 people without diabetes, about 6 years follow-up | [Corresponding author](https://doi.org/10.1515/almed-2025-0011) |
| Human Phenotype Project | Thousands of people with 14 days of CGM | [site](https://humanphenotypeproject.org/), info@pheno.ai |
| NIDDK trials | [DPPOS](https://repository.niddk.nih.gov/studies/dppos/), [Look AHEAD](https://repository.niddk.nih.gov/studies/look-ahead/), [GRADE](https://repository.niddk.nih.gov/study/151) | NIDDK request with an institution |

## Catalogues
[Awesome-CGM](https://github.com/IrinaStatsLab/Awesome-CGM), [Glucose-ML](https://github.com/Augmented-Health-Lab/Glucose-ML-Project).
