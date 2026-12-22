"""Pass 13061: shape stabiliser at the symmetric de Sitter window.  Authors' potential (scratch copy) + mirror wall + a short-torus flux
term T_s = c_s Q^2 (1/(U W Z)^2 + 1/(V W Z)^2) / (4 D) (flux with one leg on u or v, equal quanta: the u-v analogue of the base triple).
Symmetric solves at g_eff = 5560-5600 for c_s in a geometric range; report bounded positive minima."""
import json, os, sys, itertools
import numpy as np
from scipy.optimize import root
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "toe_pass13059_ds.py")).read().split("out = []")[0]
ns = {"__file__": os.path.abspath(__file__)}; exec(src, ns); vg0, full, B = ns["vg"], ns["full"], ns["B"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def vg(x, n1, geff, cs):
    v, g = vg0(x, n1, geff); X, Y, U, V, F, W, Z = B.L_REF * np.exp(x[:7]); r = np.exp(-sum(x[:7]))
    tu = cs * B.Q ** 2 / (4 * (U * W * Z) ** 2) / B.D_REF; tv = cs * B.Q ** 2 / (4 * (V * W * Z) ** 2) / B.D_REF; T = tu + tv
    gt = np.zeros(11); gt[2] -= 2 * tu; gt[3] -= 2 * tv; gt[5] -= 2 * T; gt[6] -= 2 * T; gt[:7] -= T
    return v + r * T, g + r * gt
out = []
for geff, cs in itertools.product((5560., 5580., 5600.), np.geomspace(1e-2, 1e4, 7)):
    for rho, s in itertools.product((0.95, 1.05), (1, -1)):
        z0 = np.r_[np.log(1.18e5 * rho ** 2.5), np.log(150.7 * rho), np.log(1243.5 * rho), np.log(93.24 * rho), np.log(196.5 * rho), 0., 0., 0.]
        J = lambda z: (lambda g: np.r_[g[0] + g[1], g[2] + g[3], g[4], g[5], g[6], g[7] + s * g[8], g[9], g[10]])(vg(full(z, s), 2 / 3, geff, cs)[1])
        sc = abs(vg(full(z0, s), 2 / 3, geff, cs)[0])
        try: r = root(lambda z: J(z) / sc, z0, tol=1e-12)
        except Exception: continue
        x = full(r.x, s); v, g = vg(x, 2 / 3, geff, cs); L = B.L_REF * np.exp(x[:7])
        if not (r.success and L.max() < 1e10 and v > 1e-12): continue
        h = 1e-6; H = np.array([(vg(x + h * e, 2 / 3, geff, cs)[1] - vg(x - h * e, 2 / 3, geff, cs)[1]) / (2 * h) for e in np.eye(11)]); w = np.linalg.eigvalsh((H + H.T) / 2)
        out.append(dict(geff=geff, c_s=float(cs), energy=float(v), X=float(L[0]), n_neg=int((w < 0).sum())))
print("bounded positive stationary points:", len(out), "; minima:", [o for o in out if o["n_neg"] == 0][:3])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13061_ds.json"), "w"), indent=1)
