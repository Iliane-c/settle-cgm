"""Module 4: does another measure find the people the sensor misses?"""
import _common
import numpy as np
import pandas as pd
from _common import plt, save

from settle.config import SSPG_RESISTANT
from settle.data import load_hall, normal_blood_tests
from settle.stats import compare

LABELS = {"insulin": "Fasting insulin", "tg_hdl": "Triglycerides / HDL", "triglycerides": "Triglycerides",
          "bmi": "Body mass index", "glucose_2h": "Glucose 2 h after sugar drink"}

people = normal_blood_tests(load_hall())
resistant = people.sspg >= SSPG_RESISTANT
table = pd.DataFrame([compare(people, m, "sensor_mean", resistant) for m in LABELS])

y = np.arange(len(table))
figure, axis = plt.subplots(figsize=(6, 3.2))
for offset, column, colour, label in ((-0.2, "found", "#1f5fa8", "This measure"),
                                      (0.2, "reference_found", "#b9b9b9", "Sensor, same people")):
    bars = axis.barh(y + offset, table[column] / table.resistant, height=0.38, color=colour, label=label)
    axis.bar_label(bars, [f"{f} of {n}" for f, n in zip(table[column], table.resistant)], padding=3, fontsize=8)
axis.set_yticks(y, table.measure.map(LABELS))
axis.invert_yaxis()
axis.set(xlim=(0, 1), xlabel="Share of insulin-resistant people detected")
axis.legend(loc="lower right")
save(table, figure, "module4_other_measures")
