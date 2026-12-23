# Simulation : retrouve-t-on un temps de retour connu (tau = 1/gamma) sur une nuit de capteur ?
# Signal : Ornstein-Uhlenbeck (sans repas) + bruit blanc de capteur. Ligne de base inconnue.
import numpy as np, csv
rng = np.random.default_rng(20261222)
NIGHT_MIN, SD_GLU = 480, 10.0            # nuit de 8 h ; ecart-type stationnaire suppose (mg/dL)
TAUS, NOISES, DTS = [30, 60, 120], [0.0, 3.0, 6.0], [5, 15]
N_PERSON, N_NIGHT = 200, 10
tg = np.geomspace(5, 600, 36); sg = np.geomspace(4, 30, 14); ng = np.linspace(0, 9, 10)

def simulate(tau, noise, dt):
    n, T = N_PERSON*N_NIGHT, NIGHT_MIN//dt
    phi = np.exp(-dt/tau); x = np.empty((n, T)); x[:, 0] = rng.normal(0, SD_GLU, n)
    for t in range(1, T):
        x[:, t] = phi*x[:, t-1] + rng.normal(0, SD_GLU*np.sqrt(1-phi**2), n)
    return x + rng.normal(0, noise, (n, T))

def loglik(y, dt):
    """Vraisemblance restreinte (moyenne de chaque nuit inconnue) sur la grille tau x sd x bruit."""
    T = y.shape[1]; lag = np.abs(np.subtract.outer(np.arange(T), np.arange(T)))*dt
    out = np.empty((len(tg), len(sg)*len(ng), y.shape[0]))
    S2 = (sg**2)[:, None, None, None]; N2 = (ng**2)[None, :, None, None]
    for i, tau in enumerate(tg):
        C = (S2*np.exp(-lag/tau) + N2*np.eye(T) + 1e-6*np.eye(T)).reshape(-1, T, T)
        L = np.linalg.cholesky(C); Li = np.linalg.inv(L)
        z = Li @ y.T; u = Li.sum(axis=2)
        uu = (u**2).sum(1); uz = np.einsum("gt,gtn->gn", u, z)
        logdet = 2*np.log(np.diagonal(L, axis1=1, axis2=2)).sum(1)
        out[i] = -0.5*(logdet[:, None] + np.log(uu)[:, None] + (z**2).sum(1) - uz**2/uu[:, None])
    return out

def naive(y, dt):
    """Autocorrelation a un pas : ce que fait un calcul direct."""
    d = y - y.mean(1, keepdims=True)
    r = (d[:, 1:]*d[:, :-1]).sum(1)/(d**2).sum(1)
    return np.where(r > 0, np.clip(-dt/np.log(np.clip(r, 1e-9, 0.999999)), 5, 600), 5.0)

rows, est = [], {}
for dt in DTS:
    for noise in NOISES:
        for tau in TAUS:
            y = simulate(tau, noise, dt); ll = loglik(y, dt)
            one = tg[ll.max(1).argmax(0)]
            ten = tg[ll.reshape(len(tg), -1, N_PERSON, N_NIGHT).sum(3).max(1).argmax(0)]
            nv = naive(y, dt); nv10 = np.median(nv.reshape(N_PERSON, N_NIGHT), 1)
            for name, v in [("naif, 1 nuit", nv), ("naif, 10 nuits", nv10), ("modele, 1 nuit", one), ("modele, 10 nuits", ten)]:
                est[(dt, noise, tau, name)] = v
                q = np.percentile(v, [25, 50, 75])
                rows.append([dt, noise, tau, name, round(q[1], 1), round(q[0], 1), round(q[2], 1),
                             round(float(np.mean((v > tau/1.5) & (v < tau*1.5))), 3),
                             round(float(np.mean((v <= 5.01) | (v >= 599))), 3)])
def auc(a, b):
    return float(np.mean((b[:, None] > a[None, :]) + 0.5*(b[:, None] == a[None, :])))
sep = [[dt, noise, name, round(auc(est[(dt, noise, 30, name)], est[(dt, noise, 60, name)]), 3)]
       for dt in DTS for noise in NOISES for name in ["naif, 1 nuit", "naif, 10 nuits", "modele, 1 nuit", "modele, 10 nuits"]]
