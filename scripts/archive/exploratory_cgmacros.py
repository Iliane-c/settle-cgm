#!/usr/bin/env python3
"""Exploratory: sensor mean glucose vs HOMA-IR in CGMacros. Usage: python exploratory_cgmacros.py data/CGMacros"""
import glob, sys
import numpy as np, pandas as pd
from scipy import stats

root = sys.argv[1]
bio = pd.read_csv(f'{root}/bio.csv')
bio.columns = [c.strip() for c in bio.columns]
rows = []
for p in sorted(glob.glob(f'{root}/CGMacros-*/CGMacros-*.csv')):
    d = pd.read_csv(p)
    d.columns = [c.strip() for c in d.columns]
    d.index = pd.to_datetime(d['Timestamp'])
    r = {'subject': int(p[-7:-4])}
    for col, k in [('Dexcom GL', 'dexcom'), ('Libre GL', 'libre')]:
        x = d[col].dropna().groupby(level=0).mean().resample('1min').mean()
        days = [g.dropna() for _, g in x.groupby(x.index.date) if g.notna().sum() >= 0.8 * 1440]
        if len(days) >= 3:
            r[k] = pd.concat(days).mean()
    rows.append(r)
df = pd.DataFrame(rows).merge(bio, on='subject')
df['homa'] = df['Fasting GLU - PDL (Lab)'] * df['Insulin'] / 405
normal = df[(df['A1c PDL (Lab)'] < 5.7) & (df['Fasting GLU - PDL (Lab)'] < 100)]
print('participants', len(df), '| normal blood tests', len(normal), '| of which HOMA-IR >= 2.9:', int((normal.homa >= 2.9).sum()))
for name, a in [('normal', normal), ('all', df)]:
    for k in ['dexcom', 'libre']:
        s = a[['homa', k]].dropna()
        print(name, k, 'n', len(s), 'Spearman', round(stats.spearmanr(s.homa, s[k]).statistic, 2))
    print(name, 'Dexcom vs Libre Spearman', round(stats.spearmanr(a.dexcom, a.libre, nan_policy='omit').statistic, 2))
print('median Dexcom minus Libre (mg/dL)', round((df.dexcom - df.libre).median(), 1))
