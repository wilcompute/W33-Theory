"""Pass 13002, part 3.  Which measurement pulls alpha to 84 degrees?  Isospin analysis (Gronau-London) of rho rho and pi pi.  rho rho inputs: PDG 2026 CKM review text; pi pi S, C, C00 from the same text, pi pi branching fractions 5.37(20), 5.31(26), 1.55(17) x 1e-6 recalled from PDG tables (marked), lifetime ratio 1.076."""
import json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = {"rhorho": dict(B=[(28.0, 1.7), (24.0, 1.9), (.95, .15)], S=(-.18, .11), C=(-.01, .08), S0=(.3, .7), C0=(.2, .9)), "pipi": dict(B=[(5.37, .20), (5.31, .26), (1.55, .17)], S=(-.666, .029), C=(-.311, .030), C0=(-.23, .18))}
def r(p, al, d):
    a, ab, a0, f, fb = p; A, Ab = a * np.exp(1j * f), ab * np.exp(1j * fb); Z, Zb = a0 - A / 2 ** .5, a0 - Ab / 2 ** .5; e = np.exp(2j * al)
    def cs(x, y): n = abs(x) ** 2 + abs(y) ** 2; return (abs(x) ** 2 - abs(y) ** 2) / n, 2 * (e * y * np.conj(x)).imag / n
    C, S = cs(A, Ab); C0, S0 = cs(Z, Zb); o = [((abs(A) ** 2 + abs(Ab) ** 2) / 2 - d["B"][0][0]) / d["B"][0][1], (a0 ** 2 * 1.076 - d["B"][1][0]) / d["B"][1][1], ((abs(Z) ** 2 + abs(Zb) ** 2) / 2 - d["B"][2][0]) / d["B"][2][1], (S - d["S"][0]) / d["S"][1], (C - d["C"][0]) / d["C"][1], (C0 - d["C0"][0]) / d["C0"][1]]
    return np.array(o + ([(S0 - d["S0"][0]) / d["S0"][1]] if "S0" in d else []))
G = np.arange(60, 125, 1.); rg = np.random.default_rng(0); out = {}
for n, d in R.items():
    c = []
    for al in np.radians(G): s = [math.sqrt(b[0]) for b in d["B"]]; c.append(min(2 * least_squares(r, [s[0], s[0], s[1], *rg.uniform(-1.5, 1.5, 2)], args=(al, d)).cost for _ in range(14)))
    c = np.array(c); out[n] = dict(grid=G.tolist(), chi2=c.tolist()); ok = G[c - c.min() < 1]; print(n, "best", G[c.argmin()], "min chi2", round(c.min(), 2), "| Delta chi2 at 84:", round(float(np.interp(84, G, c) - c.min()), 2), " 91.8:", round(float(np.interp(91.8, G, c) - c.min()), 2), " 93.2:", round(float(np.interp(93.2, G, c) - c.min()), 2), " 94.8:", round(float(np.interp(94.8, G, c) - c.min()), 2), "| 1 sigma set", ok.min(), ok.max(), len(ok))
s = np.array(out["rhorho"]["chi2"]) + np.array(out["pipi"]["chi2"]); out["sum"] = s.tolist(); print("rho rho + pi pi: best", G[s.argmin()], {a: round(float(np.interp(a, G, s) - s.min()), 2) for a in (84, 91.8, 93.2, 94.8)})
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13002_alpha.json"), "w"), indent=1)
