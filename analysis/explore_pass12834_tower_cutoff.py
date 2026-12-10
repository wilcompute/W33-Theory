r"""Pass 12834c -- which cutoff makes the first massive heterotic level supply the induced-G shortfall?
Proper-time cutoff: a field of mass m contributes f(x) = exp(-x) - x E1(x), x = m^2/Lambda^2, times a massless field.
First massive level m = 2 M_s (m^2 = 4/alpha', M_s = 1/sqrt(alpha') = 10^17.43 GeV as in the paper), 10D degeneracy
18,883,584, orbifold projection fraction nu (1, 1/3, 1/9).  Solve N nu f(x) = 35,983 (pass 12832 shortfall).
"""
import json, os
import numpy as np
from scipy.special import exp1
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
f = lambda x: np.exp(-x) - x * exp1(x)
short = 35983.3; Ndeg = 18883584; Ms = 10 ** 17.43
rows = {}
for nu in (1.0, 1 / 3, 1 / 9):
    target = short / (Ndeg * nu)
    x = brentq(lambda x: f(x) - target, 1e-3, 50)
    Lam = 2 * Ms / np.sqrt(x)
    rows[f"nu={nu:.3f}"] = dict(required_f=target, x=x, Lambda_over_Ms=float(Lam / Ms), Lambda_GeV=float(Lam))
res = dict(rows=rows, link_inverse_a_GeV=1.9e17, lattice_induced_inverse_a_GeV=2.435e18 / 3.7, Ms_GeV=Ms)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12834_tower_cutoff.json"), "w"), indent=1)

# ---- include higher massive levels: left Z_L coefficients x right superstring degeneracies
Nn = 7
sigma3 = lambda n: sum(d ** 3 for d in range(1, n + 1) if n % d == 0)
E4 = [1] + [240 * sigma3(n) for n in range(1, Nn)]
def mul(a, b): return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(Nn)]
def prod_pow(sign, power):              # prod (1 - sign q^n)^(-power) for sign=+1 ; (1 + q^n)^power for sign=-1
    out = [1] + [0] * (Nn - 1)
    for n in range(1, Nn):
        for _ in range(power):
            new = out[:]
            if sign == 1:
                for k in range(n, Nn): new[k] += new[k - n]
            else:
                for k in range(Nn - 1, n - 1, -1): new[k] += out[k - n] if False else 0
                new = out[:]
                for k in range(Nn - 1, n - 1, -1): new[k] = out[k] + out[k - n]
            out = new
    return out
ZL = mul(mul(E4, E4), prod_pow(1, 24))
right = [16 * c for c in mul(prod_pow(-1, 8), prod_pow(1, 8))]
deg = {n: ZL[n + 1] * right[n] for n in range(0, 5)}
res["level_degeneracies_10D"] = deg
res["right_moving_degeneracies"] = right[:5]
def total(Lam, nu, nmax):
    return sum(deg[n] * nu * f(4 * n * Ms ** 2 / Lam ** 2) for n in range(1, nmax + 1))
conv = {}
for nmax in (1, 2, 3, 4):
    L = brentq(lambda L: total(L, 1 / 3, nmax) - short, 0.3 * Ms, 3 * Ms)
    conv[str(nmax)] = float(L / Ms)
res["Lambda_over_Ms_vs_levels_nu_1_3"] = conv
print({"degeneracies": deg, "right": right[:5], "Lambda/Ms vs levels": conv})
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12834_tower_cutoff.json"), "w"), indent=1)
