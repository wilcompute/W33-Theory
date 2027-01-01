"""Pass 13190 B: no hand made rule at all.  E8 in ten dimensions; on the way around the circle the three other planes turn by r1, r2, r3 (only angles that a flat torus allows) and fermions may take a sign s.
 net spin states for walks of k rounds: n(k) = s^k 8 cos(pi r1 k) cos(pi r2 k) cos(pi r3 k) - 2 - 2 sum cos(2 pi ri k).  k = 1: 4 (1 - c1^2 - c2^2 - c3^2 + 2 c1 c2 c3) for s = 1: zero or negative with one or two turning planes, positive only with three.
 then the turn of E8 (8 angles) is minimised.  light spin-1/2 states: root phase + spin phase = 0.  light spinless states: root phase +- ri = 0 or unturned planes.
 two heights (orthogonal roots A1, A2; 30240 ordered pairs): contact on spinless states.  result wanted: 8 roots left = SU(3) x SU(2), light spin-1/2 quarks."""
import itertools, json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13187_parent as P
import toe_pass13188_turns as T8
E8 = P.E8; K = np.arange(1, 25); w5 = K ** -5.
def net(r, s): return s ** K * 8. * np.prod(np.cos(np.pi * np.outer(K, r)), 1) - 2 - 2 * np.cos(2 * np.pi * np.outer(K, r)).sum(1)
def spin(r, s): return np.array([(np.dot(e, r) / 2 + (0 if s > 0 else .5)) % 1 for e in itertools.product((1, -1), repeat=3)])   # eight states
def vac(z):
    r, s = z; n = net(r, s)
    def V(t): a = np.outer(K, E8 @ t); return float(((np.cos(a).sum(1) + 8) * n * w5).sum()), -((np.sin(a) * (n * w5 * K)[:, None]).sum(0)) @ E8
    g = np.random.default_rng(2); R = [minimize(V, g.uniform(-9, 9, 8), jac=True, method="BFGS", options=dict(gtol=1e-9)) for _ in range(40)]; o = min(R, key=lambda o: o.fun); p = E8 @ o.x / 2 / np.pi; f = lambda x: abs(x - np.round(x)) < 2e-3
    sp = spin(r, s); return dict(r=list(r), s=s, first=float(n[0]), energy=o.fun, trivial=V(np.zeros(8))[0], hits=sum(q.fun < o.fun + 1e-7 for q in R), forces=int(8 + f(p).sum()), light_half=int(sum(f(p + x).sum() for x in sp) + 8 * f(sp).sum()), light_zero=int(sum(f(p + e * x).sum() for x in r for e in (1, -1)) + 16 * sum(f(np.array(r)))), t=o.x.tolist())
if __name__ == "__main__":
    A = (0., 1 / 6, 1 / 4, 1 / 3, 1 / 2); J = [(r, s) for r in itertools.combinations_with_replacement(A, 3) for s in (1, -1)]; pos = [z for z in J if net(*z)[0] > 1e-9]; print(len(J), "cases, positive first step:", len(pos))
    with ProcessPoolExecutor(6) as ex: o = list(ex.map(vac, pos))
    for z in o: print(np.round(z["r"], 3), z["s"], "n1 %.2f" % z["first"], "forces", z["forces"], "half", z["light_half"], "zero", z["light_zero"], "hits", z["hits"])
    json.dump(dict(cases=len(J), one_plane_max=float(max(net(z[0], z[1])[0] for z in J if sum(x > 0 for x in z[0]) < 3)), vacua=o), open("../data/toe_pass13190_twist.json", "w"), indent=1)
