"""Pass 13057, de Sitter with a symmetric wall.  The authors' potential (arXiv:2612.30255 supplement, check_minimum.py, scratch copy) has
wall magnetic energy 2Q/(3 Z (X U)^2) from F = 2 pi V_m dx ^ du only.  Add the mirror flux along dy ^ dv with equal strength,
2Q/(3 Z (Y V)^2), so that the base x <-> y (with u <-> v) exchange is a symmetry when n1 = n2.  Minimise all eleven fields freely (X, Y not
constrained) from several starts, scanning n1 = n2 and g_eff.  A positive minimum with X/Y ~ 1 would be the square-symmetric precursor of a
hexagonal vacuum.  The wall-bundle consistency (Chern-Simons periods) of the extra flux is not checked here."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
j = B.images(2500.0)
def val(x, n1, geff, sym=True):
    X, Y, U, V, F, W, Z = B.L_REF * np.exp(x[:7])
    t = B.tree(x, n1, geff).sum()
    if sym: t += 2 * B.Q / Z / (3 * (Y * V) ** 2) / B.D_REF
    d, _ = B.casimir(x, j)
    return np.exp(-sum(x[:7])) * (t - d)
x0 = B.fit(j)
O["control_asym"] = float(val(x0, B.N1, B.G_EFF, sym=False))
print("control (no extra wall term):", O["control_asym"])
lx, ly = np.log(B.L_REF[0]), np.log(B.L_REF[1])
res = []
for n1 in (2 / 3, 4 / 3, 2.0):
    for geff in (7998, 39998, 79966, 159998):
        B.N2 = n1; best = None
        for logXY in (np.log(1.2e5), np.log(1e6), np.log(3e4)):
            for logUV in (np.log(150.), np.log(400.)):
                xs = x0.copy(); xs[0] = logXY - lx; xs[1] = logXY - ly; xs[2] = logUV - np.log(B.L_REF[2]); xs[3] = logUV - np.log(B.L_REF[3])
                r = minimize(val, xs, args=(n1, geff), method="Nelder-Mead", options=dict(maxiter=20000, xatol=1e-10, fatol=1e-16))
                if best is None or r.fun < best.fun: best = r
        x = best.x; f0 = val(x, n1, geff); h = 1e-4; n = len(x); H = np.zeros((n, n))
        for a in range(n):
            for b in range(a, n):
                ea, eb = np.eye(n)[a] * h, np.eye(n)[b] * h
                H[a, b] = H[b, a] = (val(x + ea + eb, n1, geff) - val(x + ea - eb, n1, geff) - val(x - ea + eb, n1, geff) + val(x - ea - eb, n1, geff)) / (4 * h * h)
        eig = np.linalg.eigvalsh(H); L = B.L_REF * np.exp(x[:7])
        res.append(dict(n1=n1, geff=geff, energy=float(f0), X=float(L[0]), Y=float(L[1]), X_over_Y=float(L[0] / L[1]), min_eig=float(eig[0]),
                        positive_min=bool(f0 > 0 and eig[0] > 0 and L[0] < 1e12)))
        print(f"n1=n2={n1:.3f} geff={geff}: energy {f0:.3e}, X {L[0]:.2e}, Y {L[1]:.2e}, X/Y {L[0]/L[1]:.3f}, min eig {eig[0]:.2e} -> {res[-1]['positive_min']}", flush=True)
        O["symmetric_wall_scan"] = res; json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13057_ds.json"), "w"), indent=1, default=float)
B.N2 = 2 / 3
