"""Module 24 (exploratory). What comes first in relapse, weight or metabolism? Rules first: docs/en/module24-relapse.md"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.config import N_BOOTSTRAP, SEED
from settle.direct import load_direct
from settle.stats import auroc

NAMES = {"weight": "Weight", "liver_fat": "Liver fat", "pancreas_fat": "Pancreas fat", "vldl_production": "Fat sent out by the liver",
         "vldl_tg": "Fat from the liver in blood", "total_tg": "Triglycerides", "insulin": "Fasting insulin",
         "first_phase": "First insulin response", "glucose": "Fasting glucose", "hba1c": "HbA1c"}
LOWER_IS_WORSE = {"first_phase"}

p = load_direct()
p["in_remission_12"] = (p.hba1c_12 < 6.5) & (p.glucose_12 < 126)
print(p.groupby("relapsed").agg(people=("weight_0", "size"), linked_5=("weight_5", "count"), linked_12=("weight_12", "count"),
                                in_remission_12=("in_remission_12", "sum")), "\n")

rng = np.random.default_rng(SEED)


def compare(d, value):
    """AUROC (above 0.5: worse in people who relapse later) and its bootstrap interval."""
    d = d.assign(v=value).dropna(subset=["v"])
    a, b = d.v[d.relapsed].to_numpy(), d.v[~d.relapsed].to_numpy()
    i, j = rng.integers(len(a), size=(N_BOOTSTRAP, len(a))), rng.integers(len(b), size=(N_BOOTSTRAP, len(b)))
    low, high = np.percentile(auroc(a[i], b[j]), [2.5, 97.5])
    return {"relapse later": len(a), "stay": len(b), "median, relapse": np.median(a), "median, stay": np.median(b),
            "auroc": auroc(a, b), "ci_low": low, "ci_high": high}


still = p[p.in_remission_12]
rows = []
for m, name in NAMES.items():
    sign = -1 if m in LOWER_IS_WORSE else 1
    for when, d, value in (("At 5 months", p, p[f"{m}_5"]), ("Change from 5 to 12 months", still, still[f"{m}_12"] - still[f"{m}_5"])):
        r = compare(d, sign * value)
        r["median, relapse"], r["median, stay"] = sign * r["median, relapse"], sign * r["median, stay"]
        rows.append({"when": when, "measure": name, **r})
table = pd.DataFrame(rows).sort_values("when", kind="stable")

# Does a metabolic measure do better than weight between 5 and 12 months? Same resampled people.
gaps = []
for m, name in list(NAMES.items())[1:]:
    sign = -1 if m in LOWER_IS_WORSE else 1
    d = pd.DataFrame({"relapsed": still.relapsed, "w": still.weight_12 - still.weight_5, "m": sign * (still[f"{m}_12"] - still[f"{m}_5"])}).dropna()
    a, b = d[d.relapsed][["w", "m"]].to_numpy().T, d[~d.relapsed][["w", "m"]].to_numpy().T
    i, j = rng.integers(a.shape[1], size=(N_BOOTSTRAP, a.shape[1])), rng.integers(b.shape[1], size=(N_BOOTSTRAP, b.shape[1]))
    boot = auroc(a[1][i], b[1][j]) - auroc(a[0][i], b[0][j])
    gaps.append({"measure minus weight": name, "difference": auroc(a[1], b[1]) - auroc(a[0], b[0]),
                 "ci_low": np.percentile(boot, 2.5), "ci_high": np.percentile(boot, 97.5)})
print(pd.DataFrame(gaps).round(2).to_string(index=False), "\n")

figure, axes = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
y = np.arange(len(NAMES))[::-1]
for axis, when in zip(axes, ("At 5 months", "Change from 5 to 12 months")):
    d = table[table.when == when]
    colours = ["#d95f02" if n == "Weight" else "#1f5fa8" for n in d.measure]
    axis.hlines(y, d.ci_low, d.ci_high, color="0.4", lw=1)
    axis.scatter(d.auroc, y, color=colours, s=24, zorder=3)
    axis.axvline(0.5, color="0.5", ls=":", lw=0.8)
    axis.set(xlim=(0, 1), xlabel="AUROC (0.5 = no difference)")
    axis.set_title(f"{when}\n{d['relapse later'].max()} relapse later, {d['stay'].max()} stay", fontsize=9, loc="left")
axes[0].set_yticks(y, NAMES.values())
save(table, figure, "module24_relapse")
