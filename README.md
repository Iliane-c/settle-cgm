# SETTLE

**Question.** When blood tests look normal, how much insulin resistance does a glucose sensor miss, why, and which signal recovers it?

Results: [RESULTS.md](RESULTS.md). Architecture: [docs/en/architecture.md](docs/en/architecture.md). Plan written before the first analysis: [docs/en/analysis-plan-blind-spot.md](docs/en/analysis-plan-blind-spot.md).

## Run it (macOS or Linux)
Once:
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py
```
Then, in each new terminal:
```
source .venv/bin/activate
python scripts/run_all.py
python -m pytest
```
`run_all.py` writes `results/`. `download_data.py` fetches Hall et al. 2018. `bash scripts/download_nhanes.sh` fetches NHANES (module 8) and `bash scripts/download_nhanes3.sh` NHANES III (module 12). CGMacros (module 5) must be placed in `data/CGMacros/`, `annotated_meta.txt` (module 9) in `data/islets/`, and the folders of https://doi.org/10.17632/8z6jfmvdtf.1 (module 24) in `data/direct/`. The `data/` folder is never committed.

## Layout
```
src/settle/config.py     every threshold, in one place
src/settle/data.py       one loader per cohort, one row per person
src/settle/features.py   summary of a sensor trace
src/settle/stats.py      AUROC, detection, bootstrap
scripts/module*.py       one question per file (modules 6 and 7: calculations)
tests/                   cases with a known answer
results/                 one table and one figure per module
```

## Modules
| Module | Question | Status |
|---|---|---|
| 1. Blind spot (main result) | How many resistant people does the sensor miss? | Run on Hall |
| 2. Explanation | Are they missed because insulin secretion compensates? | Planned in [preregistration](docs/en/preregistration.md) |
| 3. Challenge | Does a sugar drink reveal them better than daily life? | Waits for plan deposit |
| 4. Repair | Does another measure find them? | Run on Hall, exploratory |
| 5. Robustness | Do two sensors tell the same story? | Run on CGMacros, exploratory |
| 6. Model | What does beta-cell compensation predict for sensor and insulin? | Simulation, [model-prediction](docs/en/model-prediction.md) |
| 7. Laboratories | If one insulin cutoff were used, how much would detection depend on the lab? | What-if calculation, [module 7](docs/en/module7-one-cutoff-many-labs.md) |
| 8. Population | How many people have normal blood tests and high insulin, and do they die earlier? | Run on NHANES, [plan and results](docs/en/module8-nhanes-plan.md) |
| 9. Islets | Do beta cells fall before or after diagnosis? | Run on organ donors, exploratory, [module 9](docs/en/module9-islets.md) |
| 10. Warning sign | Behind normal tests, does high insulin go with a failing response to sugar? | Run on NHANES, [plan and results](docs/en/module10-sugar-drink.md) |
| 11. Robustness | Does the result of module 8 hold under other definitions? | Exploratory, [module 11](docs/en/module11-robustness.md) |
| 12. Thirty years later | Does high insulin behind normal tests go with later diabetes? | Run on NHANES III phase 1, undetermined, [module 12](docs/en/module12-thirty-years.md) |
| 13. Added value | What does insulin add to age, sex, weight and normal test values? | Exploratory, adds little, [module 13](docs/en/module13-added-value.md) |
| 14. Sensor and sugar | Behind normal tests, does a sensor follow the response to sugar? | Exploratory, Hall, [module 14](docs/en/module14-after-meals.md) |
| 15. Attacks | Do modules 13 and 14 survive? | Yes, softened, [module 15](docs/en/module15-attacks.md) |
| 16. U shape | Is the risk lowest for middle values of insulin? | Not seen again, [module 16](docs/en/module16-u-shape.md) |
| 17. What we need | How many people would settle the sensor result, and who has them? | About 240, [module 17](docs/en/module17-what-we-need.md) |
| 18. Measure and test | Which sensor measure, and is the planned test honest? | Mean glucose, about 2% false alarms, [module 18](docs/en/module18-measure-and-days.md) |
| 19. HbA1c | Is HbA1c itself a good test? | Rarely wrong when high, misses most cases, [module 19](docs/en/module19-hba1c.md) |
| 20. Does it matter? | Do hidden cases die earlier? | Undetermined, points to yes, [module 20](docs/en/module20-does-it-matter.md) |
| 21. Who to test | Who should take the sugar test? | 30% tested, 54% of cases found, [module 21](docs/en/module21-who-to-test.md) |
| 22. Eyes | Do hidden cases already have eye damage? | No sign of it, few people, [module 22](docs/en/module22-eyes.md) |
| 23. Second test | Would hidden cases still be cases on another day? | About half or a little less, [module 23](docs/en/module23-second-test.md) |
| 24. Relapse | After remission, what moves first, weight or metabolism? | Undetermined, few people, [module 24](docs/en/module24-relapse.md) |

All modules are exploratory. The current confirmation plan is [version 2, the sensor question](docs/en/plan-v2-sensor.md) (`scripts/confirm_sensor.py`), not registered yet. A two-page [summary](docs/en/summary.md) presents the project. Older plans: [version 1](docs/en/frozen-plan.md) on NHANES 2021 to 2023 (`scripts/confirm_nhanes.py`) and the Metwally et al. 2025 cohort. `scripts/confirm_metwally.py` runs only after the plan is public.
