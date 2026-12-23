"""Virtual people for the beta-cell compensation model.

Model: glucose, insulin and beta-cell functional mass (Topp et al. 2000, as used by
Karin et al. 2016, doi:10.15252/msb.20167216). The beta-cell mass is fixed for each
person: it has already adapted. Compensation is one number, k:
    k = 1  the pancreas makes exactly enough extra insulin (glucose cannot tell)
    k = 0  no extra insulin (glucose rises with resistance)
Every value marked ASSUMED is a choice made here, not a measurement.
"""
import numpy as np
import pandas as pd
from scipy.optimize import brentq

# Model constants (Karin et al. 2016, Table 2)
U0 = 1 / 30        # glucose production, mM/min
C = 1e-3           # glucose removal without insulin, 1/min
S_REF = 5e-4       # insulin sensitivity of the reference person
P = 0.03           # insulin made per beta-cell unit
ALPHA = 7.85       # mM
GAMMA = 0.3        # insulin removal, 1/min
G_REF = 5.0        # fasting glucose of the reference person, mM
MEALS = ((60, 0.11), (360, 0.13), (780, 0.12))   # start (min), size (mM/min). Illustration, as in the paper
MG_DL = 18.016     # 1 mM of glucose in mg/dL

# Spread between people. ASSUMED
SIGMA_SENSITIVITY = 0.5     # log scale
SIGMA_COMPENSATION = 0.2    # log scale: compensation is never exact
SIGMA_PRODUCTION = 0.1      # liver glucose production, log scale (not compensated by beta cells)
SIGMA_MEAL = 0.25           # meal size, log scale
SENSOR_BIAS = 0.05          # person-level error of the sensor mean, share
FASTING_NOISE = 0.05        # day-to-day change of fasting glucose, share
HBA1C_NOISE = 0.3           # HbA1c points not explained by mean glucose
INSULIN_NOISE = 0.2         # lab and day-to-day variation of fasting insulin, log scale
RESISTANT_SHARE = 1 / 3     # the least sensitive third counts as resistant


def _rho(g):
    return g**2 / (ALPHA**2 + g**2)


def _meal(t):
    """Glucose entering from food at time t (mM/min), one value per meal size."""
    return sum(a * ((t - t0) / 30) * np.exp(1 - (t - t0) / 30) for t0, a in MEALS if t > t0)


def reference_beta():
    """Beta-cell mass that gives the reference person a fasting glucose of G_REF."""
    return GAMMA * ((U0 / G_REF - C) / S_REF) / (P * _rho(G_REF))


def fasting_state(sensitivity, beta, production):
    """Steady glucose (mM) and insulin for each person, with no food."""
    glucose = np.array([
        brentq(lambda g: u - (C + s * P * b * _rho(g) / GAMMA) * g, 0.5, 80)
        for s, b, u in zip(sensitivity, beta, production)
    ])
    return glucose, P * beta * _rho(glucose) / GAMMA


def day_mean_glucose(sensitivity, beta, production, meal_size, dt=0.5):
    """Mean glucose (mM) over 24 h with three meals, for many people at once (Euler steps of dt min)."""
    glucose, insulin = fasting_state(sensitivity, beta, production)
    total = np.zeros_like(glucose)
    steps = int(1440 / dt)
    for step in range(steps):
        food = meal_size * _meal(step * dt)
        dg = production + food - (C + sensitivity * insulin) * glucose
        di = P * beta * _rho(glucose) - GAMMA * insulin
        glucose, insulin = glucose + dt * dg, insulin + dt * di
        total += glucose
    return total / steps


def virtual_people(n, k, seed, noise=1.0):
    """n people whose beta cells compensate their resistance by a share k (0 to 1).

    noise multiplies every spread except the spread of insulin sensitivity itself
    (1 = the values above, 2 = twice as much scatter between people and measurements).
    """
    rng = np.random.default_rng(seed)
    z = lambda sigma: np.exp(rng.normal(0, noise * sigma, n))
    sensitivity = S_REF * np.exp(rng.normal(0, SIGMA_SENSITIVITY, n))
    beta = reference_beta() * (S_REF / sensitivity) ** k * z(SIGMA_COMPENSATION)
    production = U0 * z(SIGMA_PRODUCTION)
    fasting, insulin = fasting_state(sensitivity, beta, production)
    mean_mm = day_mean_glucose(sensitivity, beta, production, z(SIGMA_MEAL))
    people = pd.DataFrame({
        "resistant": sensitivity < np.quantile(sensitivity, RESISTANT_SHARE),
        "sensor_mean": mean_mm * MG_DL * (1 + rng.normal(0, noise * SENSOR_BIAS, n)),
        "fasting_glucose": fasting * MG_DL * (1 + rng.normal(0, noise * FASTING_NOISE, n)),
        "insulin": insulin * z(INSULIN_NOISE),
    })
    # HbA1c from mean glucose (Nathan 2008: mean = 28.7 * HbA1c - 46.7), plus the part that glucose does not explain
    people["hba1c"] = (mean_mm * MG_DL + 46.7) / 28.7 + rng.normal(0, noise * HBA1C_NOISE, n)
    return people
