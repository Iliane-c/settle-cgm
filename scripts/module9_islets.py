"""Module 9. Does the share of beta cells fall before or after diabetes is diagnosed?

Islet cell atlas, 48 organ donors (doi:10.5281/zenodo.14656366, CC BY 4.0). Exploratory:
the comparison was chosen after opening the file. One donor counts once, whatever the number of cells.
"""
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

from _common import plt, save
from settle.config import DATA, N_BOOTSTRAP, SEED

GROUPS = {"ND": "No diabetes", "PD": "Prediabetes", "T2D": "Type 2 diabetes"}
ENDOCRINE = ["Alpha", "Beta", "Delta", "Gamma", "Epsilon"]

cells = pd.read_csv(DATA / "islets" / "annotated_meta.txt", sep="\t", usecols=["Clusters", "Condition", "HbA1c", "Islet"])
cells = cells[cells.Clusters.isin(ENDOCRINE)]
donors = cells.groupby(["Islet", "Condition", "HbA1c"]).Clusters.agg(
    beta_share=lambda s: (s == "Beta").mean(), endocrine_cells="size").reset_index()

rng = np.random.default_rng(SEED)
by_group = {g: donors.beta_share[donors.Condition == g].to_numpy() for g in GROUPS}
boot = {g: rng.choice(v, (N_BOOTSTRAP, len(v))).mean(axis=1) for g, v in by_group.items()}
table = pd.DataFrame([{"group": GROUPS[g], "donors": len(v), "beta_share": v.mean(),
                       "ci_low": np.quantile(boot[g], 0.025), "ci_high": np.quantile(boot[g], 0.975),
                       "difference_from_ND": v.mean() - by_group["ND"].mean(),
                       "difference_ci_low": np.quantile(boot[g] - boot["ND"], 0.025) if g != "ND" else np.nan,
                       "difference_ci_high": np.quantile(boot[g] - boot["ND"], 0.975) if g != "ND" else np.nan,
                       "p_against_ND": mannwhitneyu(v, by_group["ND"]).pvalue if g != "ND" else np.nan}
                      for g, v in by_group.items()])

figure, axis = plt.subplots(figsize=(4.6, 3.2))
for (g, v), marker, colour in zip(by_group.items(), "o^s", ("#1f5fa8", "0.45", "#d95f02")):
    d = donors[donors.Condition == g]
    axis.scatter(d.HbA1c, d.beta_share * 100, marker=marker, color=colour, s=22, alpha=0.8, label=GROUPS[g])
    axis.hlines(v.mean() * 100, d.HbA1c.min(), d.HbA1c.max(), color=colour, lw=1.5)
axis.set(xlabel="HbA1c of the donor (%)", ylabel="Beta cells among endocrine cells (%)", ylim=(0, 100))
axis.legend(loc="lower right", fontsize=7)
save(table, figure, "module9_islets")
