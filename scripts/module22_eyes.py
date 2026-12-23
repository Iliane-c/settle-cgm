"""Module 22 (exploratory). Do hidden cases already have damage in the eyes? Rules first: docs/en/module22-eyes.md"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.added_value import design, logistic
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX
from settle.nhanes import _read, load_nhanes
from settle.survey import jackknife, weighted_auroc

BASE = ["age", "woman", "pressure"]
TESTS = {"hba1c": "HbA1c", "fasting_glucose": "Fasting glucose", "glucose_2h": "2-hour glucose"}

p = load_nhanes()
p = p[p.cycle.isin(["D", "E"]) & (p.age >= 40) & p.glucose_2h.notna() & (p.drink_weight > 0)]
eyes = pd.concat([_read(f"OPXRET_{c}", ["OPDURET"]) for c in "DE"]).OPDURET
readings = pd.concat([_read(f"BPX_{c}", [f"BPXSY{i}" for i in range(1, 5)]) for c in "DE"])
p = p.assign(weight=p.drink_weight, level=eyes.reindex(p.index), pressure=readings.mean(axis=1).reindex(p.index))
print(f"{len(p)} people, {p.level.isna().sum()} without a readable photograph, {(p.level == 12).sum()} with another eye disease")
p = p[p.level.notna() & (p.level != 12)].dropna(subset=["pressure"])
p["hidden"] = (p.glucose_2h >= 140).astype(float)
normal = p[(p.hba1c < HBA1C_MAX) & (p.fasting_glucose < FASTING_GLUCOSE_MAX)]


def odds(d, columns, limit):
    """Odds ratios of damage: per standard deviation, or yes against no for `hidden`."""
    y, k = (d.level >= limit).to_numpy(), len(BASE) + 1
    x = design(d, [*BASE, *columns])
    scale = np.array([1 / d[c].std(ddof=0) if c == "hidden" else 1 for c in columns])
    return np.exp(np.array(jackknife(d, lambda w: logistic(x, y, w)[k:] * scale)))


rows = []


def add(question, d, columns, names, limit):
    for name, v, l, h in zip(names, *odds(d, columns, limit)):
        rows.append({"question": question, "what": name, "damage from level": limit, "people": len(d),
                     "with damage": int((d.level >= limit).sum()), "odds ratio": v, "ci_low": l, "ci_high": h})


for limit in (14, 20):
    add("Normal tests", normal, ["hidden"], ["140 or more after sugar"], limit)
    for c, name in TESTS.items():
        add("Everyone, test alone", p, [c], [name], limit)
    add("Everyone, three tests together", p, list(TESTS), TESTS.values(), limit)
table = pd.DataFrame(rows)

for limit in (14, 20):
    print(pd.crosstab(normal.hidden.map({0: "below 140", 1: "hidden case"}), normal.level >= limit, margins=True), "\n")
damage = (p.level >= 14).to_numpy()
area = np.array(jackknife(p, lambda w: [weighted_auroc(p[c].to_numpy(float), damage, w) for c in TESTS])).T
print("AUROC for damage, described only:\n", pd.DataFrame(area, TESTS.values(), ["value", "ci_low", "ci_high"]).round(2), "\n")

part = table[table["damage from level"] == 14]
y = np.array([7.5, 6, 5, 4, 2.5, 1.5, 0.5])
figure, axis = plt.subplots(figsize=(6.2, 3.3))
axis.errorbar(part["odds ratio"], y, xerr=[part["odds ratio"] - part.ci_low, part.ci_high - part["odds ratio"]], fmt="none", color="0.4", lw=1)
axis.scatter(part["odds ratio"], y, color=["#d95f02"] + ["#1f5fa8"] * 6, s=24, zorder=3)
axis.axvline(1, color="0.5", ls=":", lw=0.8)
axis.set_yticks(y, ["Normal tests: hidden cases", *(f"{n}, alone" for n in TESTS.values()), *(f"{n}, with the others" for n in TESTS.values())])
axis.set(xlabel="Odds of eye damage (1 = no link; tests: per standard deviation)", xscale="log")
axis.set_xticks([0.5, 1, 2, 3], ["0.5", "1", "2", "3"])
axis.minorticks_off()
save(table, figure, "module22_eyes")
