"""Module 5: do two sensors worn by the same person tell the same story?"""
import _common
import pandas as pd
from _common import plt, save

from settle.data import load_cgmacros, normal_blood_tests

SENSORS = {"dexcom_mean": "Dexcom", "libre_mean": "Libre"}

people = load_cgmacros()
normal = normal_blood_tests(people)
table = pd.DataFrame([
    {"sensor": label, "group": group, "people": int(data[[column, "homa_ir"]].dropna().shape[0]),
     "spearman_with_homa_ir": data[column].corr(data.homa_ir, method="spearman")}
    for column, label in SENSORS.items()
    for group, data in (("normal blood tests", normal), ("everyone", people))
])
table["median_dexcom_minus_libre"] = (people.dexcom_mean - people.libre_mean).median()

figure, axes = plt.subplots(1, 2, figsize=(7, 3), sharex=True, sharey=True)
for axis, (column, label) in zip(axes, SENSORS.items()):
    axis.scatter(people.homa_ir, people[column], s=20, c="white", edgecolors="grey", label="Abnormal blood tests")
    axis.scatter(normal.homa_ir, normal[column], s=28, c="#1f5fa8", label="Normal blood tests")
    axis.set(xscale="log", title=f"{label} sensor", xlabel="HOMA-IR (log scale)")
    axis.set_xticks([0.5, 1, 2, 5, 10, 20], ["0.5", "1", "2", "5", "10", "20"])
    axis.minorticks_off()
axes[0].set_ylabel("Mean sensor glucose (mg/dL)")
axes[0].legend()
save(table, figure, "module5_two_sensors")
