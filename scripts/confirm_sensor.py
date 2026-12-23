"""Confirmation of the sensor question on a new cohort. Run once, after the plan is public.

    python scripts/confirm_sensor.py people.csv https://osf.io/XXXXX
    python scripts/confirm_sensor.py hall                              rehearsal on data already seen

people.csv has one row per person, glucose in mg/dL, HbA1c in %:
sensor_mean, sensor_days, age, bmi, fasting_glucose, hba1c, glucose_2h, and insulin if measured.
The plan is docs/en/plan-v2-sensor.md. run_all.py never runs this file with a new cohort.
"""
import sys

import _common
import numpy as np
import pandas as pd
from scipy.stats import rankdata

from settle.config import DATA, MIN_DAYS, N_BOOTSTRAP, SEED
from settle.data import HALL_COLUMNS, normal_blood_tests
from settle.sensor import KNOWN_FACTS, adjusted_link, daily_measures

USEFUL, NEGLIGIBLE = 0, 0.10        # decision limits of the plan


def hall():
    raw = pd.read_csv(DATA / "hall" / "hall.csv", usecols=["id", "time", "gl", "Age", *HALL_COLUMNS], parse_dates=["time"])
    people = raw.groupby("id")[["Age", *HALL_COLUMNS]].first().rename(columns={**HALL_COLUMNS, "Age": "age"})
    people = people.mask(people < 0)
    days = {i: daily_measures(d.time, d.gl)["mean"] for i, d in raw.groupby("id")}
    return people.assign(sensor_mean=pd.Series({i: d.mean() for i, d in days.items()}),
                         sensor_days=pd.Series({i: len(d) for i, d in days.items()}))


def select(people):
    people = normal_blood_tests(people)
    return people[people.sensor_days >= MIN_DAYS].dropna(subset=["sensor_mean", "glucose_2h", *KNOWN_FACTS])


def decision(low, high):
    return "adds to the known facts" if low > USEFUL else "adds little or nothing" if high < NEGLIGIBLE else "undetermined"


def better_than_fasting(people):
    """Rank correlation with the 2-hour glucose: sensor minus fasting glucose, same resampled people."""
    values = people[["sensor_mean", "fasting_glucose", "glucose_2h"]].to_numpy()

    def gap(rows):
        sensor, fasting, outcome = np.moveaxis(rankdata(values[rows], axis=-2), -1, 0)
        link = lambda a: np.sum((a - a.mean(-1, keepdims=True)) * (outcome - outcome.mean(-1, keepdims=True)), -1) / (
            a.std(-1) * outcome.std(-1) * a.shape[-1])
        return link(sensor) - link(fasting)

    n = len(values)
    draws = np.random.default_rng(SEED).integers(n, size=(N_BOOTSTRAP, n))
    boot = np.concatenate([gap(part) for part in np.array_split(draws, 20)])
    return gap(np.arange(n)), *np.percentile(boot, [2.5, 97.5])


def main(source):
    people = select(hall() if source == "hall" else pd.read_csv(source))
    r, low, high = adjusted_link(people.sensor_mean, people.glucose_2h, people[KNOWN_FACTS])
    print(f"{len(people)} people, {(people.glucose_2h >= 140).sum()} with a 2-hour glucose of 140 or more")
    print(f"P1  sensor, adjusted link: {r:.2f} ({low:.2f} to {high:.2f}) -> {decision(low, high)}")
    print("S1  sensor minus fasting glucose: {:.2f} ({:.2f} to {:.2f})".format(*better_than_fasting(people)))
    if "insulin" in people:
        both = people.dropna(subset=["insulin"])
        print("S2  insulin, adjusted link: {:.2f} ({:.2f} to {:.2f})".format(*adjusted_link(both.insulin, both.glucose_2h, both[KNOWN_FACTS])), f"{len(both)} people")


if __name__ == "__main__":
    if sys.argv[1:] != ["hall"] and not (len(sys.argv) == 3 and sys.argv[2].startswith("https://osf.io/")):
        sys.exit("Give the data file and the public OSF link. The plan must be registered first.")
    main(sys.argv[1])
