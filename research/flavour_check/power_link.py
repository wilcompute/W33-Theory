"""Pass 13097: up masses ~ S^-n, down matrix ~ (S + mu + i [a]x)^-1 at v' = 1e12 GeV, no running above v'.  n = 1: partner version (control);
n = 2: induced bidoublet with non-universal trilinears.  4 free numbers, 6 data (two down ratios, four CKM numbers), 5% extra error on each.
Control: the same fit to random down/CKM data."""
import json, itertools, math, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import independent as I
D = I.INP; lu = (math.log(D["u"][0] / D["c"][0]), math.log(D["u"][0] / D["t"][0])); TRUE = [I.CKM[k][0] for k in ("t12", "t23", "t13", "d")] + [math.log(D["s"][0] / D["d"][0]), math.log(D["b"][0] / D["s"][0])]
E = lambda T: [math.hypot(I.CKM[k][1] / I.CKM[k][0], .05) for k in ("t12", "t23", "t13")] + [math.hypot(I.CKM["d"][1], .05), math.hypot(D["s"][1] / D["s"][0], D["d"][1] / D["d"][0], .05), math.hypot(D["b"][1] / D["b"][0], D["s"][1] / D["s"][0], .05)]
def res(y, n, sg, T, e):
    S = np.array([1., sg[0] * math.exp(lu[0] / n), sg[1] * math.exp(lu[1] / n)]); M = np.diag(S) + y[0]**3 * np.eye(3) + 1j * I.cross(np.array(y[1:4])**3)
    w, U = np.linalg.eigh(M); o = np.argsort(-abs(w)); w, U = abs(w[o]) + 1e-300, U[:, o]; an = I.angles(U)
    return np.array([math.log(max(an[k], 1e-12) / T[k]) / e[k] for k in range(3)] + [math.remainder(an[3] - T[3], 2 * math.pi) / e[3], (math.log(w[0] / w[1]) - T[4]) / e[4], (math.log(w[1] / w[2]) - T[5]) / e[5]])
def one(q):
    n, seed, nst = q; r = np.random.default_rng(abs(seed)); T = TRUE
    if seed > 0: a, b = 10 ** r.uniform(-1.3, -.3), 10 ** r.uniform(-2, -1); T = [a, b, a * b * 10 ** r.uniform(-1, 0), r.uniform(-math.pi, math.pi), r.uniform(1.5, 5), r.uniform(1.5, 5)]
    e = E(T); best = (9e9, None)
    for sg in itertools.product((1, -1), (1, -1)):
        for _ in range(nst):
            y = np.cbrt(r.choice([-1, 1], 4) * 10 ** r.uniform([-5, -4, -3.5, -2], [-.3, 0, 0, .5]))
            try: b = least_squares(res, y, args=(n, sg, T, e), x_scale="jac", max_nfev=80)
            except Exception: continue
            if 2 * b.cost < best[0]: best = (2 * b.cost, dict(sg=sg, mu=float(b.x[0]**3), a=(b.x[1:]**3).tolist(), pulls=b.fun.tolist()))
    return n, seed, best
if __name__ == "__main__":
    J = [(n, 0, 25) for n in (.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4)] + [(n, s, 5) for n in (1, 2) for s in range(1, 41)]
    with Pool(10) as P: O = P.map(one, J, chunksize=1)
    out = dict(scan=[dict(n=n, chi2=b[0], **b[1]) for n, s, b in O if s == 0], random={})
    for o in out["scan"]: print("n = %.2f chi2 %.2f mu %.2e a %s pulls %s" % (o["n"], o["chi2"], o["mu"], np.round(o["a"], 4), np.round(o["pulls"], 1)))
    for n in (1, 2): c = [b[0] for m, s, b in O if s > 0 and m == n]; ref = next(o["chi2"] for o in out["scan"] if o["n"] == n); out["random"][str(n)] = dict(better=float(np.mean(np.array(c) <= ref)), below5=float(np.mean(np.array(c) < 5)), median=float(np.median(c))); print("random data, n =", n, out["random"][str(n)])
    json.dump(out, open("power_link.json", "w"), indent=1)
