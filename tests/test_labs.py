import numpy as np

from settle.labs import detection_by_lab, lab_factor


def test_lab_factors_have_the_requested_cv():
    z = np.random.default_rng(0).normal(size=1_000_000)
    factors = lab_factor(0.24, z)
    assert abs(factors.std() / factors.mean() - 0.24) < 0.002


def test_labs_that_agree_give_the_same_answer():
    people = np.random.default_rng(1).lognormal(size=(2, 500))
    rows = detection_by_lab(people[0] * 2, people[1], cv=0)
    assert len({r["found"] for r in rows}) == 1
    assert abs(rows[0]["false_alarms"] - 0.1) < 0.005
