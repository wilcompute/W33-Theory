"""Pass 13187 E: one E8 parent for everything we added?
 content of a force E8 in ten dimensions, seen on the circle: force 3 states, 5 spinless, 8 spin-1/2 states for each of 248.  248 = (78,1) + (1,8) + (27,3) + conj: so 4 sets of 27 with spin for EACH family label.
 (1) lowest turn of the circle if all of E8 is free: what group is left?  (2) the same with the contact cost of spinless E8 states at the two heights, fixed by E8 (ratio 1): which forces, which light matter?"""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
s2 = np.sqrt(2 / (F.ROOT[0] @ F.ROOT[0])); f3 = np.array([[1, 1], [-1, 1], [0, -2]]) / np.sqrt([2, 6]); M = np.array([np.r_[w, f] for w in F.W27 * s2 for f in f3]); E8 = np.array([np.r_[x, 0, 0] for x in F.ROOT * s2] + [np.r_[np.zeros(6), x - y] for x in f3 for y in f3 if abs(x - y).max() > 0] + [*M, *-M])
def V8(t): a = E8 @ t; k = F.KK[:, None]; return float((np.cos(k * a) / k ** 5.).sum() + 8 * (F.KK ** -5.).sum()), -(np.sin(k * a) / k ** 4.).sum(0) @ E8
def free(seed):
    r = np.random.default_rng(seed); o = min((minimize(V8, r.uniform(-9, 9, 8), jac=True, method="BFGS") for _ in range(25)), key=lambda x: x.fun); return dict(energy=o.fun, forces=int(8 + (abs(np.exp(1j * E8 @ o.x) - 1) < 1e-3).sum()), trace=float(np.cos(E8 @ o.x).sum() + 8))
I = 3 * F.I; J2 = 3 * F.Jx + 1; A1, A2 = E8[78:][I], E8[78:][J2]             # two heights: orthogonal E8 roots with family labels 0 and 1
CO = (7 / 9 * abs(E8 @ A1) + 2 / 9 * abs(E8 @ A2)) / 2                       # cost of a spinless E8 state at the point, in units of m: commutator law of toe_pass13187_ratio (ratio 1), |a.b|/2
def whole(z):                                                              # net: 8 spin-1/2 states - 3 force states - ns spinless (one plane, real) for all of E8; point cost for the spinless ones
    ns, m = z; co = (m * CO).round(12); sp = {}
    for x in np.unique(co):
        if x > 0: ff = np.linspace(0, 1, 401); c = np.exp(-2 * np.pi * F.P)[:, None]; Q = (1 - c * c) / (2 * (1 + c * c - 2 * c * np.cos(2 * np.pi * ff))); y = np.trapezoid(F.P[:, None] ** 3 * (np.log(1 + x * Q / F.P[:, None]) - np.log(1 + x / 2 / F.P[:, None])), F.P, axis=0) / 8 / np.pi ** 2; y[-1] = y[0]; sp[x] = F.CubicSpline(ff, y, bc_type="periodic")
    def W(t):
        v, g = V8(t); v, g = F.K * (5 - ns) * v, F.K * (5 - ns) * g
        for x, q in sp.items(): h = co == x; u = (E8[h] @ t / 2 / np.pi) % 1; v += ns / 2 * q(u).sum(); g = g + ns / 2 * q(u, 1) @ E8[h] / 2 / np.pi
        return v, g
    r = np.random.default_rng(4); R = [minimize(W, r.uniform(-9, 9, 8), jac=True, method="BFGS", options=dict(gtol=1e-9)) for _ in range(40)]; o = min(R, key=lambda q: q.fun); ph = E8 @ o.x / 2 / np.pi; d = abs(ph - np.round(ph)); un = d < 4e-3; hh = (abs(E8 @ A1) < 1e-9) & (abs(E8 @ A2) < 1e-9); e6 = np.arange(240) < 72; L = un[78:159].reshape(27, 3); tt = ((F.TI + F.TJ) > 0)
    return dict(spinless=ns, cost=m, forces_E8=int(8 + un.sum()), forces_E6=int(6 + (un & e6).sum()), E8_with_heights=int(6 + (un & hh).sum()), E6_with_heights=int(4 + (un & hh & e6).sum()), light_per_family=L.sum(0).tolist(), touched_per_family=[int((L[:, k] & tt).sum()) for k in range(3)], order3_off=float(abs(3 * ph - np.round(3 * ph)).max()), hits=sum(bool(q.fun < o.fun + 1e-9) for q in R))
if __name__ == "__main__":
    J = [(n, m) for n in (1, 2) for m in (0., .0046, .1, 1., 10.)]
    with ProcessPoolExecutor(6) as ex: A = ex.map(free, range(3)); B = ex.map(whole, J); o = dict(content=dict(roots=len(E8), sets_per_family=8 * 2 // 4, spin_half_states=8), heights_product=float(A1 @ A2), free=list(A), whole=list(B))
    [print(z) for k in ("free", "whole") for z in o[k]]; json.dump(o, open("../data/toe_pass13187_parent.json", "w"), indent=1)
