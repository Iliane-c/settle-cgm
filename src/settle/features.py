"""Summarise a sensor trace."""
import numpy as np
import pandas as pd

from .config import MIN_DAY_COVERAGE, MIN_DAYS


def mean_glucose(times, glucose, freq):
    """Mean glucose over complete enough days, or NaN if there are too few.

    freq is the sampling step of the sensor data, for example "5min".
    """
    trace = pd.Series(np.asarray(glucose, float), index=pd.DatetimeIndex(times))
    trace = trace.sort_index().resample(freq).mean()
    readings_per_day = pd.Timedelta("1D") / pd.Timedelta(freq)
    day = trace.index.normalize()
    complete = trace.groupby(day).transform("count") >= MIN_DAY_COVERAGE * readings_per_day
    kept = trace[complete].dropna()
    if kept.index.normalize().nunique() < MIN_DAYS:
        return np.nan
    return kept.mean()
