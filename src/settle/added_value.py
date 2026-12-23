"""How much does one more measure improve a weighted logistic model, on people not used to fit it?"""
import numpy as np

from .survey import weighted_auroc


def logistic(x, y, weight, steps=25):
    """Weighted logistic regression (Newton steps). Column 0 must be the intercept."""
    beta = np.zeros(x.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-x @ beta))
        gradient = x.T @ (weight * (y - p))
        information = (x * (weight * p * (1 - p))[:, None]).T @ x
        step = np.linalg.solve(information, gradient)
        beta = beta + step
        if np.abs(step).max() < 1e-8:
            break
    return beta


def design(people, columns):
    """Intercept and standardised columns."""
    x = people[columns].to_numpy(float)
    return np.column_stack([np.ones(len(x)), (x - x.mean(axis=0)) / x.std(axis=0)])


def folds(people, groups=10, seed=0):
    """Whole sampling units are kept together."""
    unit = people.groupby(["stratum", "unit"]).ngroup().to_numpy()
    return np.random.default_rng(seed).permutation(np.arange(unit.max() + 1) % groups)[unit]


def held_out_auroc(x, y, weight, fold):
    score = np.empty(len(y))
    for f in np.unique(fold):
        test = fold == f
        score[test] = x[test] @ logistic(x[~test], y[~test], weight[~test])
    return weighted_auroc(score, y, weight)
