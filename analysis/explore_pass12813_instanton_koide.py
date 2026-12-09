r"""Pass 12813c -- the Koide circulant from T^2/Z3 worldsheet instantons.

Three families sit at the three fixed points of a T^2/Z3 (hexagonal lattice, cell area sqrt3/2, unit spacing).  The
space-group selection rule allows a coupling of three twisted fields only at one fixed point or at three distinct ones.
A second-order (two-step) mass operator X with X_ii = Y_same and X_ij = Y_dist (i != j) gives masses m_k = |x_k|^2,
x_k the eigenvalues of the Hermitian circulant X = a 1 + b C + b* C^2 when Y_dist is complex.
Worldsheet instantons:  Y(T) = sum_{u in f + Lambda} exp(i pi T |u|^2)   (equilateral triangle area = cell/2 * |u|^2),
T = B + i t (B-field and area modulus in cell units).  Same point: f = 0; distinct points: f = (e1+e2)/3.
We solve |b|/a = |Y_dist/Y_same| and arg b for the measured circulant parameters of each charged sector and report the
(B, t) needed.  This turns the Koide phase into a value of the Kahler modulus; it does not predict it.
"""
import json, os
import numpy as np
from scipy.optimize import fsolve

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
e1 = np.array([1.0, 0.0]); e2 = np.array([0.5, np.sqrt(3) / 2])
N = 12
L = np.array([m * e1 + n * e2 for m in range(-N, N + 1) for n in range(-N, N + 1)])
f = (e1 + e2) / 3


def Y(T, shift):
    u2 = np.einsum("ij,ij->i", L + shift, L + shift)
    return np.sum(np.exp(1j * np.pi * T * u2))


def ratio(B, t):
    T = B + 1j * t
    return Y(T, f) / Y(T, np.zeros(2))


sectors = {"charged leptons": (0.500, 0.222225), "down quarks": (0.614, 0.104), "up quarks": (0.831, 0.052)}
out = {}
for name, (b2, phi) in sectors.items():
    target = np.sqrt(b2) * np.exp(1j * phi)
    def eq(x):
        r = ratio(x[0], x[1]); return [r.real - target.real, r.imag - target.imag]
    sol = fsolve(eq, [3 * phi / np.pi, 1.3])
    r = ratio(*sol)
    out[name] = dict(B=float(sol[0]), t=float(sol[1]), check_abs=float(abs(r)), check_arg=float(np.angle(r)),
                     leading_order_B=float(3 * phi / np.pi), leading_order_t=float(3 / np.pi * np.log(3 / np.sqrt(b2))))
    print(name, out[name])
out["B_ratios"] = [out[k]["B"] / out["charged leptons"]["B"] for k in sectors]
print("B ratios (l, d, u):", out["B_ratios"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12813_instanton_koide.json"), "w"), indent=1)
