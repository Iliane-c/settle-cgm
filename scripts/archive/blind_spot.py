#!/usr/bin/env python3
"""Blind spot of a glucose sensor among people with normal blood tests. Plan: docs/en/analysis-plan-blind-spot.md
Data: unzip raw_data.zip from https://github.com/IrinaStatsLab/GlucoBench (raw_data/hall.csv)
Usage: python blind_spot.py raw_data/hall.csv"""
import sys
import numpy as np, pandas as pd

def features(t, g):
    x = pd.Series(g.values, index=pd.DatetimeIndex(t)).sort_index().resample('5min').mean()
    days = [d for _, d in x.groupby(x.index.date) if d.notna().sum() >= 0.8 * 288]
    if len(days) < 3:
        return None
    v = pd.concat(days).dropna()
    return dict(mean=v.mean(), above140=(v > 140).mean() * 100, cv=v.std() / v.mean() * 100)

def load(path):
    h = pd.read_csv(path, usecols=['id', 'time', 'gl', 'BMI', 'A1C', 'FBG', 'SSPG'], parse_dates=['time'])
    rows = []
    for i, d in h.groupby('id'):
        f = features(d.time, d.gl)
        r = d.iloc[0]
        if f and min(r.SSPG, r.A1C, r.FBG) >= 0:   # -1 codes a missing value
            rows.append(dict(id=i, sspg=r.SSPG, a1c=r.A1C, fpg=r.FBG, bmi=r.BMI, **f))
    return pd.DataFrame(rows)

def auc(y, s):
    a, b = s[y == 1][:, None], s[y == 0][None, :]
    return (a > b).mean() + 0.5 * (a == b).mean()

def detected(y, s):   # share of resistant people above the 90th percentile of sensitive people
    return (s[y == 1] > np.quantile(s[y == 0], 0.9)).mean()

def evaluate(d, col, cut, rng):
    y, s = (d.sspg.values >= cut).astype(int), d[col].values
    p, q = np.where(y == 1)[0], np.where(y == 0)[0]
    boot = []
    for _ in range(10000):
        i = np.r_[rng.choice(p, len(p)), rng.choice(q, len(q))]
        boot.append((auc(y[i], s[i]), detected(y[i], s[i])))
    lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
    perm = np.mean([auc(rng.permutation(y), s) >= auc(y, s) for _ in range(10000)])
    return dict(cut=cut, measure=col, n=len(d), n_resistant=len(p), auroc=auc(y, s), auroc_lo=lo[0],
                auroc_hi=hi[0], detected=detected(y, s), det_lo=lo[1], det_hi=hi[1], p_shuffled=perm)

if __name__ == '__main__':
    d = load(sys.argv[1])
    n = d[(d.a1c < 5.7) & (d.fpg < 100)]
    print('people with sensor and SSPG:', len(d), '| normal blood tests:', len(n))
    rng = np.random.default_rng(20261222)
    out = [evaluate(n, c, cut, rng) for cut in (120, 150) if ((n.sspg >= cut).sum() >= 3)
           for c in ('mean', 'above140', 'cv', 'bmi')]
    res = pd.DataFrame(out)
    print(res.round(2).to_string(index=False))
    res.to_csv('blind_spot_hall.csv', index=False)
