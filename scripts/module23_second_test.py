"""Module 23 (exploratory). Would hidden cases still be cases on another day? Rules first: docs/en/module23-second-test.md"""
import numpy as np
import pandas as pd
from scipy.stats import norm

from _common import plt, save
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX
from settle.nhanes import load_nhanes
from settle.survey import jackknife

VARIATION = (0.138, 0.167, 0.20)
LEVELS = np.log(np.arange(40, 401, 4.0))        # possible usual levels, log mg/dL
LIMIT = np.log(139.5)                           # values are whole numbers: 140 or more

p = load_nhanes()
p = p[p.glucose_2h.notna() & (p.drink_weight > 0)]
p = p.assign(weight=p.drink_weight)
normal = p[(p.hba1c < HBA1C_MAX) & (p.fasting_glucose < FASTING_GLUCOSE_MAX)]


class Model:
    """Usual levels estimated from single measurements with a known day-to-day variation."""

    def __init__(self, glucose, cv, steps=300):
        self.sd = np.sqrt(np.log(1 + cv**2))
        self.values, self.where = np.unique(np.log(glucose), return_inverse=True)
        self.likelihood = norm.pdf(self.values[:, None], LEVELS, self.sd)
        self.positive = norm.sf(LIMIT, LEVELS, self.sd)            # chance of 140 or more for each usual level
        self.steps, self.start = steps, np.full(len(LEVELS), 1 / len(LEVELS))

    def spread(self, w):
        """Share of people at each usual level (EM algorithm)."""
        observed = np.bincount(self.where, w) / w.sum()
        g = self.start
        for _ in range(self.steps):
            joint = self.likelihood * g
            g = observed @ (joint / joint.sum(axis=1, keepdims=True))
        return g

    def answers(self, w):
        g, hit, lasting = self.spread(w), self.positive, LEVELS >= LIMIT
        cases, others = g * hit / (g @ hit), g * (1 - hit) / (g @ (1 - hit))
        ceiling = cases @ (np.cumsum(others) - others / 2)
        return [cases @ hit, cases @ lasting, g @ lasting, g @ hit, ceiling]


names = ["second test also 140 or more", "usual level 140 or more, among hidden cases", "usual level 140 or more, everyone",
         "one test 140 or more, model", "best possible AUROC"]
rows = []
for cv in VARIATION:
    m = Model(normal.glucose_2h.to_numpy(), cv)
    for name, v, l, h in zip(names, *jackknife(normal, m.answers)):
        rows.append({"variation": cv, "what": name, "value": v, "ci_low": l, "ci_high": h})
table = pd.DataFrame(rows)
w = normal.weight.to_numpy()
print(f"{len(normal)} people, measured share of 140 or more: {np.average(normal.glucose_2h >= 140, weights=w):.3f}")

# Check of the method: who stays between 140 and 199, everyone without known diabetes
for cv in VARIATION:
    m = Model(p.glucose_2h.to_numpy(), cv)
    g = m.spread(p.weight.to_numpy())
    between = norm.cdf(np.log(199.5), LEVELS, m.sd) - norm.cdf(LIMIT, LEVELS, m.sd)
    print(f"check, variation {cv:.3f}: {(g * between) @ between / (g @ between):.2f} of people with 140 to 199 stay there")
print()

m = Model(normal.glucose_2h.to_numpy(), 0.167)
g = m.spread(w)
first = np.arange(90, 221, 2.0)
after = norm.pdf(np.log(first)[:, None], LEVELS, m.sd) * g
after /= after.sum(axis=1, keepdims=True)
figure, axis = plt.subplots(figsize=(4.8, 3.2))
axis.plot(first, after @ m.positive * 100, color="#1f5fa8", lw=1.6)
axis.axvline(140, color="0.5", ls=":", lw=0.8)
axis.axhline(50, color="0.5", ls=":", lw=0.8)
axis.set(xlabel="First test: glucose 2 hours after sugar (mg/dL)", ylabel="Chance that a second test\nis 140 or more (%)", ylim=(0, 100))
print("chance of a second positive test, first test at 140, 160, 180, 200:",
      np.round(np.interp([140, 160, 180, 200], first, after @ m.positive), 2), "\n")
save(table, figure, "module23_second_test")
