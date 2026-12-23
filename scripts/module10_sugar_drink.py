"""Module 10. Behind normal blood tests, does high insulin go with a failing response to sugar?

NHANES 2005 to 2016. Plan written first: docs/en/module10-sugar-drink.md
"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, RESULTS
from settle.nhanes import load_nhanes
from settle.survey import jackknife, weighted_auroc

HIGH_INSULIN, HIGH_2H = 10, 140      # uU/mL, mg/dL
MEASURES = {"insulin": "Fasting insulin", "bmi": "Body mass index", "age": "Age",
            "fasting_glucose": "Fasting glucose", "hba1c": "HbA1c"}

people = load_nhanes()
people = people[(people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)
                & people.glucose_2h.notna() & (people.drink_weight > 0) & people.bmi.notna()]
people = people.assign(weight=people.drink_weight)
hidden = (people.glucose_2h >= HIGH_2H).to_numpy()
high = (people.insulin >= HIGH_INSULIN).to_numpy()
print(f"People: {len(people)}, hidden cases: {hidden.sum()} (of which 200 or more: {(people.glucose_2h >= 200).sum()}), "
      f"high insulin: {high.sum()}\n")


def shares(w):
    part = lambda yes, among: (w * (yes & among)).sum() / (w * among).sum()
    with_high, with_low = part(hidden, high), part(hidden, ~high)
    return [with_high, with_low, with_high - with_low, with_high / with_low,
            part(hidden, np.ones_like(hidden)), part(high, hidden), part(high, ~hidden)]


rows = ["Hidden cases, high insulin", "Hidden cases, lower insulin", "Difference", "Ratio",
        "Hidden cases, everyone", "Hidden cases found by insulin", "Others alerted for nothing"]
table = pd.DataFrame(np.array(jackknife(people, shares)).T, columns=["value", "ci_low", "ci_high"])
table.insert(0, "what", rows)


def ranking(w):
    area = [weighted_auroc(people[m].to_numpy(), hidden, w) for m in MEASURES]
    return [*area, area[0] - area[1], area[0] - area[2]]


areas = pd.DataFrame(np.array(jackknife(people, ranking)).T, columns=["value", "ci_low", "ci_high"])
areas.insert(0, "what", [*MEASURES.values(), "Insulin minus body mass index", "Insulin minus age"])
areas.to_csv(RESULTS / "module10_ranking.csv", index=False)
print("Weighted AUROC for hidden cases:\n", areas.round(3).to_string(index=False), "\n")

# Exploratory, added after seeing the results above: does insulin say more at the same weight?
classes = {"Body mass index below 25": (0, 25), "25 to 30": (25, 30), "30 or more": (30, np.inf)}
by_weight = []
for name, (low, top) in classes.items():
    inside = ((people.bmi >= low) & (people.bmi < top)).to_numpy()

    def gap(w):
        part = lambda group: (w * (hidden & group & inside)).sum() / (w * (group & inside)).sum()
        return [part(high), part(~high), part(high) - part(~high)]

    value, low_ci, high_ci = jackknife(people, gap)
    by_weight.append({"group": name, "people_high_insulin": int((high & inside).sum()), "hidden_high": value[0],
                      "hidden_lower": value[1], "difference": value[2], "ci_low": low_ci[2], "ci_high": high_ci[2]})
by_weight = pd.DataFrame(by_weight)
by_weight.to_csv(RESULTS / "module10_by_weight.csv", index=False)
print("Exploratory, same weight class:\n", by_weight.round(3).to_string(index=False), "\n")

fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3), width_ratios=(1, 1.4))
two = table.iloc[[1, 0]]
left.bar([0, 1], two.value * 100, color=["#b9b9b9", "#1f5fa8"], width=0.6)
left.errorbar([0, 1], two.value * 100, yerr=[(two.value - two.ci_low) * 100, (two.ci_high - two.value) * 100],
              fmt="none", color="black", lw=1)
left.set_xticks([0, 1], ["Below 10", "10 or more"])
left.set(xlabel="Fasting insulin (uU/mL)", ylabel="2-hour glucose of 140 or more (%)")
left.set_title("Hidden cases, normal blood tests", loc="left", fontsize=9)
part, y = areas.iloc[:5], np.arange(5)[::-1]
right.errorbar(part.value, y, xerr=[part.value - part.ci_low, part.ci_high - part.value], fmt="o", color="#1f5fa8", ms=4, lw=1)
right.axvline(0.5, color="0.5", lw=0.8, ls=":")
right.set_yticks(y, part.what)
right.set(xlabel="AUROC (0.5 is chance)", xlim=(0.45, 0.8), ylim=(-0.6, 4.6))
right.set_title("Which measure ranks them best?", loc="left", fontsize=9)
save(table, fig, "module10_sugar_drink")
