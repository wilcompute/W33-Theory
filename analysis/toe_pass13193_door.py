"""Pass 13193 B: (1) what if the partners only have the loop mass (k from mirror.py)?  (2) the mass that the symmetries allow is a three-form flux through circle x height plane (489).  flux acts on all 248 alike: matter on the circle gets it too, mass^2 = phase^2 + d^2.  vacuum (weights weakened for all spin 1/2) and count: does the door open?"""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13189_label as B
import toe_pass13191_full as A
lg = A.lg; C = A.C
def flux(z):
    d, tz = z; f0, t, x = tz["f"], np.array(tz["t"]), .4; pr = F.ROOT @ t / 2 / np.pi; p0 = abs(pr - np.round(pr)); un = p0 < .008; f, r = B.index(un & B.HH); q = [abs(p - np.round(p)) for p in (F.W27 @ t / 2 / np.pi + y for y in (x, -x, 0.))]; mvh = np.sqrt(A.g2 / 2 * (C.TO @ np.array([1., 2 / 7]))) * f0; k = un & ~B.HH; O = []
    for M in np.logspace(16.3, 17.7, 29):
        iR = M / p0[~un].min(); h = f0 * M; w, D, _ = A.count(t, x, M, h, max(d, 1e-9) * iR, h, 2, True)
        D2 = -16 / 3 * sum(((lg(np.minimum(np.hypot(y, d), .5)) - lg(y))[:, None] * f).sum(0) for y in q) - 8 / 3 * ((lg(np.minimum(np.hypot(p0[~un], d), .5)) - lg(p0[~un]))[:, None] * r[~un]).sum(0) - 8 / 3 * ((lg(np.hypot(mvh[k] * M / iR, d)) - lg(mvh[k] * M / iR))[:, None] * r[k]).sum(0)
        w = A.count(t, x, M, h, max(d, 1e-9) * iR, h) + D2 / 2 / np.pi; O.append(dict(d=d, f=f0, M=float(M), h=float(h), miss=float(np.ptp(w)), neutrino=float(A.neut(h, iR))))
    return O
if __name__ == "__main__":
    T = json.load(open("../data/toe_pass13191_full.json"))["turns"]; K = json.load(open("../data/toe_pass13193_mirror.json"))["size"]; o = dict(loop=[], flux=[])
    for z, k in zip(T, K):
        for M in np.logspace(16.3, 17.7, 29):
            for s in (.1, 1., 10.): iR = A.count(z["t"], .4, M, z["f"] * M, 1., 1e15, 2, True)[2]; mu = max(k["loop_number"]) * s * 3 * A.g2 / 16 / np.pi ** 2 * iR; w = A.count(z["t"], .4, M, z["f"] * M, mu, z["f"] * M); o["loop"].append(dict(f=z["f"], M=float(M), h=float(z["f"] * M), scale=s, mu=float(mu), miss=float(np.ptp(w)), neutrino=float(A.neut(z["f"] * M, iR))))
    for s in (.1, 1., 10.): q = [r for r in o["loop"] if r["scale"] == s]; b = min(q, key=lambda r: r["miss"]); n = [r for r in q if .025 < r["neutrino"] < .1]; c = min(n, key=lambda r: r["miss"]); print("loop x", s, "best", {k: "%.2g" % v for k, v in b.items()}, "| with neutrinos", {k: "%.2g" % v for k, v in c.items()})
    with ProcessPoolExecutor(4) as ex: o["flux"] = sum(ex.map(flux, [(d, z) for d in (.003, .006, .01, .02, .03, .05, .07) for z in T]), [])
    for d in sorted({r["d"] for r in o["flux"]}): q = [r for r in o["flux"] if r["d"] == d]; n = [r for r in q if .025 < r["neutrino"] < .1]; print("flux", d, "best %.2f" % min(r["miss"] for r in q), "with neutrinos %.2f" % min(r["miss"] for r in n))
    json.dump(o, open("../data/toe_pass13193_door.json", "w"), indent=1)
