"""Pass 12995, part 4.  8D Einstein-Maxwell on M4 x CP2 with flux F = f J (f^2 = k, Ric = k g, k = 1).
 (a) zero modes; (b) full scalar spectrum (derivation in the note); (c) anomaly factorisation; (d) no neutral fermions on CP2; (e) bulk partner mass and locality; (f) sizes."""
import json, os
import numpy as np, sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
# (a) index for half-integer charge q: (q^2 - 1/4)/2; SU(3) rep Sym^{|q|-3/2}
out["index"] = {str(q): (q * q - .25) / 2 for q in (.5, 1.5, 2.5, 3.5, -2.5)}; print("(a) index(q):", out["index"])
# (b) scalars built from functions, eigenvalue lam = (2/3) p (p+2) k
def func(lam, k=1.):
    c = np.array([-3 / 8, lam / 8, -(k - lam / 2) / 2])       # f*sigma in terms of (phi, chi, omega)
    M = np.diag([lam + 2 * k / 3, lam + 2 * k, lam - 2 * k]) + np.outer([-4 * lam / 3, 4, -4], c)
    return np.linalg.eigvals(M[:2, :2] if abs(lam - 2 * k) < 1e-9 else M) if lam > 0 else np.array([2 * k / 3])
sp_ = {p: np.sort(func(2 * p * (p + 2) / 3).real).tolist() for p in range(0, 40)}; im = max(abs(func(2 * p * (p + 2) / 3).imag).max() for p in range(0, 40)); out["scalar_towers"] = {p: sp_[p] for p in range(6)}; out["min_m2"] = min(min(v) for v in sp_.values())
L = sp.symbols("L", positive=True); c = [-sp.Rational(3, 8), L / 8, -(1 - L / 2) / 2]; M = sp.diag(L + sp.Rational(2, 3), L + 2, L - 2) + sp.Matrix([-4 * L / 3, 4, -4]) * sp.Matrix([c]); print("(b) m^2/k lowest towers:", {p: np.round(sp_[p], 3).tolist() for p in range(4)}, "min", round(out["min_m2"], 4), "imag", im); print("    characteristic polynomial:", sp.factor(M.charpoly(sp.symbols("x")).as_expr())); print("    det", sp.factor(M.det()))
# transverse vector harmonics: m^2 = mu + k +- sqrt(2 mu k + k^2)
m = sp.symbols("m", positive=True); V = sp.Matrix([[sp.Rational(3, 2) * m + 2, m / 2 - 2], [-m / 2, m / 2]]); out["vector_eigs"] = [str(sp.simplify(e)) for e in V.eigenvals()]; print("    vector towers:", out["vector_eigs"], " product", sp.simplify(V.det()))
# check on S2 (known 6D result): functions phi, sigma only, n = 2
# (c) anomaly: 8D Weyl, F ~ (C, 2, 1)_q and F^c ~ (Cbar, 1, 2)_-q.  degree-5 part of  C(x) 2cosh(xL) + Cbar(x) 2cosh(xR), Cbar = C(-x)
t, q, a, b, d, p1, xL, xR = sp.symbols("t q a b d p1 xL xR"); w = [a, b, d, -a - b - d]
C = sum(sp.exp(t * (wi + q)) for wi in w); Cb = C.subs(t, -t); A = 1 - t ** 2 * p1 / 24
I10 = sp.expand(sp.series((C * 2 * sp.cosh(t * xL) + Cb * 2 * sp.cosh(t * xR)) * A, t, 0, 6).removeO().coeff(t, 5)); quo, rem = sp.div(sp.Poly(I10, xL), sp.Poly(xL ** 2 - xR ** 2, xL)); out["anomaly_remainder"] = str(sp.simplify(rem.as_expr())); out["anomaly_nonzero"] = bool(sp.simplify(I10) != 0); print("(c) I10 nonzero:", out["anomaly_nonzero"], "| remainder after dividing by (trF_L^2 - trF_R^2):", out["anomaly_remainder"], "| X6 =", sp.factor(quo.as_expr()))
# (d)
out["neutral_fermion_flux"] = "q = 0 is not half-integer: no neutral spinor on CP2 (not spin)"
# (f) heaviest partner against the compactification scale
J = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_joint.json")))["12"]; hv = .76 * 9e10 * max(abs(np.array(J["up"]))) / min(1., 1.); out["heaviest_partner_GeV"] = hv; print("(f) heaviest up partner ~ %.1e GeV (1/R must lie above; unification scale ~6e16)" % hv)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12995_eight.json"), "w"), indent=1, default=float)
