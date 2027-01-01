"""Pass 13191 D: ten dimensions = our four + circle + five.  CORRECTS 13190: five leftover directions hold only TWO planes, so at most two can turn (a third one would be a plane of our own space).  for two planes the first step number is -4 (cos pi r1 - cos pi r2)^2, never positive.
 folds that turn two planes (r1, r2, 0) and the family labels (a, b, -a-b) together; E8 in ten dimensions, no hand made rule.  E6 angles free (6).  state by state as toe_pass13190_twist.  wanted: light spin 1/2 quark nine and nothing else of matter, and no light mixed carriers."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13190_twist as T
K = T.K; w5 = T.w5; ok = lambda x: abs(x - np.round(x)) < 2e-3
def job(z):
    r, s, X = z; n = T.net(r, s) * w5; X = np.array(X); c = np.cos(2 * np.pi * np.outer(K, X)).sum(1); d = np.sin(2 * np.pi * np.outer(K, X)).sum(1)
    def V(t): a = np.outer(K, F.ROOT @ t); b = np.outer(K, F.W27 @ t); v = ((np.cos(a).sum(1) + 2 * (np.cos(b).sum(1) * c - np.sin(b).sum(1) * d)) * n).sum(); g = -(np.sin(a) * (n * K)[:, None]).sum(0) @ F.ROOT - 2 * ((np.sin(b) * (c * n * K)[:, None]).sum(0) + (np.cos(b) * (d * n * K)[:, None]).sum(0)) @ F.W27; return float(v), g
    g = np.random.default_rng(2); R = [minimize(V, g.uniform(-9, 9, 6), jac=True, method="BFGS", options=dict(gtol=1e-8)) for _ in range(10)]; o = min(R, key=lambda o: o.fun); p = (F.W27 @ o.x / 2 / np.pi)[:, None] + X; q = F.ROOT @ o.x / 2 / np.pi; sp = T.spin(r, s); L = np.array([ok(p + e) | 0 for e in sp]); return dict(r=list(r), s=s, labels=X.tolist(), first=float(T.net(r, s)[0]), turn=int(6 + ok(q).sum()), half=[int(v) for v in L.sum((0, 1))], carriers_mixed=int(ok(p).sum()), half_adjoint=int(sum(ok(q + e).sum() for e in sp)), distinct=[int(v) for v in L.any(0).sum(0)], hits=sum(y.fun < o.fun + 1e-6 for y in R), t=o.x.tolist())
if __name__ == "__main__":
    A = (0., 1 / 6, 1 / 4, 1 / 3, 1 / 2); P = [(*p, 0.) for p in [*itertools.combinations_with_replacement(A, 2), (1 / 5, 2 / 5), (1 / 10, 3 / 10), (1 / 8, 3 / 8), (1 / 12, 5 / 12)]]; P = [(r, s) for r in P for s in (1, -1)]; print("largest first step number", max(float(T.net(r, 1)[0]) for r, s in P), "with sign", max(float(T.net(r, -1)[0]) for r, s in P))
    Xs = [(a / 5, b / 5, -(a + b) / 5) for a, b in ((0, 0), (1, 4), (2, 3), (1, 1), (2, 2), (1, 2), (1, 3))] + [(a / 6, b / 6, -(a + b) / 6) for a, b in ((1, 5), (2, 4), (3, 3), (1, 1), (1, 2), (2, 2), (2, 3))] + [(1 / 4, 1 / 4, 1 / 2), (1 / 4, 3 / 4, 0), (1 / 4, 1 / 2, 1 / 4)]
    y = np.random.default_rng(0).normal(size=6); J = [(r, s, X) for r, s in P for X in Xs]; print(len(J))
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(job, J, chunksize=4))
    m = [z for z in O if sum(z["half"])]; print("with light spin 1/2 matter", len(m), "without mixed carriers", len([z for z in m if not z["carriers_mixed"]])); S = [z for z in m if sum(z["distinct"]) == 9 and not z["carriers_mixed"]]; print("one nine only", len(S), "turn sizes", sorted({z["turn"] for z in O})); W = [z for z in O if z["turn"] in (18, 20, 24)]; print("turn 18 to 24:", len(W), "with light matter", sum(sum(z["half"]) > 0 for z in W))
    for z in sorted(m, key=lambda z: (z["carriers_mixed"], sum(z["distinct"])))[:16]: print(np.round(z["r"], 2), z["s"], np.round(z["labels"], 2), "turn", z["turn"], "half", z["half"], z["distinct"], "mixed", z["carriers_mixed"], "adj", z["half_adjoint"], z["hits"])
    json.dump(O, open("../data/toe_pass13191_folds.json", "w"))
