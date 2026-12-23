# Test CGMacros : le temps de retour nocturne est-il mesurable et stable ?
# Entree : data/CGMacros (hors GitHub). Sortie : docs/nuits_cgmacros_resultats.csv et les chiffres imprimes.
import glob, pathlib
import numpy as np, pandas as pd

base = pathlib.Path(__file__).resolve().parents[1]
data = base / "data" / "CGMacros"
SENS = {"Dexcom": ("Dexcom GL", 5), "Libre": ("Libre GL", 15)}
tg = np.geomspace(5, 600, 36); sg = np.geomspace(3, 60, 16); ng = np.array([0, 1, 2, 3, 4.5, 6, 9.])
S2 = (sg**2)[:, None, None, None]; N2 = (ng**2)[None, :, None, None]

# 1. Points natifs (les fichiers sont interpoles a 1 min), nuits 00:00-06:00 sans repas de 22:00 a 06:00
nights = []
for p in sorted(glob.glob(str(data / "CGMacros-0*" / "CGMacros-0*.csv"))):
    sid = int(p[-7:-4]); x = pd.read_csv(p); ts = pd.to_datetime(x.Timestamp); meal = ts[x["Meal Type"].notna()]
    for name, (col, P) in SENS.items():
        v = x[col]; kink = (v.diff().diff().shift(-1).abs() > 1e-6) & v.notna()
        for day in sorted(ts.dt.date.unique()):
            start = pd.Timestamp(day); w = (ts >= start) & (ts < start + pd.Timedelta(hours=6))
            if ((meal >= start - pd.Timedelta(hours=2)) & (meal < start + pd.Timedelta(hours=6))).any(): continue
            k = ts[w & kink].dt.minute % P
            if len(k) < 5: continue
            sel = w & (ts.dt.minute % P == int(k.mode().iloc[0])) & v.notna()
            if sel.sum() < 0.9*360/P: continue
            t = ((ts[sel] - start).dt.total_seconds()/60).values.round().astype(int)
            nights.append((name, sid, str(day), t, v[sel].values.astype(float)))

meta = pd.DataFrame([(sn, s, d, y.mean(), y.std(ddof=1)) for sn, s, d, t, y in nights],
                    columns=["sensor", "s", "day", "mean", "sd"])
groups = {}
for i, (sn, s, d, t, y) in enumerate(nights): groups.setdefault((sn, t.tobytes()), []).append(i)

# 2. Vraisemblance restreinte : OU + bruit blanc ; moyenne (ou droite) inconnue pour chaque nuit
def likelihood(trend):
    LL = np.empty((len(nights), len(tg), len(sg)*len(ng)))
    for ids in groups.values():
        t = nights[ids[0]][3]; T = len(t); lag = np.abs(np.subtract.outer(t, t)).astype(float)
        X = np.c_[np.ones(T), (t - t.mean())/360] if trend else np.ones((T, 1)); m = X.shape[1]
        Y = np.stack([nights[i][4] for i in ids], 1); Y = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
        for a, tau in enumerate(tg):
            C = (S2*np.exp(-lag/tau) + N2*np.eye(T) + 1e-4*np.eye(T)).reshape(-1, T, T)
            L = np.linalg.cholesky(C)
            Z = np.linalg.solve(L, np.broadcast_to(np.c_[X, Y], (len(C), T, m + Y.shape[1])))
            U, z = Z[:, :, :m], Z[:, :, m:]; M = U.transpose(0, 2, 1) @ U; b = U.transpose(0, 2, 1) @ z
            ld = 2*np.log(np.diagonal(L, axis1=1, axis2=2)).sum(1)
            LL[ids, a, :] = (-0.5*(ld[:, None] + np.linalg.slogdet(M)[1][:, None]
                             + (z**2).sum(1) - (b*np.linalg.solve(M, b)).sum(1))).T
    return LL

LL, LLd = likelihood(False), likelihood(True)
tau_of = lambda L, ids: tg[L[ids].sum(0).max(1).argmax()]

res = []
for (sn, s), g in meta.groupby(["sensor", "s"]):
    ids = list(g.sort_values("day").index)
    if len(ids) < 4: continue
    r = dict(sensor=sn, s=s, nights=len(ids), tau=tau_of(LL, ids), sd=np.sqrt((g.sd**2).mean()),
             mean=g["mean"].mean(), tau_det=tau_of(LLd, ids))
    for k, sub in (("odd", ids[0::2]), ("even", ids[1::2])):
        r["tau_"+k] = tau_of(LL, sub); r["det_"+k] = tau_of(LLd, sub)
        r["sd_"+k] = np.sqrt((meta.sd[sub]**2).mean()); r["mean_"+k] = meta["mean"][sub].mean()
    res.append(r)
bio = pd.read_csv(data / "bio.csv")
res = pd.DataFrame(res).merge(bio[["subject", "A1c PDL (Lab)"]].rename(columns={"subject": "s", "A1c PDL (Lab)": "a1c"}), on="s")
res["groupe"] = pd.cut(res.a1c, [0, 5.65, 6.45, 20], labels=["sans", "prediabete", "DT2"])
res.to_csv(base / "docs" / "nuits_cgmacros_resultats.csv", index=False)

# 3. Resultats (intervalles a 95 % par reechantillonnage des personnes)
rng = np.random.default_rng(1)
rs = lambda a, b: float(np.corrcoef(pd.Series(a).rank(), pd.Series(b).rank())[0, 1])
auc = lambda p, n: float(((p[:, None] > n[None, :]) + 0.5*(p[:, None] == n[None, :])).mean())
def boot(f, n, B=5000): return np.nanpercentile([f(rng.integers(0, n, n)) for _ in range(B)], [2.5, 97.5]).round(2)
for sn, g in res.groupby("sensor"):
    g = g.reset_index(drop=True); n = len(g)
    print("\n==", sn, n, "personnes ; au plafond :", int((g.tau >= 599).sum()))
    print(g.groupby("groupe", observed=True)[["tau", "tau_det", "sd", "mean"]].median().round(1))
    for label, m, odd, even in [("tau", "tau", "tau_odd", "tau_even"), ("tau sans droite", "tau_det", "det_odd", "det_even"),
                                ("ecart-type", "sd", "sd_odd", "sd_even"), ("moyenne", "mean", "mean_odd", "mean_even")]:
        a, b = g[odd].values, g[even].values
        P, N = g[g.groupe == "DT2"][m].values, g[g.groupe == "sans"][m].values
        ci = np.percentile([auc(rng.choice(P, len(P)), rng.choice(N, len(N))) for _ in range(5000)], [2.5, 97.5]).round(2)
        print(label, "| accord moities", round(rs(a, b), 2), boot(lambda i: rs(a[i], b[i]), n), "| AUC DT2/sans", round(auc(P, N), 2), ci)
    for m in ["tau", "tau_det"]:
        M = g[[m, "sd", "mean", "a1c"]].rank().values
        def partial(i):
            V = M[i]; X = np.c_[np.ones(len(i)), V[:, 1], V[:, 2]]; e = lambda y: y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
            return np.corrcoef(e(V[:, 0]), e(V[:, 3]))[0, 1]
        print("correlation partielle avec HbA1c (ecart-type, moyenne fixes)", m, round(partial(np.arange(n)), 2), boot(partial, n, 2000))
w = res.pivot(index="s", columns="sensor", values=["tau", "sd", "mean"]).dropna()
print("\nDexcom contre Libre, n =", len(w))
for m in ["tau", "sd", "mean"]:
    a, b = w[(m, "Dexcom")].values, w[(m, "Libre")].values
    print(m, round(rs(a, b), 2), boot(lambda i: rs(a[i], b[i]), len(w)))
