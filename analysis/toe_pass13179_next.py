"""Pass 13179 E: the term after Einstein's.  log det(1-e^(t Laplace)) = -zeta(3)A0/t^2 - zeta(2)A1/t - (A2-zero modes) log(1/t) + const.  A2 = V/(16 pi^2 360) (5R^2 - 2Ric^2 + 2Riem^2).  check the slope in log t on closed spaces, then sizes for the full content, with partners (162 numbers, 159 two-part spinors, 78 carriers)."""
import json
import numpy as np
from scipy.special import zeta
import toe_pass13178_walk as W
G = {"S4": (12, 36, 24), "S2xS2": (4, 4, 8), "S3xS1": (6, 12, 12), "S2xS1xS1": (2, 2, 4), "CP2": (24, 144, 192)}; out = {}
def closed(P, t):
    n = np.arange(1, 200000); n = n[n * t < 45]; h = np.ones(len(n))
    for E, m in P: E, m = E[E * t < 45], m[:(E * t < 45).sum()]; h = h * np.array([(m * np.exp(-t * k * E)).sum() for k in n])
    return -((h - 1) / n).sum()
for nm, (R, r2, R4) in G.items():
    P, V, _ = W.SP[nm]; A0, A1 = V / 16 / np.pi ** 2, V * R / 96 / np.pi ** 2; A2 = V / 16 / np.pi ** 2 / 360 * (5 * R * R - 2 * r2 + 2 * R4); g = lambda t: closed(P, t) + zeta(3) * A0 / t ** 2 + zeta(2) * A1 / t; t = .004 if nm != "CP2" else .002; s = -(g(t) - g(2 * t)) / np.log(2); out[nm] = dict(slope=s, predicted=A2 - 1); print(nm, out[nm], flush=True)
ns, nf, nv = 162, 159, 78; cW = (ns + 3 * nf + 12 * nv) / 120; cR = ns / 72; MP = 1.2209e19; Mr = 2.4353e18
def size(mu): lg = 2 * np.log(MP / mu); return dict(alpha_W=.5 * cW * lg / 16 / np.pi ** 2, beta_R=.5 * cR * lg / 16 / np.pi ** 2)
lab = size(1.97e-16 / 5e-5); inf = size(1e14); hb = 1.9733e-16
res = dict(slopes=out, Weyl_number=cW, R2_number=cR, lab=dict(**lab, range_m=float(np.sqrt(4 * lab["alpha_W"]) / Mr * hb), range_R2_m=float(np.sqrt(12 * lab["beta_R"]) / Mr * hb), tested_m=5e-5), inflation=dict(**inf, needed_for_starobinsky=1 / 12 / (1.3e-5) ** 2, short_by=1 / 12 / (1.3e-5) ** 2 / inf["beta_R"]), hole_log=dict(full=(2 * ns - 26 * nv + 3.5 * nf) / 180, standard_model=(2 * 4 - 26 * 12 + 3.5 * 45) / 180, photon_only=-26 / 180)); print(json.dumps({k: v for k, v in res.items() if k != "slopes"}, indent=1)); json.dump(res, open("../data/toe_pass13179_next.json", "w"), indent=1, default=float)
