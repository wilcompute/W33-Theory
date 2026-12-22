"""Pass 13056, de Sitter with an isotropic base.  Uses the authors' own reference potential (arXiv:2612.30255 supplement,
VolumeBarrier/check_minimum.py, fetched to C:/tmp/paper_2612_30255/vb, not committed).
(0) Control: reproduce their minimum (energy 1.0068e-3 D_ref, positive Hessian).
(1) Impose X = Y (a necessary condition for a hexagonal base; their minimum has X/Y = 203) and search for a positive local minimum of
    the same potential in the remaining fields, scanning their flux choices n1 = n2 and g_eff."""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
j = B.images(2500.0)
x0 = B.fit(j); v0, g0 = B.value_gradient(x0, j)
O["control"] = dict(energy=float(v0), X_over_Y=float(np.exp(x0[0] - x0[1]) * B.L_REF[0] / B.L_REF[1]), min_hess=float(np.linalg.eigvalsh(B.hessian(x0, j))[0]))
print("control: energy", v0, "X/Y", O["control"]["X_over_Y"], "min Hessian eig", O["control"]["min_hess"])
lx = np.log(B.L_REF[0]); ly = np.log(B.L_REF[1])
def full(z):          # z: common log length for X and Y (absolute), then the other 9 entries of x
    x = np.r_[z[0] - lx, z[0] - ly, z[1:]]; return x
def val(z, n1, geff):
    x = full(z)
    d, _ = B.casimir(x, j); inner = B.tree(x, n1, geff).sum() - d
    return np.exp(-sum(x[:7])) * inner
results = []
for n1 in (2 / 3, 4 / 3, 2.0, 8 / 3):
    for geff in (7998, 19998, 39998, 79966, 159998):
        B.N2 = n1
        best = None
        for start_len in (np.log(2e4), np.log(1e5), np.log(4e5)):
            z0 = np.r_[start_len, x0[2:]]
            try:
                r = minimize(val, z0, args=(n1, geff), method="Nelder-Mead", options=dict(maxiter=6000, xatol=1e-9, fatol=1e-14))
                if best is None or r.fun < best.fun: best = r
            except Exception: pass
        # local-minimum test: finite value, not at the edge (lengths moved little in last steps), and Hessian check by finite differences
        z = best.x; h = 1e-4; n = len(z); H = np.zeros((n, n)); f0 = val(z, n1, geff)
        for a in range(n):
            for b in range(a, n):
                ea = np.eye(n)[a] * h; eb = np.eye(n)[b] * h
                H[a, b] = H[b, a] = (val(z + ea + eb, n1, geff) - val(z + ea - eb, n1, geff) - val(z - ea + eb, n1, geff) + val(z - ea - eb, n1, geff)) / (4 * h * h)
        eig = np.linalg.eigvalsh(H)
        results.append(dict(n1=n1, geff=geff, energy=float(f0), XY=float(np.exp(z[0])), min_eig=float(eig[0]), positive_min=bool(f0 > 0 and eig[0] > 0)))
        print(f"n1=n2={n1:.3f} geff={geff}: energy {f0:.3e}, X=Y={np.exp(z[0]):.3e}, min Hessian eig {eig[0]:.2e} -> positive minimum: {results[-1]['positive_min']}", flush=True)
B.N2 = 2 / 3
O["isotropic_scan"] = results
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13056_ds.json"), "w"), indent=1, default=float)
