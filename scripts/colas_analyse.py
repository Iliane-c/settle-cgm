"""Colas 2019 (public, via GlucoBench) : les mesures dynamiques du capteur prédisent-elles le diabète ?

ATTENTION : dans la copie publique, le lien entre courbes et dossiers cliniques repose sur le numéro de ligne
et n'a pas pu être vérifié contre le fichier d'origine (S1 File de l'article). Résultats provisoires.

Usage : python colas_analyse.py [--zip raw_data.zip] [--out dossier]
Dépendances : numpy pandas scipy lifelines
"""
import argparse, io, os, urllib.request, zipfile
import numpy as np, pandas as pd
from scipy.stats import chi2
from lifelines import CoxPHFitter

URL = "https://raw.githubusercontent.com/IrinaStatsLab/GlucoBench/main/raw_data.zip"


def acf(x,L=30):
    x=x-x.mean(); d=(x*x).sum()
    if d==0: return np.full(L,np.nan)
    return np.array([(x[k:]*x[:-k]).sum()/d for k in range(1,L+1)])


def dfa(x):
    y=np.cumsum(x-x.mean()); ns=np.unique(np.geomspace(8,max(9,len(x)//4),10).astype(int)); F=[]
    for n in ns:
        m=len(y)//n; Y=y[:m*n].reshape(m,n); t=np.arange(n)-(n-1)/2
        b=(Y@t)/(t@t); r=Y-Y.mean(1,keepdims=True)-np.outer(b,t); F.append(np.sqrt((r**2).mean()))
    return np.polyfit(np.log(ns),np.log(F),1)[0]


def sampen(x,m=2,rf=0.2):
    r=rf*x.std()
    def cnt(k):
        T=np.lib.stride_tricks.sliding_window_view(x,k)[:len(x)-m]
        d=np.abs(T[:,None,:]-T[None,:,:]).max(2)
        return ((d<=r).sum()-len(T))/2
    A,B=cnt(m+1),cnt(m); return -np.log(A/B) if A>0 and B>0 else np.nan


def ou_night(segs):
    taus=np.geomspace(5,600,30); sds=np.geomspace(3,60,14); noises=[0,1,2,3,4.5,6,9]
    best=(np.inf,np.nan)
    for tau in taus:
      for nz in noises:
        tot=np.zeros(len(sds))
        for tmin,v in segs:
            K=np.exp(-np.abs(tmin[:,None]-tmin[None,:])/tau); w,V=np.linalg.eigh(K)
            vy=V.T@v; v1=V.T@np.ones_like(v); n=len(v)
            for j,sd in enumerate(sds):
                e=sd**2*w+nz**2+0.25; a=(v1*v1/e).sum(); b=(v1*vy/e).sum()
                tot[j]+=np.log(e).sum()+np.log(a)+(vy*vy/e).sum()-b*b/a
        if tot.min()<best[0]: best=(tot.min(),tau)
    return best[1]


def metrics(t,g,night=True):
    s=pd.Series(g,index=t).sort_index(); s=s[~s.index.duplicated()]
    r=s.resample('5min').mean(); x=r.interpolate(limit=2).dropna().values
    a=acf(x); o={}
    o['mean']=x.mean(); o['sd']=x.std(ddof=1); o['cv']=o['sd']/o['mean']
    o['ac_var']=np.var(a,ddof=1); o['ac_mean']=a.mean(); o['ac1']=a[0]
    lo=np.where(acf(x,min(288,len(x)//2))<np.exp(-1))[0]; o['tau_ac']=(lo[0]+1)*5 if len(lo) else np.nan
    o['conga1']=(r-r.shift(12)).std(); o['dfa']=dfa(x); o['sampen']=sampen(x[:576])
    m=r.groupby([r.index.date, r.index.hour*60+r.index.minute]).mean().unstack(0)
    o['modd']=m.diff(axis=1).abs().stack().mean() if m.shape[1]>1 else np.nan
    if night:
        segs=[]
        for d,seg in r[r.index.hour<6].groupby(lambda i:i.date()):
            seg=seg.dropna()
            if len(seg)>=65: segs.append((((seg.index-seg.index[0]).total_seconds()/60).values,seg.values-seg.values.mean()))
        o['tau_night']=ou_night(segs) if segs else np.nan
    return o


def nights(d, keep=None):
    s=pd.Series(d.gl.values,index=d.time).sort_index(); s=s[~s.index.duplicated()]; r=s.resample('5min').mean().interpolate(limit=2)
    out=[]
    for day,seg in r[r.index.hour<6].groupby(lambda i:i.date()):
        seg=seg.dropna()
        if len(seg)>=65: out.append(seg)
    return out


def slope(seg): return np.polyfit(((seg.index-seg.index[0]).total_seconds()/3600).values,seg.values,1)[0]


def icc(a,b):
    Y=np.c_[a,b]; Y=Y[np.isfinite(Y).all(1)]; n,k=Y.shape; gm=Y.mean()
    msr=k*((Y.mean(1)-gm)**2).sum()/(n-1); msc=n*((Y.mean(0)-gm)**2).sum()/(k-1)
    mse=((Y-Y.mean(1,keepdims=True)-Y.mean(0,keepdims=True)+gm)**2).sum()/((n-1)*(k-1))
    return (msr-mse)/(msr+(k-1)*mse+k*(msc-mse)/n), n

def cox(df, cols):
    d = df[cols + ["follow.up", "ev"]].dropna().copy()
    for k in cols:
        d[k] = (d[k] - d[k].mean()) / d[k].std()
    return CoxPHFitter().fit(d, "follow.up", "ev"), d


def load(z, name):
    member = [n for n in z.namelist() if n.endswith(name) and "__MACOSX" not in n][0]
    d = pd.read_csv(io.BytesIO(z.read(member)))
    d["time"] = pd.to_datetime(d["time"])
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip")
    ap.add_argument("--out", default="resultats")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    raw = open(a.zip, "rb").read() if a.zip else urllib.request.urlopen(URL).read()
    z = zipfile.ZipFile(io.BytesIO(raw))
    c, h = load(z, "colas.csv"), load(z, "hall.csv")

    M = {}
    for i, d in c.groupby("id"):
        o = metrics(d.time, d.gl.values)
        N = nights(d)
        o["pente"] = np.mean([slope(s) for s in N]) if N else np.nan
        o["debut"] = np.mean([s.values[:6].mean() for s in N]) if N else np.nan
        first = d.iloc[0]
        o.update({k: first[k] for k in ["glycaemia", "HbA1c", "age", "BMI", "follow.up"]})
        o["ev"] = int(first.T2DM)
        M[i] = o
    M = pd.DataFrame(M).T.astype(float)
    M.to_csv(os.path.join(a.out, "colas_mesures_par_personne.csv"), index_label="id")

    base = ["HbA1c", "glycaemia"]
    names = ["ac_var", "mean", "sd", "cv", "conga1", "modd", "ac_mean", "ac1", "tau_ac", "dfa", "sampen", "tau_night", "pente"]
    rows = []
    for k in names:
        full, d = cox(M, base + [k])
        red, _ = cox(M.loc[d.index], base)
        alone, _ = cox(M, [k])
        for label, m in [("ajuste HbA1c + glycemie", full), ("non ajuste", alone)]:
            s = m.summary.loc[k]
            rows.append(dict(mesure=k, modele=label, n=int(m._n_examples), evenements=int(m.event_observed.sum()),
                             HR=s["exp(coef)"], bas=s["exp(coef) lower 95%"], haut=s["exp(coef) upper 95%"], p=s["p"]))
        rows[-2]["p_rapport_vraisemblance"] = chi2.sf(max(2 * (full.log_likelihood_ - red.log_likelihood_), 0), 1)
    R = pd.DataFrame(rows)
    R.to_csv(os.path.join(a.out, "colas_cox.csv"), index=False)
    print(R.round(3).to_string(index=False))

    keys = ["mean", "sd", "cv", "conga1", "ac_var", "ac_mean", "ac1", "tau_ac", "dfa", "sampen"]
    rel = []
    for cohort, data in [("Colas_24h", c), ("Hall_multi", h)]:
        half = [{}, {}]
        for i, d in data.groupby("id"):
            d = d.sort_values("time")
            if cohort == "Colas_24h":
                cut = d.time.iloc[0] + pd.Timedelta("24h")
                parts = [d[d.time < cut], d[d.time >= cut]]
                if min(map(len, parts)) < 230:
                    continue
            else:
                days = d.time.dt.date
                order = {day: j for j, day in enumerate(sorted(days.unique()))}
                if len(order) < 2:
                    continue
                parity = days.map(order) % 2
                parts = [d[parity == 0], d[parity == 1]]
            for j in (0, 1):
                half[j][i] = metrics(parts[j].time, parts[j].gl.values, night=False)
        A, B = pd.DataFrame(half[0]).T, pd.DataFrame(half[1]).T
        for k in keys:
            value, n = icc(A[k].values.astype(float), B[k].values.astype(float))
            rel.append(dict(mesure=k, donnees=cohort, icc=value, n=n))
    Rel = pd.DataFrame(rel)
    Rel.to_csv(os.path.join(a.out, "reproductibilite_icc.csv"), index=False)
    print(Rel.pivot(index="mesure", columns="donnees", values="icc").round(2))


if __name__ == "__main__":
    main()
