"""Module 1 (main result): how many insulin-resistant people does the sensor miss?"""
import _common
import pandas as pd
from _common import plt, save

from settle.config import SSPG_RESISTANT
from settle.data import load_hall, normal_blood_tests
from settle.stats import alerts, compare

people = normal_blood_tests(load_hall())
resistant = people.sspg >= SSPG_RESISTANT
table = pd.DataFrame([compare(people, m, "sensor_mean", resistant) for m in ("sensor_mean", "bmi")])

detected = resistant & alerts(people.sensor_mean.to_numpy(), people.sensor_mean[~resistant].to_numpy())
groups = [("Insulin sensitive", ~resistant, "o", "white", "#555555"),
          ("Resistant, missed", resistant & ~detected, "o", "#b5541c", "#b5541c"),
          ("Resistant, detected", detected, "D", "#1f5fa8", "#1f5fa8")]
figure, axis = plt.subplots(figsize=(4, 3.6))
for label, rows, marker, fill, edge in groups:
    axis.scatter(people.sspg[rows], people.sensor_mean[rows], marker=marker, c=fill, edgecolors=edge, label=label)
axis.axvline(SSPG_RESISTANT, color="grey", ls="--", lw=0.8)
axis.set(xlabel="Insulin resistance, SSPG (mg/dL)", ylabel="Mean sensor glucose (mg/dL)")
axis.legend(loc="lower left", bbox_to_anchor=(0, 1))
save(table, figure, "module1_blind_spot")
