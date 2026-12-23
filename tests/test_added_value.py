import numpy as np
import pandas as pd

from settle.added_value import design, folds, held_out_auroc, logistic


def test_logistic_finds_known_effects():
    rng = np.random.default_rng(6)
    x = np.column_stack([np.ones(40_000), rng.normal(size=(40_000, 2))])
    y = rng.random(40_000) < 1 / (1 + np.exp(-(x @ [-1, 0.8, 0])))
    assert np.allclose(logistic(x, y, np.ones(len(y))), [-1, 0.8, 0], atol=0.05)


def test_a_useless_measure_gives_no_gain_and_a_useful_one_does():
    rng = np.random.default_rng(7)
    n = 6000
    p = pd.DataFrame({"a": rng.normal(size=n), "useful": rng.normal(size=n), "noise": rng.normal(size=n),
                      "stratum": rng.integers(0, 20, n), "unit": rng.integers(1, 3, n)})
    y = rng.random(n) < 1 / (1 + np.exp(2 - p.a.to_numpy() - p.useful.to_numpy()))
    auc = lambda columns: held_out_auroc(design(p, columns), y, np.ones(n), folds(p))
    assert abs(auc(["a", "noise"]) - auc(["a"])) < 0.005
    assert auc(["a", "useful"]) - auc(["a"]) > 0.05
