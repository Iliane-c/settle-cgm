"""Module 18. Which sensor measure for the confirmation, and is the planned test honest? Rules first: docs/en/module18-measure-and-days.md"""
import numpy as np
import pandas as pd
from scipy.stats import rankdata

from _common import plt, save
from confirm_sensor import hall, select
from settle.config import DATA, FASTING_GLUCOSE_MAX, HBA1C_MAX, MIN_DAYS, RESULTS, SEED
from settle.data import HALL_COLUMNS, load_cgmacros, normal_blood_tests
from settle.nhanes import load_nhanes
from settle.sensor import KNOWN_FACTS, adjusted_link, daily_measures, one_day_stability

MEASURES = {"mean": "Mean", "peaks": "95th percentile", "above_140": "Time above 140", "sd": "Standard deviation", "night": "Night mean"}
SIZES, LINKS, REPEATS = (64, 240, 470), (0, 0.19, 0.28, 0.37), 4000
rng = np.random.default_rng(SEED)

# ---------- Part 1: stability from day to day ----------
raw = pd.read_csv(DATA / "hall" / "hall.csv", usecols=["id", "time", "gl", *HALL_COLUMNS], parse_dates=["time"])
people = raw.groupby("id")[list(HALL_COLUMNS)].first().rename(columns=HALL_COLUMNS)
normal = normal_blood_tests(people.mask(people < 0)).index
days = {"Hall": {i: daily_measures(d.time, d.gl) for i, d in raw[raw.id.isin(normal)].groupby("id")},
        "CGMacros, Dexcom": {}, "CGMacros, Libre": {}}
for i in normal_blood_tests(load_cgmacros()).index:
    trace = pd.read_csv(DATA / "CGMacros" / f"CGMacros-{i:03d}" / f"CGMacros-{i:03d}.csv", parse_dates=["Timestamp"])
    for sensor in ("Dexcom", "Libre"):
        days[f"CGMacros, {sensor}"][i] = daily_measures(trace.Timestamp, trace[f"{sensor} GL"], "1min")

rows = []
for source, tables in days.items():
    table = pd.concat({i: d for i, d in tables.items() if len(d) >= MIN_DAYS}, names=["person"])
    person = table.index.get_level_values("person")
    for name, label in MEASURES.items():
        rows.append({"source": source, "people": person.nunique(), "days": len(table), "measure": label,
                     "one_day": one_day_stability(person, table[name].to_numpy())})
stability = pd.DataFrame(rows)
wide = stability.pivot(index="measure", columns="source", values="one_day").loc[list(MEASURES.values())]
wide["average"] = wide.mean(axis=1)
wide["days for 0.8"] = np.ceil(0.8 / 0.2 * (1 - wide.average) / wide.average)
print(stability.groupby("source")[["people", "days"]].first(), "\n")
wide.round(3).to_csv(RESULTS / "module18_stability.csv")
print(wide.round(2).to_string(), "\n")

# ---------- Part 2: is the test honest? ----------
real = load_nhanes().rename(columns=str)
real = real[(real.hba1c < HBA1C_MAX) & (real.fasting_glucose < FASTING_GLUCOSE_MAX)].dropna(subset=["glucose_2h", *KNOWN_FACTS])
facts, outcome = real[KNOWN_FACTS].to_numpy(float), real.glucose_2h.to_numpy(float)
z = lambda v: (v - v.mean(axis=0)) / v.std(axis=0)
ranks = z(np.column_stack([rankdata(c) for c in facts.T]))
expected = ranks @ np.linalg.lstsq(ranks, z(rankdata(outcome)), rcond=None)[0]
own = z(z(rankdata(outcome)) - expected)              # part of the 2-hour glucose the facts do not explain

rows = []
for link in LINKS:
    for size in SIZES:
        above = 0
        for _ in range(REPEATS):
            i = rng.integers(len(real), size=size)
            sensor = z(expected)[i] * 0.5 + link * own[i] + np.sqrt(1 - link**2) * rng.normal(size=size)
            above += adjusted_link(sensor, outcome[i], facts[i])[1] > 0
        rows.append({"true link": link, "people": size, "test says link": above / REPEATS})
honest = pd.DataFrame(rows)

# ---------- Part 3: same yardstick for sensor and insulin ----------
seen = select(hall())
with_insulin = seen.dropna(subset=["insulin"])
real_insulin = real.dropna(subset=["insulin"])
yardstick = pd.DataFrame(
    [(name, len(d), *adjusted_link(d[column], d.glucose_2h, d[KNOWN_FACTS])) for name, d, column in (
        ("Sensor mean, Hall", seen, "sensor_mean"), ("Insulin, Hall", with_insulin, "insulin"),
        ("Insulin, NHANES", real_insulin, "insulin"))], columns=["measure", "people", "adjusted_link", "ci_low", "ci_high"])
yardstick.to_csv(RESULTS / "module18_yardstick.csv", index=False)
print(yardstick.round(3).to_string(index=False), "\n")

figure, (left, right) = plt.subplots(1, 2, figsize=(8, 3), width_ratios=(1.1, 1))
y = np.arange(len(wide))[::-1]
for source, marker, colour in zip(days, "osD", ("#1f5fa8", "#d95f02", "0.45")):
    left.plot(wide[source], y, marker, color=colour, ms=5, label=source)
left.set_yticks(y, wide.index)
left.set(xlabel="Stability of one day (1 = perfect)", xlim=(0, 1), ylim=(-0.5, len(wide) + 0.6))
left.legend(fontsize=7, loc="upper left", ncols=3, columnspacing=0.8, handletextpad=0.1)
for link, style, marker in zip(LINKS, ("--", ":", "-.", "-"), "xsDo"):
    d = honest[honest["true link"] == link]
    right.plot(d.people, d["test says link"], style, marker=marker, color="#d95f02" if link == 0 else "#1f5fa8", ms=4, lw=1.2,
               label="No link (false alarms)" if link == 0 else f"True link {link}")
right.set(xlabel="People", ylabel="Share of studies that see a link", ylim=(-0.02, 1.02), xticks=SIZES)
right.legend(fontsize=7, loc="center right", bbox_to_anchor=(1, 0.32))
save(honest.round(4), figure, "module18_measure_and_days")
