"""Estimates for a survey with weights, strata and sampling units."""
import numpy as np
import pandas as pd
from scipy.stats import t as student


def share(people, yes, among):
    """Weighted share of `yes` in the group `among`, with a 95% interval (Taylor linearisation).

    `people` must hold the whole sample: the group is a subset, the design is not.
    """
    w = people.weight * among
    estimate = (w * yes).sum() / w.sum()
    parts = (w * (yes - estimate) / w.sum()).groupby([people.stratum, people.unit]).sum()
    by_stratum = parts.groupby(level=0)
    n = by_stratum.transform("size")
    variance = (n / (n - 1) * (parts - by_stratum.transform("mean")) ** 2).sum()
    half = student.ppf(0.975, len(parts) - parts.index.get_level_values(0).nunique()) * np.sqrt(variance)
    return estimate, estimate - half, estimate + half


def cox(x, entry, leave, died, weight, steps=12):
    """Weighted Cox model with delayed entry (Breslow ties, Newton steps). Returns log hazard ratios."""
    events = np.unique(leave[died])
    at_risk = ((entry[None] < events[:, None]) & (leave[None] >= events[:, None])).astype(float)
    deaths = np.array([(weight * (died & (leave == e))).sum() for e in events])
    observed = (weight * died) @ x
    beta = np.zeros(x.shape[1])
    pairs = x[:, :, None] * x[:, None, :]
    for _ in range(steps):
        risk = weight * np.exp(x @ beta)
        s0 = at_risk @ risk
        mean = (at_risk @ (risk[:, None] * x)) / s0[:, None]
        load = (deaths / s0) @ at_risk * risk
        information = np.tensordot(load, pairs, axes=1) - (mean * deaths[:, None]).T @ mean
        step = np.linalg.solve(information, observed - deaths @ mean)
        beta = beta + step
        if np.abs(step).max() < 1e-8:
            break
    return beta


def jackknife(people, statistic):
    """Value of statistic(weights) and its 95% interval, leaving out one sampling unit at a time."""
    weight = people.weight.to_numpy() / people.weight.mean()
    stratum, unit = people.stratum.to_numpy(), people.unit.to_numpy()
    value = np.atleast_1d(statistic(weight))
    variance, n_units, strata = np.zeros(len(value)), 0, np.unique(stratum)
    for h in strata:
        inside = stratum == h
        units = np.unique(unit[inside])
        n = len(units)
        n_units += n
        if n < 2:
            continue
        for u in units:
            w = np.where(inside, np.where(unit == u, 0, weight * n / (n - 1)), weight)
            variance += (n - 1) / n * (np.atleast_1d(statistic(w)) - value) ** 2
    half = student.ppf(0.975, n_units - len(strata)) * np.sqrt(variance)
    return value, value - half, value + half


def cox_survey(people, columns, entry="age", leave="leave", died="died"):
    """Cox model for a survey. One row per column: hazard ratio and 95% interval."""
    x = people[columns].to_numpy(float)
    x = x - x.mean(axis=0)
    entry, leave, died = (people[c].to_numpy() for c in (entry, leave, died))
    died = died.astype(bool)
    fit = lambda w: cox(x[w > 0], entry[w > 0], leave[w > 0], died[w > 0], w[w > 0])
    result = np.exp(jackknife(people, fit))
    return pd.DataFrame(result.T, index=columns, columns=["hazard_ratio", "ci_low", "ci_high"])


def weighted_auroc(score, case, weight):
    """Chance that a case scores higher than a non-case, with weights (ties count half)."""
    order = np.argsort(score)
    score, case, weight = score[order], case[order], weight[order]
    _, group = np.unique(score, return_inverse=True)
    cases = np.bincount(group, weight * case)
    others = np.bincount(group, weight * ~case)
    below = np.cumsum(others) - others
    return (cases * (below + others / 2)).sum() / (cases.sum() * others.sum())
