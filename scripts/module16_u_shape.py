"""Module 16 (exploratory). Is the risk lowest for middle values of insulin? Rule first: docs/en/module16-u-shape.md"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.added_value import design, logistic
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX
from settle.nhanes import load_nhanes
from settle.nhanes3 import load_nhanes3
from settle.survey import jackknife

KNOWN = ["age", "woman", "bmi", "fasting_glucose", "hba1c"]

recent = load_nhanes()
recent = recent[(recent.hba1c < HBA1C_MAX) & (recent.fasting_glucose < FASTING_GLUCOSE_MAX)
                & recent.glucose_2h.notna() & (recent.drink_weight > 0) & recent.bmi.notna()]
recent = recent.assign(weight=recent.drink_weight)
old = load_nhanes3(phase=1)
old = old[old.glucose_2h.notna() & old.age.between(40, 74)]

rows, shapes = [], {}
for name, people in (("NHANES 2005 to 2016 (idea)", recent), ("NHANES III, phase 1 (test)", old)):
    case = (people.glucose_2h >= 140).to_numpy()
    log = np.log(people.insulin)
    z = ((log - log.mean()) / log.std()).to_numpy()
    known = design(people, KNOWN)
    x = np.column_stack([known, z, z**2])
    value, low, high = jackknife(people, lambda w: logistic(x, case, w)[-2:])
    for i, term in enumerate(("Slope", "Curve (above 0 = U shape)")):
        rows.append({"data": name, "people": len(people), "cases": int(case.sum()), "term": term,
                     "coefficient": value[i], "ci_low": low[i], "ci_high": high[i]})

    third = pd.qcut(people.insulin, 3, labels=False).to_numpy()

    def ratio(w):
        expected = 1 / (1 + np.exp(-known @ logistic(known, case, w)))
        return [(w * case)[third == t].sum() / (w * expected)[third == t].sum() for t in range(3)]

    shapes[name] = jackknife(people, ratio)
table = pd.DataFrame(rows)

figure, axis = plt.subplots(figsize=(5, 3))
for shift, (name, (value, low, high)), colour, marker in zip((-0.06, 0.06), shapes.items(), ("0.5", "#1f5fa8"), "so"):
    print(name, "observed / expected by third of insulin:", np.round(value, 2), np.round(low, 2), np.round(high, 2))
    axis.errorbar(np.arange(3) + shift, value, yerr=[value - low, high - value], fmt=f"{marker}-", color=colour, ms=4, lw=1, label=name)
axis.axhline(1, color="0.5", ls=":", lw=0.8)
axis.set_xticks(range(3), ["Low third", "Middle third", "High third"])
axis.set(xlabel="Fasting insulin", ylabel="Hidden cases, observed / expected", ylim=(0, None))
axis.legend(fontsize=7)
save(table, figure, "module16_u_shape")
