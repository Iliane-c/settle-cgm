import numpy as np
from scipy.integrate import solve_ivp

from settle import compensation as m


def day_mean(sensitivity, beta, production=m.U0, meal=1.0):
    one = lambda x: np.atleast_1d(np.asarray(x, float))
    return m.day_mean_glucose(one(sensitivity), one(beta), one(production), one(meal))


def test_exact_compensation_hides_resistance():
    b = m.reference_beta()
    sensitive, resistant = day_mean(m.S_REF, b), day_mean(m.S_REF / 3, 3 * b)
    assert abs(resistant / sensitive - 1) < 0.001


def test_without_compensation_glucose_rises():
    b = m.reference_beta()
    assert day_mean(m.S_REF / 3, b)[0] > 1.15 * day_mean(m.S_REF, b)[0]


def test_euler_matches_an_accurate_solver():
    b, s = m.reference_beta(), m.S_REF / 2
    g0, i0 = m.fasting_state(np.array([s]), np.array([b]), np.array([m.U0]))
    f = lambda t, y: [m.U0 + m._meal(t) - (m.C + s * y[1]) * y[0], m.P * b * m._rho(y[0]) - m.GAMMA * y[1]]
    sol = solve_ivp(f, (0, 1440), [g0[0], i0[0]], t_eval=np.arange(0, 1440, 0.5), rtol=1e-8, atol=1e-10)
    assert abs(day_mean(s, b)[0] / sol.y[0].mean() - 1) < 0.002
