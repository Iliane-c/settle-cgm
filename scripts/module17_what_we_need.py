"""Module 17. How many people are needed to settle the sensor result, and which cohort has them? docs/en/module17-what-we-need.md"""
import numpy as np
import pandas as pd
from scipy.stats import norm

from _common import plt, save
from settle.config import RESULTS

FACTS = 4                       # age, body mass index, fasting glucose, HbA1c
Z = norm.ppf(0.975)
COHORTS = {"Duke": 35, "Hall (done)": 38, "Kobe, at most": 64, "Maastricht": 470}

observed = pd.read_csv(RESULTS / "module15_sensor.csv").set_index("attack").correlation["Adjusted for known facts"]
gap = pd.read_csv(RESULTS / "module14_after_meals.csv").iloc[-1]
gap_error = (gap.ci_high - gap.ci_low) / (2 * Z) * np.sqrt(gap.people)      # error for one person


def power_link(r, n):
    """Chance to show that the sensor adds to the known facts (Fisher z, Spearman correction 1.06)."""
    return norm.cdf(np.arctanh(r) / np.sqrt(1.06 / (n - 3 - FACTS)) - Z)


def power_gap(d, n):
    """Chance to show that the sensor beats fasting glucose."""
    return norm.cdf(d / (gap_error / np.sqrt(n)) - Z)


n = np.arange(12, 1001)
rows = []
figure, axes = plt.subplots(1, 2, figsize=(7.2, 3), sharey=True)
for axis, title, power, effect in ((axes[0], "Sensor adds to known facts", power_link, observed),
                                   (axes[1], "Sensor beats fasting glucose", power_gap, gap.spearman)):
    for share, style in ((1, "-"), (0.75, "--"), (0.5, ":")):
        curve = power(effect * share, n)
        axis.plot(n, curve, style, color="#1f5fa8", lw=1.3, label=f"{effect * share:.2f}")
        rows.append({"question": title, "true effect": effect * share, "needed for 80%": n[np.argmax(curve >= 0.8)] if curve.max() >= 0.8 else np.nan,
                     **{name: power(effect * share, size) for name, size in COHORTS.items()}})
    for name, size in (("Hall", 38), ("Kobe", 64), ("Maastricht", 470)):
        axis.axvline(size, color="0.75", lw=0.8, zorder=0)
        axis.text(size, 1.02, name, fontsize=7, ha="right" if name == "Hall" else "left" if name == "Kobe" else "center")
    axis.axhline(0.8, color="0.6", lw=0.6)
    axis.set(xscale="log", xlabel="People with normal blood tests", ylim=(0, 1))
    axis.set_xticks([20, 50, 100, 200, 500, 1000], ["20", "50", "100", "200", "500", "1000"])
    axis.set_title(title, fontsize=9, pad=16)
    axis.legend(title="True effect", fontsize=7, title_fontsize=7, loc="lower right")
axes[0].set_ylabel("Chance to show it")
save(pd.DataFrame(rows), figure, "module17_what_we_need")
