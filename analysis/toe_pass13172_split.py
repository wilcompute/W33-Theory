"""Pass 13172 C: why 3+2?  Places get heights a_i (sum 0, sum of squares 1); masses |a_i| for places, |a_i+a_j| for ways, |a_i-a_j| for the force carriers.
 Energy of the sea in 3+1 dimensions (cut-off): f(m)=int k^2 sqrt(k^2+m^2); fermions -2 f, carriers +3/2 f (both signs of difference counted), partners (square energy) cancel.
 Which splitting has lowest energy at every size of the heights?"""
import json
import numpy as np
from scipy.optimize import minimize
from itertools import combinations
k = np.linspace(0, 1, 2001); P = list(combinations(range(5), 2)); W = {"5": None, "4+1": [1, 1, 1, 1, -4], "3+2": [2, 2, 2, -3, -3], "3+1+1": None}
def f(m): return np.trapezoid(k ** 2 * (np.sqrt(k ** 2 + m ** 2) - k), k)
def en(a, s, kind):
    e = 0
    if "f" in kind: e -= 2 * (sum(f(abs(x) * s) for x in a) + sum(f(abs(a[i] + a[j]) * s) for i, j in P))
    if "g" in kind: e += 3 * sum(f(abs(a[i] - a[j]) * s) for i, j in P)
    return e
def norm(x): x = np.array(x, float); x -= x.mean(); return x / np.sqrt((x ** 2).sum())
r = np.random.default_rng(0); out = []
for kind in ("f", "g", "fg"):
    for s in (.1, .3, 1., 2.):
        best = None
        for t in range(12):
            q = minimize(lambda x: en(norm(x), s, kind) * 1e3, r.normal(size=5), method="Nelder-Mead", options=dict(maxiter=500, xatol=1e-5, fatol=1e-9)); a = np.sort(norm(q.x))
            if best is None or q.fun < best[0]: best = (q.fun, a)
        a = best[1]; g = [1]
        for d in np.diff(a): g = g + [1] if d > .04 else g[:-1] + [g[-1] + 1]
        out.append(dict(sea={"f": "matter", "g": "carriers", "fg": "both"}[kind], size=s, best=[round(float(x), 3) for x in a], groups=sorted(g, reverse=True), e41=en(norm(W["4+1"]), s, kind) * 1e3, e32=en(norm(W["3+2"]), s, kind) * 1e3)); print(out[-1])
json.dump(out, open("../data/toe_pass13172_split.json", "w"), indent=1)
