"""Glucose, insulin and beta-cell compensation (model of Karin et al. 2016, Mol Syst Biol).
Model simulation only, no participant data. Meal inputs are illustrative.
Usage: python compensation_model.py --out docs/en/figures
"""
import argparse, os
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

U0, C, S0, P, ALPHA, GAMMA, G0 = 1/30, 1e-3, 5e-4, 0.03, 7.85, 0.3, 5.0

def rho(g):
    return g**2 / (ALPHA**2 + g**2)

def meal(t):
    return sum(a*((t-t0)/30)*np.exp(1-(t-t0)/30) if t > t0 else 0
               for t0, a in ((60, 0.11), (360, 0.13), (720, 0.12)))

def run(s, beta):
    g0 = brentq(lambda g: U0 - (C + s*P*beta*rho(g)/GAMMA)*g, 0.5, 60)
    y0 = [g0, P*beta*rho(g0)/GAMMA]
    f = lambda t, y: [U0 + meal(t) - (C + s*y[1])*y[0], P*beta*rho(y[0]) - GAMMA*y[1]]
    sol = solve_ivp(f, (0, 1080), y0, max_step=2, rtol=1e-8, atol=1e-10,
                    t_eval=np.arange(0, 1081, 2))
    return sol.t/60, sol.y[0], sol.y[1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=".")
    out = ap.parse_args().out
    os.makedirs(out, exist_ok=True)
    beta0 = GAMMA*((U0/G0 - C)/S0)/(P*rho(G0))
    k = 3.0
    cases = [("Sensitive", S0, beta0, "#222222", "-", 3.2),
             ("Resistant, fully compensated", S0/k, beta0*k, "#1f77b4", (0, (2, 3)), 2.0),
             ("Resistant, partly compensated", S0/k, beta0*k**0.6, "#d95f02", "-", 1.6)]
    fig, ax = plt.subplots(2, 1, figsize=(7.2, 5.0), sharex=True)
    for name, s, beta, color, style, width in cases:
        t, g, i = run(s, beta)
        print(f"{name}: fasting G {g[0]:.2f} mM, peak G {g.max():.2f} mM, fasting I {i[0]:.1f}")
        ax[0].plot(t, g, color=color, ls=style, lw=width, label=name)
        ax[1].plot(t, i, color=color, lw=1.8)
    ax[0].set(ylabel="Glucose (mM)", ylim=(4, 13))
    ax[1].set(ylabel="Insulin (uU/mL)", xlabel="Time (h)")
    ax[0].set_title("Full compensation hides insulin resistance from glucose", loc="left")
    ax[1].set_title("Insulin still shows it", loc="left")
    ax[0].legend(ncol=3, loc="upper left", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "compensation_model.png"), dpi=300)

if __name__ == "__main__":
    main()
