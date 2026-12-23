"""Module 15 (exploratory). Attacks on modules 13 and 14. List written first: docs/en/module15-attacks.md"""
import numpy as np
import pandas as pd
from scipy.stats import rankdata

from _common import plt, save
from settle.added_value import design, folds, held_out_auroc, logistic
from settle.config import DATA, FASTING_GLUCOSE_MAX, HBA1C_MAX, MIN_DAY_COVERAGE, MIN_DAYS, N_BOOTSTRAP, RESULTS, SEED
from settle.data import HALL_COLUMNS, normal_blood_tests
from settle.nhanes import load_nhanes
from settle.survey import jackknife

KNOWN = ["age", "woman", "bmi", "fasting_glucose", "hba1c"]

# ---------- Result 1: insulin ----------
people = load_nhanes()
people = people[(people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)
                & people.glucose_2h.notna() & (people.drink_weight > 0) & people.bmi.notna()]
people = people.assign(weight=people.drink_weight, log1=np.log(people.insulin))
people["log2"], people["log3"] = (people.log1 - people.log1.mean()) ** 2, (people.log1 - people.log1.mean()) ** 3


def auroc_gain(group, base, added, limit=140, seed=SEED):
    """Gain in held-out AUROC when `added` joins `base`, with its interval."""
    case, fold = (group.glucose_2h >= limit).to_numpy(), folds(group, seed=seed)
    small, large = design(group, base), design(group, [*base, *added])
    return lambda w: held_out_auroc(large, case, w, fold) - held_out_auroc(small, case, w, fold)


def r2_gain(group):
    """Same with the 2-hour glucose as a continuous value: gain in held-out share of variance explained."""
    y, fold = group.glucose_2h.to_numpy(), folds(group, seed=SEED)

    def r2(x, w):
        guess = np.empty(len(y))
        for f in np.unique(fold):
            t = fold == f
            xw = x[~t] * w[~t][:, None]
            guess[t] = x[t] @ np.linalg.solve(xw.T @ x[~t], xw.T @ y[~t])
        return 1 - (w * (y - guess) ** 2).sum() / (w * (y - np.average(y, weights=w)) ** 2).sum()

    small, large = design(group, KNOWN), design(group, [*KNOWN, "log1"])
    return lambda w: r2(large, w) - r2(small, w)


young, light = people.age < 40, people.bmi < 30
tests = {
    "Main (module 13)": (people, auroc_gain(people, KNOWN, ["log1"])),
    "Outcome 120": (people, auroc_gain(people, KNOWN, ["log1"], limit=120)),
    "Outcome 160": (people, auroc_gain(people, KNOWN, ["log1"], limit=160)),
    "Continuous outcome (gain in R2)": (people, r2_gain(people)),
    "Under 40": (people[young], auroc_gain(people[young], KNOWN, ["log1"])),
    "40 and over": (people[~young], auroc_gain(people[~young], KNOWN, ["log1"])),
    "Body mass index below 30": (people[light], auroc_gain(people[light], KNOWN, ["log1"])),
    "Body mass index 30 or more": (people[~light], auroc_gain(people[~light], KNOWN, ["log1"])),
    "Curved effect": (people, auroc_gain(people, KNOWN, ["log1", "log2", "log3"])),
}
one_assay = people[people.cycle.isin(["H", "I"])]
tests["One assay, 2013 to 2016"] = (one_assay, auroc_gain(one_assay, KNOWN, ["log1"]))
tests["Positive control: age"] = (people, auroc_gain(people, [c for c in KNOWN if c != "age"], ["age"]))
rows = []
for name, (group, gain) in tests.items():
    value, low, high = (v[0] for v in jackknife(group, gain))
    rows.append({"attack": name, "people": len(group), "cases": int((group.glucose_2h >= 140).sum()),
                 "gain": value, "ci_low": low, "ci_high": high})
insulin = pd.DataFrame(rows)
weight = (people.weight / people.weight.mean()).to_numpy()
splits = [auroc_gain(people, KNOWN, ["log1"], seed=s)(weight) for s in range(20)]
print(f"20 other splits: gain from {min(splits):.4f} to {max(splits):.4f}\n")

# Added after seeing the "curved effect": observed share of hidden cases in each fifth of insulin,
# divided by the share expected from the known facts alone (1 = nothing more than expected).
case, w = (people.glucose_2h >= 140).to_numpy(), weight
x = design(people, KNOWN)
fifth = pd.qcut(people.insulin, 5, labels=False).to_numpy()


def shape(w):
    expected = 1 / (1 + np.exp(-x @ logistic(x, case, w)))
    return [(w * case)[fifth == f].sum() / (w * expected)[fifth == f].sum() for f in range(5)]


curve = pd.DataFrame(np.array(jackknife(people, shape)).T, columns=["observed_over_expected", "ci_low", "ci_high"])
curve.insert(0, "insulin", [f"{people.insulin[fifth == f].min():.1f} to {people.insulin[fifth == f].max():.1f}" for f in range(5)])
curve.insert(1, "cases", [int(case[fifth == f].sum()) for f in range(5)])
curve.to_csv(RESULTS / "module15_shape.csv", index=False)
print(curve.round(2).to_string(index=False), "\n")

# ---------- Result 2: sensor ----------
raw = pd.read_csv(DATA / "hall" / "hall.csv", usecols=["id", "time", "gl", "Age", *HALL_COLUMNS], parse_dates=["time"])
hall = raw.groupby("id")[["Age", *HALL_COLUMNS]].first().rename(columns={**HALL_COLUMNS, "Age": "age"})
hall = hall.mask(hall < 0)


def peaks(d, drop_highest_day=False):
    """95th percentile of glucose on complete days."""
    trace = d.set_index("time").gl.sort_index().resample("5min").mean()
    day = pd.Series(trace.index.normalize(), index=trace.index)
    kept = trace[trace.groupby(day).transform("count") >= MIN_DAY_COVERAGE * 288].dropna()
    if drop_highest_day and len(kept):
        kept = kept[kept.index.normalize() != kept.idxmax().normalize()]
    return kept.quantile(0.95) if kept.index.normalize().nunique() >= MIN_DAYS else np.nan


groups = raw.groupby("id")
hall["peaks"] = pd.Series({i: peaks(d) for i, d in groups})
hall["peaks_without_top_day"] = pd.Series({i: peaks(d, True) for i, d in groups})
hall = normal_blood_tests(hall).dropna(subset=["glucose_2h", "peaks"])


def rank_correlation(d, measure, given=()):
    """Spearman correlation, or partial correlation of ranks when `given` is not empty."""
    ranks = np.column_stack([rankdata(d[c]) for c in (measure, "glucose_2h", *given)])
    if given:
        x = np.column_stack([np.ones(len(d)), ranks[:, 2:]])
        ranks = ranks[:, :2] - x @ np.linalg.lstsq(x, ranks[:, :2], rcond=None)[0]
    return np.corrcoef(ranks[:, 0], ranks[:, 1])[0, 1]


rng = np.random.default_rng(SEED)
rows = []
for name, d, measure, given in (
        ("Main (module 14)", hall, "peaks", ()),
        ("Without each person's highest day", hall.dropna(subset=["peaks_without_top_day"]), "peaks_without_top_day", ()),
        ("Without the 3 people at 140 or more", hall[hall.glucose_2h < 140], "peaks", ()),
        ("Adjusted for known facts", hall.dropna(subset=["age", "bmi"]), "peaks", ("age", "bmi", "fasting_glucose", "hba1c"))):
    boot = [rank_correlation(d.iloc[rng.integers(len(d), size=len(d))], measure, given) for _ in range(N_BOOTSTRAP // 5)]
    low, high = np.nanpercentile(boot, [2.5, 97.5])
    rows.append({"attack": name, "people": len(d), "correlation": rank_correlation(d, measure, given), "ci_low": low, "ci_high": high})
sensor = pd.DataFrame(rows)
alone = [rank_correlation(hall.drop(i), "peaks") for i in hall.index]
print(sensor.round(2).to_string(index=False), f"\nOne person left out: from {min(alone):.2f} to {max(alone):.2f}\n")
sensor.to_csv(RESULTS / "module15_sensor.csv", index=False)

figure, (left, right) = plt.subplots(1, 2, figsize=(9, 3.6), width_ratios=(1.2, 1))
for axis, table, column, label, title in (
        (left, insulin, "gain", "Gain on people not used to fit the model", "What insulin adds"),
        (right, sensor, "correlation", "Rank correlation with 2-hour glucose", "What a sensor follows")):
    y = np.arange(len(table))[::-1]
    axis.errorbar(table[column], y, xerr=[table[column] - table.ci_low, table.ci_high - table[column]],
                  fmt="o", ms=4, lw=1, color="#1f5fa8")
    axis.axvline(0, color="0.5", ls=":", lw=0.8)
    axis.set_yticks(y, table.attack, fontsize=8)
    axis.set(xlabel=label)
    axis.set_title(title, loc="left", fontsize=9)
left.axvline(0.02, color="#d95f02", ls="--", lw=0.8)
save(insulin, figure, "module15_attacks")
