"""Sensor measures by day, and the planned test: does the sensor add to the known facts?"""
import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

from .config import MIN_DAY_COVERAGE

KNOWN_FACTS = ["age", "bmi", "fasting_glucose", "hba1c"]


def daily_measures(time, glucose, step="5min"):
    """One row per complete day."""
    trace = pd.Series(np.asarray(glucose, float), index=pd.DatetimeIndex(time)).sort_index().resample(step).mean()
    per_day = pd.Timedelta("1D") / pd.Timedelta(step)
    day = trace.index.normalize()
    trace = trace[trace.groupby(day).transform("count") >= MIN_DAY_COVERAGE * per_day].dropna()
    days = trace.groupby(trace.index.normalize())
    night = trace[trace.index.hour < 6]
    return pd.DataFrame({
        "mean": days.mean(), "peaks": days.quantile(0.95), "above_140": days.apply(lambda d: (d > 140).mean()),
        "sd": days.std(), "night": night.groupby(night.index.normalize()).mean(),
    })


def one_day_stability(person, value):
    """Intraclass correlation: share of the variation of one day that comes from the person."""
    d = pd.DataFrame({"person": person, "value": value}).dropna()
    groups = d.groupby("person").value
    size, k = groups.size(), groups.ngroups
    between = (size * (groups.mean() - d.value.mean()) ** 2).sum() / (k - 1)
    within = ((d.value - groups.transform("mean")) ** 2).sum() / (len(d) - k)
    typical = (len(d) - (size**2).sum() / len(d)) / (k - 1)
    return (between - within) / (between + (typical - 1) * within)


def adjusted_link(sensor, glucose_2h, facts):
    """Rank correlation between sensor and 2-hour glucose, adjusted for the facts, with a 95% Fisher interval."""
    ranks = np.column_stack([rankdata(c) for c in (sensor, glucose_2h, *np.asarray(facts, float).T)])
    x = np.column_stack([np.ones(len(ranks)), ranks[:, 2:]])
    left = ranks[:, :2] - x @ np.linalg.lstsq(x, ranks[:, :2], rcond=None)[0]
    r = np.corrcoef(left.T)[0, 1]
    error = np.sqrt(1.06 / (len(ranks) - 3 - (x.shape[1] - 1)))
    return r, *np.tanh(np.arctanh(r) + np.array([-1, 1]) * norm.ppf(0.975) * error)
