"""Module 12. Normal blood tests, high insulin, and diabetes on the death certificate up to 30 years later.

NHANES III, phase 1 only. Plan written first: docs/en/module12-thirty-years.md
"""
import pandas as pd

from _common import plt, save
from settle.nhanes3 import load_nhanes3
from settle.survey import cox_survey

people = load_nhanes3(phase=1)
people = pd.get_dummies(people, columns=["ethnicity"], drop_first=True, dtype=float)
ethnicity = [c for c in people if c.startswith("ethnicity_")]
BASE = ["insulin_doubling", "woman", *ethnicity, "hba1c", "fasting_glucose"]
MODELS = (("Main: death with diabetes", "died_with_diabetes", [*BASE, "bmi"]),
          ("Same, without body mass index", "died_with_diabetes", BASE),
          ("Death from any cause", "died", [*BASE, "bmi"]))

print(f"People: {len(people)}, deaths: {people.died.sum()}, with diabetes: {people.died_with_diabetes.sum()}, "
      f"longest follow-up: {(people.leave - people.age).max():.1f} years\n")
results, rows = {}, []
for name, outcome, columns in MODELS:
    results[name] = cox_survey(people, columns, died=outcome)
    rows.append({"analysis": name, "people": len(people), "events": int(people[outcome].sum()),
                 **results[name].loc["insulin_doubling"]})
table = pd.DataFrame(rows)
print("Everything in the main model:\n", results[MODELS[0][0]].round(2), "\n")

figure, axis = plt.subplots(figsize=(6, 2.4))
y = range(len(table))[::-1]
axis.errorbar(table.hazard_ratio, y, xerr=[table.hazard_ratio - table.ci_low, table.ci_high - table.hazard_ratio],
              fmt="o", color="#1f5fa8", ms=4, lw=1)
axis.axvline(1, color="0.5", ls=":", lw=0.8)
axis.set_yticks(y, table.analysis + " (" + table.events.astype(str) + ")")
axis.set(xscale="log", xlabel="Hazard ratio per doubling of fasting insulin", ylim=(-0.6, 2.6))
axis.set_xticks([0.5, 0.7, 1, 1.5, 2, 3], ["0.5", "0.7", "1", "1.5", "2", "3"])
axis.minorticks_off()
save(table, figure, "module12_thirty_years")
