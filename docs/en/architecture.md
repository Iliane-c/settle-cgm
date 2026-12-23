# Architecture of the project

Written 23 December 2026. Replaces section 4 of thresholds-history-and-architecture.md. Status: proposal, to be confirmed.

## What is wrong with "theory, simulation, data"
- It sorts the work by method, not by question. Three piles can grow without ever answering one thing.
- It has no outcome. Nothing in it says whether a missed person later becomes ill.
- It has no stopping rule. No result can close a layer.
- The social question (why are these people not detected?) has no place in it.

## Options compared
| Architecture | Organised by | Strength | Weakness |
|---|---|---|---|
| A. Three layers | Method | Easy to explain | No single answer |
| B. Path of the disease: hidden, tipping, diagnosed, recovery | Time | Close to biology | Needs people followed for years. Models of it already exist |
| C. Chain of losses: from the body to the doctor | Where people are lost | One question, one number per step, each step can fail alone. Includes the social question | Steps come from different cohorts, so they cannot simply be multiplied |

## Proposed: C, with theory, simulation and data used inside each step
Question: **between the body and the doctor, where are insulin-resistant people lost, and which loss could be repaired first?**

| Step | Why a person is lost | What we have | What is missing | What would close the step |
|---|---|---|---|---|
| 1. Body | The pancreas compensates, glucose stays normal | Module 6 (model), module 9 (organ donors) | Insulin secretion measured in the same people | Resistant people missed by glucose do not have higher insulin |
| 2. Test | Glucose is measured, insulin is not | Modules 1 and 4 (Hall, small, exploratory) | Confirmation (plan to be public first), then Kobe | Insulin finds no more people than the sensor |
| 3. Laboratory | Insulin assays disagree | Module 7 (calculation), module 8 (NHANES): 6% change side | Disagreement person by person | The change of assay hardly moves the number of people above a cutoff |
| 4. Cutoff | Limits were set on eye damage | History note, module 8 (NHANES): 27% | The same with a reference measure of resistance | Few people have normal tests and high insulin |
| 5. Consequence | Are missed people really at risk? | Module 8 (deaths): undetermined. Module 10 (sugar drink): twice as many hidden cases, but insulin no better than body mass index. Module 13: insulin adds almost nothing to known facts. Module 12 (30 years): undetermined | Follow-up: AEGIS (diabetes) | Missed people have no more diabetes later than others |
| 6. Recovery | Would finding them earlier help? | State of the art | DiRECT | Out of reach for now, kept as a perspective |

Step 5 decides whether the rest matters. If missed people do not become ill more often, the blind spot is real but harmless, and we say so.

## Correction on early warning signals
An earlier note said that no study was found applying critical slowing down to glucose sensors. That was too strong. Rising autocorrelation is one of its classic signs, and Sugimoto et al. 2025 (https://doi.org/10.1038/s43856-025-00819-5) already use the autocorrelation of sensor glucose, with a simulation of why it changes before fasting glucose. A module on this would have to add something to that work. It is no longer a priority.
