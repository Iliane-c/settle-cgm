"""Module 21 (exploratory). Who should take the sugar test? Rules first: docs/en/module21-who-to-test.md"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.added_value import design, folds, logistic
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, RESULTS, SEED
from settle.nhanes import load_nhanes
from settle.nhanes3 import load_nhanes3
from settle.survey import jackknife

KNOWN = ["age", "woman", "bmi", "fasting_glucose", "hba1c"]
TESTED = np.array([0.1, 0.2, 0.3, 0.5])

p = load_nhanes()
p = p[(p.hba1c < HBA1C_MAX) & (p.fasting_glucose < FASTING_GLUCOSE_MAX) & p.glucose_2h.notna() & (p.drink_weight > 0)
      & p.bmi.notna()]
p = p.assign(weight=p.drink_weight, log1=np.log(p.insulin))
p["log2"], p["log3"] = (p.log1 - p.log1.mean()) ** 2, (p.log1 - p.log1.mean()) ** 3
case, fold = (p.glucose_2h >= 140).to_numpy(), folds(p, seed=SEED)
plain, with_insulin = design(p, KNOWN), design(p, [*KNOWN, "log1", "log2", "log3"])


def risk(x, w):
    """Predicted risk of each person, from a model that did not see them."""
    r = np.empty(len(x))
    for f in np.unique(fold):
        out = fold == f
        r[out] = 1 / (1 + np.exp(-x[out] @ logistic(x[~out], case[~out], w[~out])))
    return r


def found(r, w, shares=TESTED):
    """Share of cases among the people with the highest risk, for each share of people tested."""
    order = np.argsort(-r)
    people, cases = np.cumsum(w[order]) / w.sum(), np.cumsum((w * case)[order]) / (w * case).sum()
    return np.interp(shares, people, cases)


def everything(w):
    a, b = found(risk(plain, w), w), found(risk(with_insulin, w), w)
    return np.concatenate([a, b, b - a, [(w * case).sum() / w.sum()]])


value, low, high = jackknife(p, everything)
overall = value[-1]
rows = []
for k, name in enumerate(("Score", "Score with insulin", "Difference")):
    for j, share in enumerate(TESTED):
        i = 4 * k + j
        rows.append({"way": name, "tested": share, "cases found": value[i], "ci_low": low[i], "ci_high": high[i],
                     "tests for one case": share / (value[i] * overall) if k < 2 else np.nan})
table = pd.DataFrame(rows)
print(f"{len(p)} people, {case.sum()} cases, {overall:.3f} of people, {1 / overall:.1f} tests for one case if everyone is tested\n")


def points(d):
    return ((d.age >= 50).astype(int) + (d.bmi >= 30) + (d.fasting_glucose >= 95) + (d.hba1c >= 5.5)).to_numpy()


def by_points(d):
    score, hidden = points(d), (d.glucose_2h >= 140).to_numpy()

    def shares(w):
        out = []
        for n in (1, 2, 3):
            chosen = score >= n
            out += [(w * chosen).sum() / w.sum(), (w * (chosen & hidden)).sum() / (w * hidden).sum(),
                    (w * (chosen & hidden)).sum() / (w * chosen).sum()]
        return out

    v, l, h = (a.reshape(3, 3) for a in jackknife(d, shares))
    return pd.DataFrame({"points or more": (1, 2, 3), "people": [(score >= n).sum() for n in (1, 2, 3)], "tested": v[:, 0],
                         "cases found": v[:, 1], "ci_low": l[:, 1], "ci_high": h[:, 1], "tests for one case": 1 / v[:, 2],
                         "tests_low": 1 / h[:, 2], "tests_high": 1 / np.maximum(l[:, 2], 1e-9)})


old = load_nhanes3(phase=1)
old = old[old.glucose_2h.notna() & old.age.between(40, 74) & old.bmi.notna()]
hand = pd.concat({"NHANES 2005 to 2016": by_points(p), "Same, ages 40 to 74": by_points(p[p.age.between(40, 74)]),
                  "NHANES III, phase 1": by_points(old)}, names=["data"]).reset_index(level=0)
hand.to_csv(RESULTS / "module21_points.csv", index=False)
print(hand.round(2).to_string(index=False), "\n")

w = p.weight.to_numpy()
grid = np.linspace(0, 1, 101)
figure, axis = plt.subplots(figsize=(4.6, 3.6))
axis.plot(grid * 100, grid * 100, ":", color="0.5", lw=1, label="Chosen at random")
axis.plot(grid * 100, found(risk(plain, w), w, grid) * 100, color="#1f5fa8", lw=1.6, label="Score: age, sex, weight, tests")
axis.plot(grid * 100, found(risk(with_insulin, w), w, grid) * 100, "--", color="#d95f02", lw=1.3, label="Same with insulin")
first = hand[hand.data == "NHANES 2005 to 2016"]
axis.plot(first.tested * 100, first["cases found"] * 100, "s", color="black", ms=4, label="Points: 3+, 2+, 1+")
axis.set(xlabel="People tested (%)", ylabel="Hidden cases found (%)", xlim=(0, 100), ylim=(0, 100))
axis.legend(fontsize=7, loc="lower right")
save(table, figure, "module21_who_to_test")
