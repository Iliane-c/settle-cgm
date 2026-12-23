"""Module 20 (exploratory). Do hidden cases die earlier? Rules first: docs/en/module20-does-it-matter.md"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX
from settle.nhanes import load_nhanes
from settle.survey import cox_survey

BASE = ["woman", "bmi", "current", "former"]

p = load_nhanes()
p = p[p.glucose_2h.notna() & (p.drink_weight > 0)].dropna(subset=["bmi", "smoking", "died", "years"]).query("years > 0")
p = p.assign(weight=p.drink_weight, leave=p.age + p.years, current=p.smoking == "current", former=p.smoking == "former",
             high_2h=p.glucose_2h >= 140, per_20=p.glucose_2h / 20, log_insulin=np.log(p.insulin), start=p.age.astype(float))
is_normal = (p.hba1c < HBA1C_MAX) & (p.fasting_glucose < FASTING_GLUCOSE_MAX)
normal, abnormal = p[is_normal], p[~is_normal]
late = normal[normal.years > 2].assign(start=lambda d: d.age + 2)

rows = []
for name, d, column, extra in (
        ("Normal tests: 140 or more (main)", normal, "high_2h", []),
        ("Also adjusted for glucose, HbA1c, insulin", normal, "high_2h", ["fasting_glucose", "hba1c", "log_insulin"]),
        ("Without the first 2 years", late, "high_2h", []),
        ("40 and over", normal[normal.age >= 40], "high_2h", []),
        ("Normal tests: per 20 mg/dL", normal, "per_20", []),
        ("Abnormal tests: 140 or more", abnormal, "high_2h", [])):
    ratio = cox_survey(d, [column, *BASE, *extra], entry="start").loc[column]
    exposed = d[d.high_2h]
    rows.append({"group": name, "people": len(d), "deaths": int(d.died.sum()), "hidden_people": len(exposed),
                 "hidden_deaths": int(exposed.died.sum()), **ratio})
table = pd.DataFrame(rows)
print(f"Median follow-up, normal tests: {normal.years.median():.1f} years. Median age: hidden {normal.age[normal.high_2h].median():.0f}, others {normal.age[~normal.high_2h].median():.0f}\n")

figure, axis = plt.subplots(figsize=(6, 2.8))
y = np.arange(len(table))[::-1]
axis.errorbar(table.hazard_ratio, y, xerr=[table.hazard_ratio - table.ci_low, table.ci_high - table.hazard_ratio], fmt="none", color="0.4", lw=1)
axis.scatter(table.hazard_ratio, y, color=["#1f5fa8"] * 5 + ["0.45"], s=24, zorder=3)
axis.axvline(1, color="0.5", ls=":", lw=0.8)
axis.set_yticks(y, table.group)
axis.set(xlabel="Risk of death (1 = same as below 140)", xscale="log")
axis.set_xticks([0.5, 1, 1.5, 2, 3], ["0.5", "1", "1.5", "2", "3"])
axis.minorticks_off()
save(table, figure, "module20_does_it_matter")
