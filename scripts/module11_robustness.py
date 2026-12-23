"""Module 11 (exploratory). Can we break the 27%? Plan: docs/en/module11-robustness.md"""
import numpy as np
import pandas as pd
from scipy.stats import norm

from _common import plt, save
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, RESULTS
from settle.nhanes import TOSOH, load_nhanes
from settle.survey import share

DAY_TO_DAY = (0, 0.15, 0.20, 0.25, 0.30)      # within-person CV of fasting insulin
A1_LIMIT, A2_LIMIT = 0.20, 0.25

people = load_nhanes()
people = people[people.cycle.isin(TOSOH)].assign(weight=lambda d: d.weight / len(TOSOH))
usual = (people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)
strict = (people.hba1c < 5.5) & (people.fasting_glucose < 95)
homa = people.insulin * people.fasting_glucose / 405

# 1. Every definition
rows = []
for tests, normal in (("Usual limits", usual), ("Stricter limits", strict)):
    for name, high in (("Insulin 10", people.insulin >= 10), ("Insulin 12", people.insulin >= 12),
                       ("Insulin 15", people.insulin >= 15), ("HOMA-IR 2.6", homa >= 2.6)):
        a1, a2 = share(people, high, normal), share(people, people.bmi < 30, normal & high & people.bmi.notna())
        rows.append({"normal_tests": tests, "high_insulin": name, "a1": a1[0], "a1_low": a1[1], "a1_high": a1[2],
                     "a2": a2[0], "a2_low": a2[1], "a2_high": a2[2]})
table = pd.DataFrame(rows)

# 2. Who they are
groups = {
    "Age": pd.cut(people.age, [19, 39, 59, 120], labels=["20 to 39", "40 to 59", "60 or more"]),
    "Sex": people.woman.map({0: "Men", 1: "Women"}),
    "Ethnicity": people.ethnicity.map({1: "Mexican American", 2: "Other Hispanic", 3: "White", 4: "Black", 5: "Other"}),
    "Body mass index": pd.cut(people.bmi, [0, 25, 30, 200], right=False, labels=["Below 25", "25 to 30", "30 or more"]),
}
high = people.insulin >= 10
who = pd.DataFrame([{"by": by, "group": g, "people": int((usual & (col == g)).sum()),
                     **dict(zip(("share", "ci_low", "ci_high"), share(people, high, usual & (col == g))))}
                    for by, col in groups.items() for g in col.dropna().unique()]).sort_values(["by", "group"])
who.to_csv(RESULTS / "module11_who.csv", index=False)

# 3. One sample or usual level: log insulin = usual level + day-to-day noise. Shrink the observed values
# towards the mean so that their spread equals the spread of usual levels (National Research Council method).
log = np.log(people.insulin[usual])
w = people.weight[usual]
mean = np.average(log, weights=w)
spread = np.average((log - mean) ** 2, weights=w)
usual_level = []
for cv in DAY_TO_DAY:
    noise = np.log(1 + cv**2)
    shrunk = np.exp(mean + (np.log(people.insulin) - mean) * np.sqrt(1 - noise / spread))
    a1 = share(people, shrunk >= 10, usual)
    a2 = share(people, people.bmi < 30, usual & (shrunk >= 10) & people.bmi.notna())
    usual_level.append({"day_to_day_cv": cv, "a1": a1[0], "a1_low": a1[1], "a1_high": a1[2],
                        "a2": a2[0], "a2_low": a2[1], "a2_high": a2[2]})
usual_level = pd.DataFrame(usual_level)
usual_level.to_csv(RESULTS / "module11_usual_level.csv", index=False)

print(who.round(2).to_string(index=False), "\n\n", usual_level.round(3).to_string(index=False), "\n")

fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3.6), sharey=True)
y = np.arange(len(table))[::-1]
for axis, key, limit, title in ((left, "a1", A1_LIMIT, "High insulin among normal tests"),
                                (right, "a2", A2_LIMIT, "Not obese among these people")):
    value = table[key] * 100
    axis.errorbar(value, y, xerr=[value - table[f"{key}_low"] * 100, table[f"{key}_high"] * 100 - value],
                  fmt="o", ms=4, lw=1, color="#1f5fa8")
    axis.axvline(limit * 100, color="0.4", ls=":", lw=1)
    axis.set(xlabel="Share (%), dotted: limit in the draft plan", xlim=(0, None))
    axis.set_title(title, loc="left", fontsize=9)
left.set_yticks(y, table.high_insulin + ", " + table.normal_tests.str.lower())
save(table, fig, "module11_robustness")
