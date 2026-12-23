"""Confirmation on the Metwally cohort. Run once, after the plan is public.

    python scripts/confirm_metwally.py https://osf.io/XXXXX

The plan is docs/en/preregistration.md. run_all.py never runs this file.
"""
import sys

import _common
import numpy as np
import pandas as pd
from _common import plt, save
from scipy.stats import spearmanr

from settle.config import N_BOOTSTRAP, SEED, SSPG_RESISTANT
from settle.data import load_metwally, normal_blood_tests
from settle.stats import alerts, compare

if len(sys.argv) != 2 or not sys.argv[1].startswith("https://osf.io/"):
    sys.exit("Give the public OSF registration link. The plan must be deposited first.")

people = normal_blood_tests(load_metwally())
resistant = people.sspg >= SSPG_RESISTANT

# H1 and H2: sensor mean glucose, BMI class and 2 hour glucose
table = pd.DataFrame([compare(people, m, "sensor_mean", resistant)
                      for m in ("sensor_mean", "bmi_class", "glucose_2h")])
figure, axis = plt.subplots(figsize=(5, 2.4))
axis.barh(table.measure, table.found / table.resistant, color="#1f5fa8")
axis.set(xlim=(0, 1), xlabel="Share of insulin-resistant people detected")
save(table, figure, "confirmation_detection")

# H3: does higher sensor glucose go with lower beta-cell compensation?
pair = people[["sensor_mean", "di"]].dropna().to_numpy()
rows = pair[np.random.default_rng(SEED).integers(len(pair), size=(N_BOOTSTRAP, len(pair)))]
boot = [spearmanr(r).statistic for r in rows]
low, high = np.nanpercentile(boot, [2.5, 97.5])
print(f"H3: n={len(pair)}, Spearman {spearmanr(pair).statistic:.2f} ({low:.2f} to {high:.2f})")

detected = alerts(people.sensor_mean.to_numpy(), people.sensor_mean[~resistant].to_numpy())
groups = pd.Series(detected, index=people.index).map({True: "detected", False: "missed"})
print("Disposition index of resistant people, described only:")
print(people.di[resistant].groupby(groups[resistant]).describe().round(2))
