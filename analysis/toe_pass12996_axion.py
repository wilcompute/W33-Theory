"""Pass 12996, parts 2-5.  Axion of the Green-Schwarz two-form on CP2; sign of delta; flux vacua; proton decay.
 Content: Q (3c,2,1) charge +1, Q^c charge -1, L charge e = +1 (family triplet) or -1 (antitriplet), L^c charge -e; flux 5/2 per unit charge.  8D anomaly = X4 X6, X4 = trF_L^2 - trF_R^2."""
import json, math, os
import numpy as np, sympy as sp
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
t, X, a, b, F, p1, xL, xR = sp.symbols("t X a b F p1 xL xR"); w = [a, b, -a - b]
def X6(e):
    C = sum(sp.exp(t * (wi + sp.Rational(1, 6) * F + X)) for wi in w) + sp.exp(t * (-sp.Rational(1, 2) * F + e * X)); A = 1 - t ** 2 * p1 / 24
    I = sp.expand(sp.series((C * 2 * sp.cosh(t * xL) + C.subs(t, -t) * 2 * sp.cosh(t * xR)) * A, t, 0, 6).removeO().coeff(t, 5)); q, r = sp.div(sp.Poly(I, xL), sp.Poly(xL ** 2 - xR ** 2, xL)); assert sp.simplify(r.as_expr()) == 0; return sp.expand(q.as_expr())
for e in (1, -1):
    P = X6(e); lin = sp.expand(P.coeff(X, 1)); col = lin.subs({F: 0, xL: 0, xR: 0, p1: 0}); tr = sp.expand(a ** 2 + b ** 2 + (a + b) ** 2); c3 = sp.simplify(col / tr); em = sp.expand(lin.subs({a: 0, b: 0, p1: 0, xL: F / 2, xR: F / 2})).coeff(F, 2)
    # one colour-triplet Dirac fermion of charge Q: (1/2) tr_3 F_c^2 + (3/2) Q^2 F^2  <->  E/N = 6 Q^2, so E/N = 2 em / c3
    EN = sp.nsimplify(2 * em / c3); cub = P.coeff(X, 3).subs({a: 0, b: 0, F: 0, xL: 0, xR: 0}); grav = lin.coeff(p1, 1).subs({a: 0, b: 0, F: 0})
    st = sp.simplify(3 * cub * sp.Rational(5, 2) ** 2 + grav * 3)   # B ^ F_X with two background fluxes (J^2 = 1) and p1(CP2) = 3
    out[f"lepton_{'triplet' if e == 1 else 'antitriplet'}"] = dict(E_over_N=str(EN), colour=str(c3), stueckelberg=str(st)); print(f"lepton charge {e:+d}: colour coefficient {c3}, E/N = {EN}, B^F_X coefficient {st}, X6 = {sp.factor(lin)} * X + ...")
# axion numbers
MPl = 2.435e18; chi = 0.0755 ** 4
for Rinv in (1.2e16, 6e16):
    S = math.log(Rinv ** 4 / (1e-10 * chi)); f = MPl / S; ma = 5.70e-6 * 1e12 / f; th = math.sqrt(.12 / .12) * 4.7e-3 * (f / 1e16) ** (-1.165 / 2); H = .9e7 * (f / 1e11) ** .408; r = (H / 7.9e13) ** 2 * .1 ; g = lambda EN: 1 / 137.04 / (2 * math.pi * f) * abs(EN - 1.92)
    row = dict(Rinv=Rinv, S_min=S, f_max=f, m_min_neV=ma * 1e9, freq_kHz=ma / 4.1357e-15 / 1e3, theta_i=th, H_inf_max=H, r_max=r, g_E0=g(0), g_E43=g(4 / 3)); out[f"axion_{Rinv:.1e}"] = row; print({k: f"{v:.3g}" for k, v in row.items()})
# flux vacua: V(y) = y^2 (L - A y + B n^2 y^2), y = 1/r^2; n = 5 is Minkowski: A^2 = 4 L B 25.  A = 1, B = 1
L = 1 / 100.; rows = []
for n in (1, 3, 5, 7, 9):
    d = 9 - 32 * L * n * n
    if d < 0: rows.append((n, (n * n - 1) // 8, None, None)); continue
    y = (3 + math.sqrt(d)) / (8 * n * n); V = y * y * (L - y + n * n * y * y); rows.append((n, (n * n - 1) // 8, y ** -.5, V))
out["flux_vacua"] = rows; print("flux n, families, radius, V:", [(n, f, None if r is None else round(r, 2), None if v is None else round(v, 6)) for n, f, r, v in rows]); out["n2_bound"] = 9 / 8 * 25; print("a vacuum needs n^2 <=", out["n2_bound"], "when n = 5 is nearly flat")
# proton: tau = 1e35 yr (M/1e16)^4 (1/25/alpha)^2 for gauge exchange, amplitude g^2/(2M^2); contact term c/M^2
for M in (1.2e16, 6e16): tau = 1e35 * (M / 1e16) ** 4 * (4 * math.pi / 25 / 2) ** 2; out[f"proton_{M:.1e}"] = tau; print(f"contact operator c = 1 at M = {M:.1e} GeV: tau(p -> e+ pi0) ~ {tau:.1e} yr (Super-K > 2.4e34)")
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12996_axion.json"), "w"), indent=1, default=str)
