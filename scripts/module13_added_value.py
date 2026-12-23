"""Module 13 (exploratory). What does fasting insulin add to age, sex, body mass index and normal test values?

Plan written first: docs/en/module13-added-value.md
"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.added_value import design, folds, held_out_auroc
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, SEED
from settle.nhanes import load_nhanes
from settle.nhanes3 import load_nhanes3
from settle.survey import jackknife

KNOWN = ["age", "woman", "bmi", "fasting_glucose", "hba1c"]
USEFUL = 0.02

recent = load_nhanes()
recent = recent[(recent.hba1c < HBA1C_MAX) & (recent.fasting_glucose < FASTING_GLUCOSE_MAX)
                & recent.glucose_2h.notna() & (recent.drink_weight > 0) & recent.bmi.notna()]
recent = recent.assign(weight=recent.drink_weight)
old = load_nhanes3(phase=1)
old = old[old.glucose_2h.notna() & old.age.between(40, 74)]

rows = []
for name, people in (("NHANES 2005 to 2016", recent), ("NHANES III, phase 1", old)):
    people = people.assign(log_insulin=np.log(people.insulin))
    hidden = (people.glucose_2h >= 140).to_numpy()
    fold = folds(people, seed=SEED)
    models = [design(people, c) for c in (KNOWN, [*KNOWN, "log_insulin"], [c for c in KNOWN if c != "bmi"],
                                          [*(c for c in KNOWN if c != "bmi"), "log_insulin"])]

    def gains(w):
        a = [held_out_auroc(x, hidden, w, fold) for x in models]
        return [a[0], a[1], a[1] - a[0], a[3] - a[2]]

    value, low, high = jackknife(people, gains)
    for what, v, l, h in zip(("Known facts", "Known facts + insulin", "Gain from insulin", "Gain if weight is unknown"),
                             value, low, high):
        rows.append({"data": name, "people": len(people), "hidden_cases": int(hidden.sum()), "what": what,
                     "value": v, "ci_low": l, "ci_high": h})
table = pd.DataFrame(rows)

part = table[table.what.str.startswith("Gain")]
figure, axis = plt.subplots(figsize=(6.4, 2.6))
y = np.arange(len(part))[::-1]
axis.errorbar(part.value, y, xerr=[part.value - part.ci_low, part.ci_high - part.value], fmt="o", color="#1f5fa8", ms=4, lw=1)
axis.axvline(0, color="0.5", lw=0.8, ls=":")
axis.axvline(USEFUL, color="#d95f02", lw=0.8, ls="--")
axis.text(USEFUL, len(part) - 0.45, " useful from here", color="#b34700", fontsize=7, va="bottom")
axis.set_yticks(y, part.what + "\n" + part.data)
axis.set(xlabel="Gain in AUROC on people not used to fit the model", ylim=(-0.6, len(part)))
save(table, figure, "module13_added_value")
