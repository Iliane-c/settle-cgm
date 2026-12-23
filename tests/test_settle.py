"""Checks on cases where the right answer is known. Usage: python -m pytest"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from settle.data import normal_blood_tests
from settle.features import mean_glucose
from settle.stats import alerts, auroc


def test_auroc_perfect_reversed_and_ties():
    low, high = np.array([1.0, 2.0]), np.array([3.0, 4.0])
    assert auroc(high, low) == 1
    assert auroc(low, high) == 0
    assert auroc(low, low) == 0.5


def test_auroc_on_many_resamples_matches_one_by_one():
    rng = np.random.default_rng(0)
    res, sen = rng.normal(1, 1, (5, 8)), rng.normal(0, 1, (5, 12))
    np.testing.assert_allclose(auroc(res, sen), [auroc(r, s) for r, s in zip(res, sen)])


def test_alert_threshold_leaves_ninety_percent_alone():
    sensitive = np.arange(100.0)
    assert alerts(sensitive, sensitive).sum() == 10


def test_mean_glucose_needs_enough_complete_days():
    times = pd.date_range("2026-01-01", periods=3 * 288, freq="5min")
    values = np.full(len(times), 100.0)
    assert mean_glucose(times, values, "5min") == 100
    assert np.isnan(mean_glucose(times[:288], values[:288], "5min"))


def test_normal_blood_tests_limits_are_strict():
    people = pd.DataFrame({"hba1c": [5.6, 5.7, 5.0], "fasting_glucose": [99, 90, 100]})
    assert list(normal_blood_tests(people).index) == [0]
