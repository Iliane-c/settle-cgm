import numpy as np
import pandas as pd

from settle.sensor import adjusted_link, daily_measures, one_day_stability


def test_incomplete_day_is_left_out():
    time = pd.date_range("2026-01-01", periods=288 + 100, freq="5min")
    days = daily_measures(time, np.full(len(time), 100.0))
    assert len(days) == 1 and days["mean"].iloc[0] == 100 and days.above_140.iloc[0] == 0


def test_stability_is_one_when_days_are_identical_and_near_zero_for_noise():
    person = np.repeat(np.arange(200), 5)
    assert one_day_stability(person, person.astype(float)) == 1
    assert abs(one_day_stability(person, np.random.default_rng(0).normal(size=1000))) < 0.1


def test_adjustment_removes_a_link_that_only_passes_through_a_fact():
    rng = np.random.default_rng(1)
    fact = rng.normal(size=4000)
    sensor, glucose = fact + rng.normal(size=4000), fact + rng.normal(size=4000)
    noise = rng.normal(size=4000)
    assert adjusted_link(sensor, glucose, noise[:, None])[1] > 0.3
    assert abs(adjusted_link(sensor, glucose, fact[:, None])[0]) < 0.06
