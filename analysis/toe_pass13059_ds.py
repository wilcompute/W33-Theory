"""Pass 13059.  Which direction is unstable at the symmetric de Sitter saddles of Pass 13058?  Authors' potential (arXiv:2612.30255 supplement,
scratch copy) with the mirror wall flux, n1 = n2.  Analytic gradient (their value_gradient plus the exact derivative of the mirror term);
stationary points in the symmetric subspace by root solves; full 11x11 Hessian; each negative eigenvector split into its part even and odd
under the exchange (x <-> y, u <-> v, dx <-> s dy)."""
import json, os, sys, itertools
import numpy as np
from scipy.optimize import root
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = B.images(1800.0); lr = np.log(B.L_REF)
def vg(x, n1, geff):
    X, Y, U, V, F, W, Z = B.L_REF * np.exp(x[:7]); B.N2 = n1
    Tw = 2 * B.Q / Z / (3 * (Y * V) ** 2) / B.D_REF
    d, gd = B.casimir(x, j); inner = B.tree(x, n1, geff).sum() + Tw - d
    gi = B.tree_derivatives(x, n1, geff).sum(axis=0) - gd
    gi[1] -= 2 * Tw; gi[3] -= 2 * Tw; gi[6] -= Tw; gi[:7] -= inner
    r = np.exp(-sum(x[:7])); return r * inner, r * gi
def full(z, s): return np.r_[z[0] - lr[0], z[0] - lr[1], z[1] - lr[2], z[1] - lr[3], z[2] - lr[4], z[3] - lr[5], z[4] - lr[6], z[5], s * z[5], z[6], z[7]]
Pm = lambda s: np.array([[1 if (i, k) in {(0, 1), (1, 0), (2, 3), (3, 2), (4, 4), (5, 5), (6, 6), (9, 9), (10, 10)} else 0 for k in range(11)] for i in range(11)], float)
def exch(s):
    E = Pm(s); E[7, 8] = E[8, 7] = s; return E
out = []
for n1, geff in itertools.product((2 / 3, 4 / 3), (7998, 39998, 79966, 159998)):
    pts = []
    for lX, lU, lF, s in itertools.product(np.log([5e4, 1.5e5, 4e5]), np.log([120., 200.]), np.log([900., 1800.]), (1, -1)):
        z0 = np.r_[lX, lU, lF, np.log(93.), np.log(196.), 0., 0., 0.]
        J = lambda z: np.array([[*(np.r_[g[0] + g[1], g[2] + g[3], g[4], g[5], g[6], g[7] + s * g[8], g[9], g[10]])] for g in [vg(full(z, s), n1, geff)[1]]][0])
        try:
            sc = abs(vg(full(z0, s), n1, geff)[0]) + 1e-300
            r = root(lambda z: J(z) / sc, z0, tol=1e-12)
        except Exception: continue
        x = full(r.x, s); v, g = vg(x, n1, geff)
        if not (r.success and np.isfinite(v) and v > 0 and np.max(np.abs(g)) < 1e-8 * max(abs(v), 1e-300) * 1e6): continue
        if any(np.allclose(x, p["x"], atol=1e-6) for p in pts): continue
        h = 1e-6; H = np.array([(vg(x + h * e, n1, geff)[1] - vg(x - h * e, n1, geff)[1]) / (2 * h) for e in np.eye(11)]); H = (H + H.T) / 2
        w, Vv = np.linalg.eigh(H); E = exch(s); neg = []
        for k in np.where(w < 0)[0]:
            vec = Vv[:, k]; odd = np.linalg.norm((vec - E @ vec) / 2); even = np.linalg.norm((vec + E @ vec) / 2)
            big = np.argsort(-abs(vec))[:3]
            neg.append(dict(eig_rel=float(w[k] / v), odd=float(odd), even=float(even), main_components=[int(b) for b in big]))
        L = B.L_REF * np.exp(x[:7])
        pts.append(dict(x=x.tolist(), energy=float(v), X=float(L[0]), U=float(L[2]), F=float(L[4]), W=float(L[5]), Z=float(L[6]), n_negative=len(neg), negative_modes=neg))
    out.append(dict(n1=n1, geff=geff, points=[{k: p[k] for k in p if k != "x"} for p in pts]))
    print(f"n1=n2={n1:.3f} geff={geff}: {len(pts)} symmetric positive stationary points;",
          [(p["n_negative"], [(round(m["odd"], 2), m["main_components"]) for m in p["negative_modes"]]) for p in pts], flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13059_ds.json"), "w"), indent=1, default=float)
B.N2 = 2 / 3
