r"""Pass 12787 (1, 5): which left-right scalars break the code's U(1)_X, and a scan of LRSM quartic boundedness.
(1) For every component of Phi(2,2,0), Delta_L(3,1,2), Delta_R(1,3,2): X = T3_L + T3_R, the code's Z3 charge c = 2X mod 3, electric charge
Q = X + (B-L)/2.  A neutral component with X != 0 breaks U(1)_X when it condenses; its c says which phase the code's gauge field enters
(c != 0: charge condensation = Higgs phase in the D(Z3) dictionary; c = 0: Z3 survives).
(5) Random scan of the minimal LRSM quartic couplings (beta_i = 0): fraction bounded below (min V4/|x|^4 > 0 over random-start
minimisations), and how often simple necessary conditions (lambda_1 > 0, rho_1 > 0, rho_1 + rho_2 > 0, 2 rho_1 + rho_3 > 0) already
decide it.
usage: py -3 analysis/explore_pass12787_phases.py"""
import json, os, io, contextlib
import numpy as np
from fractions import Fraction as F
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}
comps = []
for t3l in (F(1, 2), F(-1, 2)):
    for t3r in (F(1, 2), F(-1, 2)): comps.append(("Phi", t3l, t3r, F(0)))
for t3l in (F(1), F(0), F(-1)): comps.append(("Delta_L", t3l, F(0), F(2)))
for t3r in (F(1), F(0), F(-1)): comps.append(("Delta_R", F(0), t3r, F(2)))
rows = []
for name, a, b, bl in comps:
    X = a + b; Q = X + bl / 2; c = int((2 * X) % 3)
    rows.append(dict(field=name, T3L=str(a), T3R=str(b), BmL=str(bl), X=str(X), Q=str(Q), Z3_charge=c,
                     breaks_U1X_if_condensed=bool(Q == 0 and X != 0)))
    print(f"{name:8s} T3L={str(a):>4s} T3R={str(b):>4s}: X={str(X):>4s} Q={str(Q):>4s} c={c}" + ("  <- neutral, X != 0: breaks U(1)_X (Higgs phase of the code)" if Q == 0 and X != 0 else ("  <- neutral, X = 0: U(1)_X unbroken" if Q == 0 else "")), flush=True)
out["scalar_charges"] = rows
# (5) scan
G = {"__file__": os.path.join(HERE, "explore_pass12786_checks.py"), "__name__": "c"}
src = open(os.path.join(HERE, "explore_pass12786_checks.py"), encoding="utf-8").read()
exec("import math, numpy as np\n" + "def V4" + src.split("def V4")[1].split("bench = dict")[0], G)
V4 = G["V4"]; rng = np.random.default_rng(12787); scan = []
for trial in range(150):
    c = dict(l1=rng.uniform(-0.1, 0.5), l2=rng.uniform(-0.2, 0.2), l3=rng.uniform(-0.5, 1.0), l4=rng.uniform(-0.2, 0.2),
             r1=rng.uniform(-0.1, 0.5), r2=rng.uniform(-0.3, 0.3), r3=rng.uniform(-0.5, 1.0), r4=rng.uniform(-0.2, 0.2),
             a1=rng.uniform(-0.3, 0.5), a3=rng.uniform(-0.5, 1.5))
    m = min(minimize(V4, rng.normal(size=20), args=(c,), method="Nelder-Mead", options=dict(maxiter=2500)).fun for _ in range(25))
    nec = c["l1"] > 0 and c["r1"] > 0 and c["r1"] + c["r2"] > 0 and 2 * c["r1"] + c["r3"] > 0
    scan.append(dict(couplings=c, min_V4=float(m), bounded=bool(m > 0), necessary_conditions=bool(nec)))
b = np.array([s["bounded"] for s in scan]); n = np.array([s["necessary_conditions"] for s in scan])
out["lrsm_scan"] = dict(n=len(scan), fraction_bounded=float(b.mean()), fraction_necessary=float(n.mean()),
                        bounded_given_necessary=float(b[n].mean()) if n.any() else None, bounded_without_necessary=int((b & ~n).sum()), rows=scan)
print(f"(5) LRSM scan: {b.mean():.2f} bounded; necessary conditions hold in {n.mean():.2f}; P(bounded | necessary) = {b[n].mean():.2f}; bounded but violating necessary: {(b & ~n).sum()}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12787_phases.json"), "w"), indent=1)
