"""Module 19 (exploratory). Is HbA1c a good test, for today and for the future? Rules first: docs/en/module19-hba1c.md"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.added_value import design, folds, held_out_auroc
from settle.config import RESULTS, SEED
from settle.nhanes import load_nhanes
from settle.survey import cox_survey, jackknife, weighted_auroc

everyone = load_nhanes().dropna(subset=["bmi"])

# ---------- Today: who has a poor response to sugar? ----------
p = everyone[everyone.glucose_2h.notna() & (everyone.drink_weight > 0)]
p = p.assign(weight=p.drink_weight)
tests = {"HbA1c 6.5 or more": p.hba1c >= 6.5, "Fasting glucose 126 or more": p.fasting_glucose >= 126,
         "HbA1c 5.7 or more": p.hba1c >= 5.7, "Fasting glucose 100 or more": p.fasting_glucose >= 100,
         "HbA1c 5.7 or glucose 100": (p.hba1c >= 5.7) | (p.fasting_glucose >= 100)}
rows = []
for limit in (200, 140):
    case = (p.glucose_2h >= limit).to_numpy()
    for name, alert in tests.items():
        alert = alert.to_numpy()
        value, low, high = jackknife(p, lambda w: [(w * (alert & g)).sum() / (w * g).sum() for g in (case, ~case)])
        rows.append({"2-hour glucose": limit, "cases": int(case.sum()), "test": name, "found": value[0], "ci_low": low[0],
                     "ci_high": high[0], "others alerted": value[1]})
found = pd.DataFrame(rows)

case, fold, base = (p.glucose_2h >= 140).to_numpy(), folds(p, seed=SEED), ["age", "woman", "bmi"]
models = [design(p, c) for c in (base, [*base, "hba1c"], [*base, "fasting_glucose"], [*base, "fasting_glucose", "hba1c"])]


def ranking(w):
    alone = [weighted_auroc(p[c].to_numpy(float), case, w) for c in ("hba1c", "fasting_glucose", "age")]
    known, a1c, glucose, both = (held_out_auroc(x, case, w, fold) for x in models)
    return [*alone, alone[0] - alone[1], known, a1c - known, glucose - known, both - glucose]


rank = pd.DataFrame(np.array(jackknife(p, ranking)).T, columns=["value", "ci_low", "ci_high"])
rank.insert(0, "what", ["AUROC, HbA1c", "AUROC, fasting glucose", "AUROC, age", "HbA1c minus fasting glucose", "AUROC, age + sex + BMI",
                        "Gain, HbA1c", "Gain, fasting glucose", "Gain, HbA1c after fasting glucose"])
rank.to_csv(RESULTS / "module19_ranking.csv", index=False)
print(f"{len(p)} people with a sugar drink\n", rank.round(3).to_string(index=False), "\n")

# ---------- The future: deaths ----------
q = everyone.dropna(subset=["died", "years", "smoking"]).query("years > 0")
q = q.assign(leave=q.age + q.years, current=q.smoking == "current", former=q.smoking == "former",
             a1c_low=q.hba1c < 5.0, a1c_mid=(q.hba1c >= 5.7) & (q.hba1c < 6.5), a1c_high=q.hba1c >= 6.5,
             glucose_mid=(q.fasting_glucose >= 100) & (q.fasting_glucose < 126), glucose_high=q.fasting_glucose >= 126)
classes = {"a1c_low": "HbA1c below 5.0", "a1c_mid": "HbA1c 5.7 to 6.4", "a1c_high": "HbA1c 6.5 or more",
           "glucose_mid": "Fasting glucose 100 to 125", "glucose_high": "Fasting glucose 126 or more"}
deaths = cox_survey(q, [*classes, "woman", "bmi", "current", "former"]).loc[list(classes)]
deaths.insert(0, "people", [int(q[c].sum()) for c in classes])
deaths.insert(1, "deaths", [int(q.died[q[c]].sum()) for c in classes])
deaths.index = classes.values()
deaths.to_csv(RESULTS / "module19_deaths.csv")

# Checks added after seeing the results: each test alone, and cutoffs that alert the same share of people
others = ["woman", "bmi", "current", "former"]
alone = pd.concat([cox_survey(q, [*group, *others]).loc[list(group)] for group in (list(classes)[:3], list(classes)[3:])])
alone.index = classes.values()
alone.to_csv(RESULTS / "module19_deaths_alone.csv")
print("Each test alone:\n", alone.round(2).to_string(), "\n")


def same_alerts(w):
    """Share of people with 200 or more found when both tests alert as many people as HbA1c 5.7 does."""
    a1c, glucose, case = p.hba1c.to_numpy(), p.fasting_glucose.to_numpy(), (p.glucose_2h >= 200).to_numpy()
    order = np.argsort(-glucose, kind="stable")
    alerted = np.empty(len(w), bool)
    alerted[order] = np.cumsum(w[order]) <= (w * (a1c >= 5.7)).sum()
    found = [(w * (alert & case)).sum() / (w * case).sum() for alert in (a1c >= 5.7, alerted)]
    return [*found, found[1] - found[0], glucose[alerted].min()]


print("Same share alerted (HbA1c, glucose, difference, glucose cutoff):\n", np.round(jackknife(p, same_alerts), 3), "\n")
print(f"{len(q)} people, {int(q.died.sum())} deaths, median follow-up {q.years.median():.1f} years\n", deaths.round(2).to_string(), "\n")

figure, (left, right) = plt.subplots(1, 2, figsize=(8.6, 3), width_ratios=(1, 1))
d = found[found["2-hour glucose"] == 200]
y = np.arange(len(d))[::-1]
left.barh(y, d.found * 100, height=0.6, color=["#1f5fa8" if t.startswith("HbA1c 6") or t.startswith("HbA1c 5.7 or more") else "0.7" for t in d.test])
left.errorbar(d.found * 100, y, xerr=[(d.found - d.ci_low) * 100, (d.ci_high - d.found) * 100], fmt="none", color="black", lw=0.8)
left.set_yticks(y, d.test)
left.set(xlim=(0, 100), xlabel="Found (%)")
left.set_title("Today: people with 200 or more after sugar", fontsize=9, loc="left")
y = np.arange(len(deaths))[::-1]
right.errorbar(deaths.hazard_ratio, y, xerr=[deaths.hazard_ratio - deaths.ci_low, deaths.ci_high - deaths.hazard_ratio], fmt="none", color="0.4", lw=1)
right.scatter(deaths.hazard_ratio, y, color=["#1f5fa8"] * 3 + ["0.45"] * 2, s=22, zorder=3)
right.axvline(1, color="0.5", ls=":", lw=0.8)
right.set_yticks(y, deaths.index)
right.set(xlabel="Risk of death (1 = normal value)", xscale="log")
right.set_xticks([0.5, 1, 2, 3], ["0.5", "1", "2", "3"])
right.minorticks_off()
right.set_title("Later: deaths", fontsize=9, loc="left")
save(found, figure, "module19_hba1c")
