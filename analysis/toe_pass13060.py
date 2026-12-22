"""Pass 13060.  (1) Is there a de Sitter window in the symmetric sector?  Along the paper's radial path (X = Y ~ rho^(5/2), U = V, F, W, Z ~ rho)
from a symmetric reference shape (X = Y = sqrt(X0 Y0), U = V = sqrt(U0 V0)), fit V rho^18 = A - B x + C x^2 (x = rho^-3) with the authors'
potential plus the mirror wall, and find g_eff with 1/4 < A C / B^2 < 49/192.  (Authors' code, scratch copy, not committed.)"""
import json, os, sys
import numpy as np
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); j = B.images(1800.0); lr = np.log(B.L_REF)
L0 = np.array([1682355.29, 8276.37, 185.307, 122.617, 1243.52, 93.2368, 196.492])
ref = np.array([np.sqrt(L0[0] * L0[1])] * 2 + [np.sqrt(L0[2] * L0[3])] * 2 + list(L0[4:]))
def V(rho, n1, geff):
    L = ref * np.array([rho ** 2.5] * 2 + [rho] * 5); x = np.r_[np.log(L) - lr, 0, 0, 0, 0]; B.N2 = n1
    t = B.tree(x, n1, geff).sum() + 2 * B.Q / L[6] / (3 * (L[1] * L[3]) ** 2) / B.D_REF; d, _ = B.casimir(x, j)
    return np.exp(-sum(x[:7])) * (t - d)
O = {}
for n1 in (2 / 3, 4 / 3):
    rows = []
    for geff in np.geomspace(1e3, 1e7, 41):
        rhos = np.linspace(0.85, 1.2, 9); y = np.array([V(r, n1, geff) * r ** 18 for r in rhos]); xs = rhos ** -3.0
        c = np.polyfit(xs, y, 2); A, Bc, C = c[2], -c[1], c[0]; ratio = A * C / Bc ** 2 if Bc > 0 else None
        rows.append(dict(geff=float(geff), A=A, B=Bc, C=C, ratio=ratio))
    O[str(n1)] = rows
    inwin = [r["geff"] for r in rows if r["ratio"] is not None and 0.25 < r["ratio"] < 49 / 192]
    signs = [(round(r["geff"]), None if r["ratio"] is None else round(r["ratio"], 3)) for r in rows[::8]]
    print(f"n1 = {n1:.3f}: AC/B^2 along g_eff (sampled):", signs, "; in window:", inwin)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13060.json"), "w"), indent=1, default=float)
B.N2 = 2 / 3
