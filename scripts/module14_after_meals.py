"""Module 14 (exploratory). Does a sensor in daily life follow the glucose 2 hours after a sugar drink?

Plan written first: docs/en/module14-after-meals.md
"""
import numpy as np
import pandas as pd
from scipy.stats import rankdata

from _common import plt, save
from settle.config import DATA, MIN_DAY_COVERAGE, MIN_DAYS, N_BOOTSTRAP, SEED
from settle.data import HALL_COLUMNS, normal_blood_tests

MEASURES = {"peaks": "Sensor: 95th percentile (main)", "mean": "Sensor: mean", "above_140": "Sensor: time above 140",
            "fasting_glucose": "Fasting glucose", "hba1c": "HbA1c", "bmi": "Body mass index", "insulin": "Fasting insulin"}
PER_DAY = 288      # one reading every 5 minutes


def sensor_summary(d):
    trace = d.set_index("time").gl.sort_index().resample("5min").mean()
    day = trace.index.normalize()
    kept = trace[trace.groupby(day).transform("count") >= MIN_DAY_COVERAGE * PER_DAY].dropna()
    if kept.index.normalize().nunique() < MIN_DAYS:
        return pd.Series({"peaks": np.nan, "mean": np.nan, "above_140": np.nan})
    return pd.Series({"peaks": kept.quantile(0.95), "mean": kept.mean(), "above_140": (kept > 140).mean()})


raw = pd.read_csv(DATA / "hall" / "hall.csv", usecols=["id", "time", "gl", *HALL_COLUMNS], parse_dates=["time"])
people = raw.groupby("id")[list(HALL_COLUMNS)].first().rename(columns=HALL_COLUMNS)
people = people.mask(people < 0)
people = people.join(pd.DataFrame({i: sensor_summary(d) for i, d in raw.groupby("id")}).T)
people = normal_blood_tests(people).dropna(subset=["glucose_2h", "peaks"])


def spearman(a, b):
    a, b = rankdata(a, axis=-1), rankdata(b, axis=-1)
    a, b = a - a.mean(axis=-1, keepdims=True), b - b.mean(axis=-1, keepdims=True)
    return (a * b).sum(axis=-1) / np.sqrt((a**2).sum(axis=-1) * (b**2).sum(axis=-1))


rng = np.random.default_rng(SEED)
rows, boot = [], {}
for name, label in MEASURES.items():
    d = people.dropna(subset=[name])
    draw = rng.integers(len(d), size=(N_BOOTSTRAP, len(d)))
    x, y = d[name].to_numpy(), d.glucose_2h.to_numpy()
    low, high = np.nanpercentile(spearman(x[draw], y[draw]), [2.5, 97.5])
    rows.append({"measure": label, "people": len(d), "spearman": spearman(x, y), "ci_low": low, "ci_high": high})
draw = rng.integers(len(people), size=(N_BOOTSTRAP, len(people)))
y = people.glucose_2h.to_numpy()
gap = lambda i: spearman(people.peaks.to_numpy()[i], y[i]) - spearman(people.fasting_glucose.to_numpy()[i], y[i])
low, high = np.percentile(gap(draw), [2.5, 97.5])
rows.append({"measure": "Main sensor measure minus fasting glucose", "people": len(people),
             "spearman": gap(np.arange(len(people))), "ci_low": low, "ci_high": high})
table = pd.DataFrame(rows)

part, y = table.iloc[:-1], np.arange(len(table) - 1)[::-1]
figure, axis = plt.subplots(figsize=(6, 3))
colours = ["#1f5fa8" if m.startswith("Sensor") else "0.45" for m in part.measure]
axis.hlines(y, part.ci_low, part.ci_high, color=colours, lw=1)
axis.scatter(part.spearman, y, color=colours, s=20, zorder=3)
axis.axvline(0, color="0.5", ls=":", lw=0.8)
axis.set_yticks(y, part.measure)
axis.set(xlabel="Spearman correlation with glucose 2 hours after sugar", xlim=(-0.6, 1))
save(table, figure, "module14_after_meals")
