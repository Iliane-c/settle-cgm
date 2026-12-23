#!/usr/bin/env python3
"""Free-living CGM vs gold-standard insulin resistance (SSPG), trained in one cohort, tested in the other.

Data (not stored in this repository):
  git clone https://github.com/aametwally/Metabolic_Subphenotype_Predictor   (cohort B)
  unzip raw_data.zip from https://github.com/IrinaStatsLab/GlucoBench        (cohort A: raw_data/hall.csv)

Usage:
  python insulin_resistance.py --hall raw_data/hall.csv --msp Metabolic_Subphenotype_Predictor --out docs/en
Plan: docs/en/analysis-plan-insulin-resistance.md
"""
import argparse, os
import numpy as np, pandas as pd
from scipy import stats

BASE = ['a1c', 'fpg', 'bmi']
CGM = ['mean', 'cv', 'above140', 'night_mean', 'night_slope', 'night_sd']
SETS = {'M0 clinical': BASE, 'M1 CGM': CGM, 'M2 clinical+CGM': BASE + CGM}
CAT_B = {'<18.5': 0, '18.5-24.9': 1, '25-29.9': 2, '30-34.9': 3, '35-39.9': 4}


def bmicat(v):
    return 0 if v < 18.5 else 1 if v < 25 else 2 if v < 30 else 3 if v < 35 else 4


def features(t, g):
    x = pd.Series(g.values, index=pd.DatetimeIndex(t)).sort_index().resample('5min').mean()
    days = [d for _, d in x.groupby(x.index.date) if d.notna().sum() >= 0.8 * 288]
    if len(days) < 3:
        return None
    v = pd.concat(days).dropna()
    means, slopes = [], []
    for d in days:
        n = d[d.index.hour < 6]
        if n.notna().sum() >= 0.8 * 72:
            n = n.dropna()
            hours = (n.index - n.index[0].normalize()).total_seconds() / 3600
            means.append(n.mean())
            slopes.append(np.polyfit(hours, n.values, 1)[0])
    if len(means) < 3:
        return None
    return dict(mean=v.mean(), cv=v.std() / v.mean() * 100, above140=(v > 140).mean() * 100,
                night_mean=np.mean(means), night_slope=np.median(slopes),
                night_sd=np.std(means, ddof=1), n_days=len(days))


def build(ids, series, clin):
    rows = []
    for i in ids:
        f = features(*series(i))
        if f:
            rows.append({'id': i, **f, **clin(i)})
    return pd.DataFrame(rows).set_index('id')


def load(hall_csv, msp):
    h = pd.read_csv(hall_csv, usecols=['id', 'time', 'gl', 'BMI', 'A1C', 'FBG', 'SSPG'], parse_dates=['time'])
    hg = {i: d for i, d in h.groupby('id')}
    a = build([i for i, d in hg.items() if pd.notna(d.SSPG.iloc[0])],
              lambda i: (hg[i].time, hg[i].gl),
              lambda i: dict(a1c=hg[i].A1C.iloc[0], fpg=hg[i].FBG.iloc[0],
                             bmi=bmicat(hg[i].BMI.iloc[0]), sspg=hg[i].SSPG.iloc[0]))
    a = a[~(a[['a1c', 'fpg', 'sspg']] < 0).any(axis=1)]  # -1 codes a missing value
    d = os.path.join(msp, 'data')
    c = pd.read_csv(os.path.join(d, 'filtered_cgm_03222026.csv'), parse_dates=['timestamp'])
    p = pd.read_csv(os.path.join(d, 'filtered_study_participants_characteristics.csv'))
    m = pd.read_csv(os.path.join(d, 'filtered_metabolic_tests.csv'))
    p = p.drop_duplicates('SubjectID').set_index('SubjectID')
    s = m.dropna(subset=['sspg']).drop_duplicates('SubjectID').set_index('SubjectID')
    c['g'] = pd.to_numeric(c.glucose_value.replace({'Low': '40', 'High': '400'}))
    cg = {i: x for i, x in c.groupby('subject')}
    b = build([i for i in s.index if i in cg],
              lambda i: (cg[i].timestamp, cg[i].g),
              lambda i: dict(a1c=p.HbA1c[i], fpg=p.FPG[i], bmi=CAT_B[p.BMI[i]], sspg=s.sspg[i]))
    return a, b


def ridge(xtr, ytr, xte, lam):
    mu, sd = xtr.mean(0), xtr.std(0)
    sd[sd == 0] = 1
    z = (xtr - mu) / sd
    w = np.linalg.solve(z.T @ z + lam * np.eye(z.shape[1]), z.T @ (ytr - ytr.mean()))
    return ((xte - mu) / sd) @ w + ytr.mean()


def fit(tr, te, cols):
    x, y = tr[cols].values.astype(float), tr.sspg.values.astype(float)
    grid = np.logspace(-2, 3, 26)
    err = [np.mean([(y[i] - ridge(np.delete(x, i, 0), np.delete(y, i), x[i:i + 1], l)[0]) ** 2
                    for i in range(len(y))]) for l in grid]
    lam = grid[int(np.argmin(err))]
    return ridge(x, y, te[cols].values.astype(float), lam), lam


def auc(y, score):
    r = stats.rankdata(score)
    n1 = y.sum()
    n0 = len(y) - n1
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else np.nan


def partial(d, f):
    rk = d[[f, 'sspg'] + BASE].rank()
    x = np.column_stack([np.ones(len(d)), rk[BASE].values])
    res = lambda v: v - x @ np.linalg.lstsq(x, v, rcond=None)[0]
    r = np.corrcoef(res(rk[f].values), res(rk.sspg.values))[0, 1]
    df = len(d) - 2 - len(BASE)
    t = r * np.sqrt(df / (1 - r ** 2))
    return r, 2 * stats.t.sf(abs(t), df)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hall', required=True)
    ap.add_argument('--msp', required=True)
    ap.add_argument('--out', default='.')
    args = ap.parse_args()
    a, b = load(args.hall, args.msp)
    rng = np.random.default_rng(20261222)
    rows = []
    for name, tr, te in (('train A, test B (primary)', a, b), ('train B, test A', b, a)):
        preds = {k: fit(tr, te, v) for k, v in SETS.items()}
        y = te.sspg.values
        ir = (y >= 120).astype(int)
        n = len(y)
        idx = rng.integers(0, n, (10000, n))
        rho = {k: np.array([stats.spearmanr(y[i], preds[k][0][i]).statistic for i in idx]) for k in preds}
        au = {k: np.array([auc(ir[i], preds[k][0][i]) for i in idx]) for k in preds}
        for k, (yh, lam) in preds.items():
            rows.append(dict(direction=name, model=k, n_train=len(tr), n_test=n, n_IR=int(ir.sum()),
                             spearman=stats.spearmanr(y, yh).statistic,
                             sp_lo=np.nanpercentile(rho[k], 2.5), sp_hi=np.nanpercentile(rho[k], 97.5),
                             auroc=auc(ir, yh), au_lo=np.nanpercentile(au[k], 2.5),
                             au_hi=np.nanpercentile(au[k], 97.5), mae=np.mean(np.abs(y - yh)), lam=lam))
        for k in ('M1 CGM', 'M2 clinical+CGM'):
            diff = rho[k] - rho['M0 clinical']
            point = (stats.spearmanr(y, preds[k][0]).statistic
                     - stats.spearmanr(y, preds['M0 clinical'][0]).statistic)
            print(f'{name} | {k} minus M0: dSpearman {point:.3f} CI {np.nanpercentile(diff, [2.5, 97.5]).round(3)}')
    res = pd.DataFrame(rows)
    feats = []
    for coh, d in (('A', a), ('B', b)):
        for f in CGM + BASE:
            r, p = stats.spearmanr(d[f], d.sspg)
            row = dict(cohort=coh, n=len(d), feature=f, spearman=r, p=p)
            if f in CGM:
                row['partial'], row['partial_p'] = partial(d, f)
            feats.append(row)
    os.makedirs(args.out, exist_ok=True)
    res.to_csv(os.path.join(args.out, 'cross_cohort_models.csv'), index=False)
    pd.DataFrame(feats).to_csv(os.path.join(args.out, 'feature_associations.csv'), index=False)
    print(res.round(3).to_string(index=False))


if __name__ == '__main__':
    main()
