"""Module 7. One insulin cutoff, many laboratories: how much does detection depend on the lab?

What-if calculation. Method: docs/en/module7-one-cutoff-many-labs.md (written before the first run).
"""
import pandas as pd

from _common import plt, save
from settle.compensation import virtual_people
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, SEED, SSPG_RESISTANT
from settle.data import load_hall, normal_blood_tests
from settle.labs import detection_by_lab

LAB_CVS = (0, 0.12, 0.24, 0.66)   # between-assay CV: none, then lowest, median, highest in Marcovina et al. 2007
PEOPLE = 6000

hall = normal_blood_tests(load_hall()).dropna(subset=["insulin"])
groups = {"Hall et al. (real)": (hall.insulin, hall.sspg >= SSPG_RESISTANT)}
for k in (0.5, 1):
    people = virtual_people(PEOPLE, k, SEED)
    people = people[(people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)]
    groups[f"Model, k = {k}"] = (people.insulin, people.resistant)

table = pd.DataFrame([
    {"group": name, "resistant": int(resistant.sum()), "sensitive": int((~resistant).sum()), "lab_cv": cv, **row}
    for name, (insulin, resistant) in groups.items()
    for cv in LAB_CVS
    for row in detection_by_lab(insulin[resistant].to_numpy(), insulin[~resistant].to_numpy(), cv)
])

figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.2), sharey=True)
colours = {"Reads low": "#1f5fa8", "Typical": "0.45", "Reads high": "#d95f02"}
markers = {"Reads low": "v", "Typical": "o", "Reads high": "^"}
for axis, name in zip(axes, ("Hall et al. (real)", "Model, k = 0.5")):
    part = table[table.group == name]
    for lab, rows in part.groupby("lab", sort=False):
        axis.plot(rows.lab_cv * 100, rows.found, "-", marker=markers[lab], color=colours[lab], label=f"{lab}: found")
        axis.plot(rows.lab_cv * 100, rows.false_alarms, "--", marker=markers[lab], mfc="white", color=colours[lab],
                  label=f"{lab}: false alarms")
    axis.set(xlabel="Disagreement between labs (CV, %)", ylim=(-0.03, 1.03))
    axis.set_title(name, loc="left", fontsize=9)
axes[0].set_ylabel("Share of people")
axes[1].legend(loc="center left", bbox_to_anchor=(1.02, 0.5), fontsize=7)
save(table, figure, "module7_laboratories")
