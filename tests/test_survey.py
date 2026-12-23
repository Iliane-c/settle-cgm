import numpy as np
import pandas as pd

from settle import nhanes
from settle.stats import auroc
from settle.survey import cox, cox_survey, jackknife, share, weighted_auroc


def test_insulin_conversions_undo_each_other():
    x = np.array([3.0, 10.0, 40.0])
    assert np.allclose(nhanes.roche_to_tosoh(nhanes.tosoh_to_roche(x)), x, rtol=0.02)


def test_share_uses_weights_and_group():
    people = pd.DataFrame({"weight": [1, 3, 1, 1], "stratum": 1, "unit": [1, 1, 2, 2]})
    estimate, low, high = share(people, pd.Series([0, 1, 1, 0]), pd.Series([True, True, True, False]))
    assert np.isclose(estimate, 4 / 5) and low < estimate < high


def test_cox_finds_a_known_effect():
    rng = np.random.default_rng(1)
    n = 6000
    x = rng.normal(size=n)
    entry = rng.uniform(20, 70, n)
    death = entry + rng.exponential(1 / (0.03 * np.exp(0.5 * x)))
    leave = np.minimum(death, entry + 10)
    beta = cox(x[:, None], entry, leave, death <= entry + 10, np.ones(n))
    assert abs(beta[0] - 0.5) < 0.07


def test_cox_survey_interval_covers_no_effect():
    rng = np.random.default_rng(2)
    n = 1500
    people = pd.DataFrame({"x": rng.normal(size=n), "age": rng.uniform(20, 70, n), "weight": 1.0,
                           "stratum": rng.integers(0, 10, n), "unit": rng.integers(1, 3, n)})
    people["leave"] = people.age + rng.exponential(20, n).clip(max=10)
    people["died"] = people.leave < people.age + 10
    row = cox_survey(people, ["x"]).loc["x"]
    assert row.ci_low < 1 < row.ci_high


def test_weighted_auroc_matches_repeated_people():
    rng = np.random.default_rng(4)
    score, case, weight = rng.integers(0, 20, 200), rng.random(200) < 0.3, rng.integers(1, 5, 200)
    many, many_case = np.repeat(score, weight), np.repeat(case, weight)
    assert np.isclose(weighted_auroc(score, case, weight), auroc(many[many_case], many[~many_case]))


def test_jackknife_and_taylor_agree_on_a_share():
    rng = np.random.default_rng(5)
    n = 4000
    people = pd.DataFrame({"weight": rng.uniform(1, 3, n), "stratum": rng.integers(0, 15, n), "unit": rng.integers(1, 3, n)})
    yes = pd.Series(rng.random(n) < 0.3)
    taylor = share(people, yes, pd.Series(True, index=people.index))
    jack = [v[0] for v in jackknife(people, lambda w: (w * yes).sum() / w.sum())]
    assert np.allclose(taylor, jack, atol=0.002)
