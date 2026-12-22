"""Pass 13058, symmetric de Sitter search.  In the authors' potential (arXiv:2612.30255 supplement, check_minimum.py, scratch copy) with the
mirror wall flux 2Q/(3 Z (Y V)^2) added and n1 = n2, the exchange (x <-> y, u <-> v) is a symmetry.  Search stationary points in the
symmetric subspace X = Y, U = V, dx = s dy (s = +1 or -1) with a root solver from a grid of starts, then test the full 11 x 11 Hessian.
Scan n1 = n2 and g_eff."""
import json, os, sys, itertools
import numpy as np
from scipy.optimize import root
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = B.images(1800.0); lr = np.log(B.L_REF)   # reduced cutoff for speed (shortest windings dominate)
def val(x, n1, geff):
    X, Y, U, V, F, W, Z = B.L_REF * np.exp(x[:7]); B.N2 = n1
    t = B.tree(x, n1, geff).sum() + 2 * B.Q / Z / (3 * (Y * V) ** 2) / B.D_REF
    d, _ = B.casimir(x, j); return np.exp(-sum(x[:7])) * (t - d)
def full(z, sgn):   # z = (logX, logU, logF, logW, logZ, d, dw, beta) absolute logs
    return np.r_[z[0] - lr[0], z[0] - lr[1], z[1] - lr[2], z[1] - lr[3], z[2] - lr[4], z[3] - lr[5], z[4] - lr[6], z[5], sgn * z[5], z[6], z[7]]
def g_full(x, n1, geff, h=1e-6):
    return np.array([(val(x + h * e, n1, geff) - val(x - h * e, n1, geff)) / (2 * h) for e in np.eye(11)])
def g_red(z, sgn, n1, geff, h=1e-6):
    return np.array([(val(full(z + h * e, sgn), n1, geff) - val(full(z - h * e, sgn), n1, geff)) / (2 * h) for e in np.eye(8)])
out = []
for n1, geff in itertools.product((2 / 3, 4 / 3), (7998, 39998, 79966, 159998)):
    found = []
    for lX, lU, lF in itertools.product(np.log([5e4, 3e5]), np.log([120., 200.]), np.log([900., 1800.])):
        for sgn in (1, -1):
            z0 = np.r_[lX, lU, lF, np.log(93.), np.log(196.), 0., 0., 0.]
            try:
                scale = abs(val(full(z0, sgn), n1, geff)) + 1e-300
                r = root(lambda z: g_red(z, sgn, n1, geff) / scale, z0, tol=1e-10)
            except Exception: continue
            if not r.success: continue
            x = full(r.x, sgn); v = val(x, n1, geff)
            if not np.isfinite(v) or v <= 0: continue
            h = 1e-5; H = np.array([(g_full(x + h * e, n1, geff) - g_full(x - h * e, n1, geff)) / (2 * h) for e in np.eye(11)]); eig = np.linalg.eigvalsh((H + H.T) / 2)
            L = B.L_REF * np.exp(x[:7])
            found.append(dict(energy=float(v), X=float(L[0]), U=float(L[2]), F=float(L[4]), min_eig_rel=float(eig[0] / abs(v)), sign=sgn, minimum=bool(eig[0] > 0)))
    mins = [f for f in found if f["minimum"]]
    out.append(dict(n1=n1, geff=geff, stationary_positive=len(found), minima=mins[:3]))
    print(f"n1=n2={n1:.3f} geff={geff}: positive stationary points {len(found)}, of which minima {len(mins)}", mins[:1], flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13058_ds.json"), "w"), indent=1, default=float)
B.N2 = 2 / 3
