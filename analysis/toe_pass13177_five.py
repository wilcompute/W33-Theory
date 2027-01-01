"""Pass 13177 A: five places -> ten pairs -> ten components of the space-time metric.
 Places: four corners a_i of a tetrahedron at one time, and a hub.  Pairs: 6 edges d=(a_i-a_j, 0), 4 spokes (l a_i, 1).   inverse metric  G = sum z_e d d^T + eta sum s_i (l a_i,1)(l a_i,1)^T ,  eta=+1 (all alike) or -1 (spokes count with the other sign).
 exact (sympy): (1) the ten products are independent: every metric <-> ten rates.  (2) det G = c * weighted trees of the five places (125 trees).  (3) lapse, shift, space part in terms of rates.
 (4) second change of det = kinetic form of gravity in ANY number of dimensions d=2..5 (so it does not single out three).  (5) falling frame of a mass: which speed v can positive rates carry?"""
import json
from itertools import combinations, product
import sympy as sp
import numpy as np
a = [sp.Matrix(v) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]; l = sp.Symbol("l", positive=True); z = sp.symbols("z0:6", positive=True); s = sp.symbols("s0:4", positive=True); E = list(combinations(range(4), 2))
def G(eta, l=l): return sum((z[k] * (a[i] - a[j]).col_join(sp.Matrix([0])) * (a[i] - a[j]).col_join(sp.Matrix([0])).T for k, (i, j) in enumerate(E)), sp.zeros(4)) + eta * sum((s[i] * (l * a[i]).col_join(sp.Matrix([1])) * (l * a[i]).col_join(sp.Matrix([1])).T for i in range(4)), sp.zeros(4))
def trees(w, n):                                        # weighted number of trees = minor of the exchange table
    L = sp.zeros(n); 
    for (i, j), x in w.items(): L[i, i] += x; L[j, j] += x; L[i, j] -= x; L[j, i] -= x
    return sp.expand(L[:-1, :-1].det(method="berkowitz"))
res = {}; rr = np.random.default_rng(3); R = lambda: {x: sp.Rational(int(rr.integers(1, 30)), int(rr.integers(1, 12))) for x in z + s}      # exact fractions at 12 random points; degrees <= 4 in each rate
up = [(i, j) for i in range(4) for j in range(i, 4)]; g = G(1); J = sp.Matrix([[sp.diff(g[i, j], x) for x in z + s] for i, j in up]).subs(l, 1); res["rank"] = J.rank(); res["jacobian"] = int(J.det())
ONE = {x: 1 for x in z + s}; w = lambda v, e=1: {**{q: v[z[k]] for k, q in enumerate(E)}, **{(i, 4): e * v[s[i]] for i in range(4)}}; res["trees"] = int(trees(w(ONE), 5)); pts = [R() for _ in range(12)]
res["det_plus"] = sorted({str(G(1, 1).subs(v).det() / trees(w(v), 5)) for v in pts}); res["det_minus"] = sorted({str(G(-1, 1).subs(v).det() / trees(w(v, -1), 5)) for v in pts}); oks = []; okh = []
for v in pts:
    L_ = sp.Rational(7, 3); g = G(-1, L_).subs(v); S = sum(v[x] for x in s); N2 = -1 / g[3, 3]; sh = [g[i, 3] * N2 for i in range(3)]; m = [L_ * sum(v[s[k]] * a[k][i] for k in range(4)) / S for i in range(3)]; oks.append(N2 == 1 / S and all(x == -y for x, y in zip(sh, m))); ed = G(0).subs(v)
    okh.append(all(g[i, j] + sh[i] * sh[j] / N2 == ed[i, j] - L_ ** 2 * sum(v[s[k]] * a[k][i] * a[k][j] for k in range(4)) + S * m[i] * m[j] for i in range(3) for j in range(3)))
res["lapse_and_shift"] = all(oks); res["space_is_edges_minus_spread"] = all(okh)
# (4)
r = np.random.default_rng(0); dd = []
for d in range(2, 6):
    A = r.normal(size=(d, d)); A = A @ A.T + np.eye(d); X = r.normal(size=(d, d)); X = X + X.T; f = lambda t: np.linalg.det(A + t * X); e = 1e-4; D2 = (f(e) - 2 * f(0) + f(-e)) / e ** 2; K = np.linalg.solve(A, X) / 2; dd.append([d, float(-D2 / 4 / f(0)), float(np.trace(K @ K) - np.trace(K) ** 2)])
res["any_dimension"] = dd
print({k: v for k, v in res.items()})
# (5) space part = unit matrix, lapse 1, shift v along n: spokes: sum s=1, mean l a = v n ; edges = 1 + spread(spokes). least l such that all ten rates are >= 0
from scipy.optimize import linprog
an = np.array([[float(x) for x in v] for v in a]); D = np.array([an[i] - an[j] for i, j in E])
def least(v, n):                                        # smallest l: bisection on feasibility (linear in z, s for fixed l once the shift is fixed)
    n = np.array(n, float) / np.linalg.norm(n); ij = [(i, j) for i in range(3) for j in range(i, 3)]
    def ok(l):
        Aeq = np.zeros((10, 10)); b = np.zeros(10)
        for r_, (i, j) in enumerate(ij): Aeq[r_, :6] = D[:, i] * D[:, j]; Aeq[r_, 6:] = -l * l * an[:, i] * an[:, j]; b[r_] = (i == j) - v * v * n[i] * n[j]
        for i in range(3): Aeq[6 + i, 6:] = l * an[:, i]; b[6 + i] = v * n[i]
        Aeq[9, 6:] = 1; b[9] = 1; return linprog(np.zeros(10), A_eq=Aeq, b_eq=b, bounds=[(0, None)] * 10).status == 0
    L = np.linspace(.05, 12, 600); good = [x for x in L if ok(x)]; return (float(good[0]), float(good[-1]), len(good)) if good else None
rows = []
for v in (0, .5, .9, 1., 1.5, 2., 4.):
    for n in ((1, 1, 1), (-1, -1, -1), (1, 0, 0), (1, 1, 0)): rows.append(dict(v=v, n=n, l_range=least(v, n)))
for q in rows: print(q)
res["rates"] = rows; json.dump(res, open("../data/toe_pass13177_five.json", "w"), indent=1)
