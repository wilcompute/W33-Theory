"""Pass 13188 A: which point rule keeps our twelve forces with an E8 parent?  all 6560 order three turns of E8 (lattice mod 3) + random starts, all eight angles free.
 net winding states (spin 1/2 minus bosons) for each real member: c78 (E6), c8 (family), c27 (matter labels); ns spinless copies of (27,3) feel the contact cost m |a.b|/2 at the two heights (13187).
 rules: whole = all of E8 winds.  blocked = mixed carriers stopped at the point, n of the 4 spin 1/2 sets wind.  plain = family labels do not turn (no family force)."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13187_parent as P
E8 = P.E8; KK = F.KK[:, None]; tt = (F.TI + F.TJ) > 0; HH = (abs(E8 @ P.A1) < 1e-9) & (abs(E8 @ P.A2) < 1e-9); BLK = np.r_[np.zeros(72, int), np.ones(6, int), np.full(162, 2)]
def turns():
    r = np.random.default_rng(0); G = E8[r.integers(0, 240, (150000, 4))].sum(1); G = np.r_[E8, G]; ph = np.round(G @ E8.T).astype(int) % 3; u, i = np.unique(ph, axis=0, return_index=True); k = u.any(1); return G[i][k] * 2 * np.pi / 3, u[k]
def spl(x):
    f = np.linspace(0, 1, 401); c = np.exp(-2 * np.pi * F.P)[:, None]; Q = (1 - c * c) / (2 * (1 + c * c - 2 * c * np.cos(2 * np.pi * f))); y = np.trapezoid(F.P[:, None] ** 3 * (np.log(1 + x * Q / F.P[:, None]) - np.log(1 + x / 2 / F.P[:, None])), F.P, axis=0) / 8 / np.pi ** 2; y[-1] = y[0]; return F.CubicSpline(f, y, bc_type="periodic")
def job(z):
    name, c78, c8, c27, ns, m, plain = z; w = F.K * np.array([c78, c8, c27], float)[BLK]; co = np.where(BLK == 2, m * P.CO, 0).round(12); sp = {x: spl(x) for x in np.unique(co) if x > 0}; Pj = np.diag([1.] * 6 + [0., 0.]) if plain else np.eye(8)
    def W(t):
        a = E8 @ (Pj @ t); v = (w * np.cos(KK * a) / KK ** 5.).sum(); g = -((w * np.sin(KK * a) / KK ** 4.).sum(0)) @ E8
        for x, q in sp.items(): h = co == x; u = (a[h] / 2 / np.pi) % 1; v += ns * q(u).sum() / 2; g = g + ns * q(u, 1) @ E8[h] / 4 / np.pi
        return v, g @ Pj
    T, ph = turns(); e3 = np.zeros(len(T)); cs = np.array([[(np.cos(2 * np.pi * F.KK * j / 3) / F.KK ** 5.).sum() for j in range(3)]])[0]; e3 = (w * cs[ph]).sum(1)
    for x, q in sp.items(): h = co == x; e3 = e3 + ns / 2 * np.array([q(j / 3) for j in range(3)])[ph[:, h]].sum(1)
    if plain: k = (ph[:, 72:78] == 0).all(1); e3 = np.where(k, e3, 1e9)
    od = np.argsort(e3); S = []; last = None
    for i in od:
        if last is None or e3[i] > last + 1e-9: S.append(T[i]); last = e3[i]
        if len(S) == 6: break
    r = np.random.default_rng(4); R = [minimize(W, t, jac=True, method="BFGS", options=dict(gtol=1e-8)) for t in [*S, *r.uniform(-9, 9, (24, 8))]]; i = int(np.argmin([o.fun for o in R])); t = Pj @ R[i].x; d = (E8 @ t / 2 / np.pi); d = abs(d - np.round(d)); un = d < 8e-3; e6 = BLK == 0; L = un[78:159].reshape(27, 3)
    return dict(rule=name, set=[c78, c8, c27, ns, m], turn_forces_E6=int(6 + (un & e6).sum()), forces=int(4 + (un & HH & e6).sum()), light=L.sum(0).tolist(), touched=[int((L[:, k] & tt).sum()) for k in range(3)], order3=bool(i < 6), energy=float(R[i].fun), best_random=float(min(o.fun for o in R[6:])), number_of_turns=len(T), tie=int((e3 < e3.min() + 1e-9).sum()))
if __name__ == "__main__":
    J = [("whole", 5 - n, 5 - n, 5 - n, n, m, False) for n in (1, 2) for m in (.0046, .02)]
    for n in (1, 2, 3, 4):                                                # n sets of 27 wind for each label: 4 n spin states per 27 = 2 n per real member
        for ns in (1, 2): J += [("blocked", 5, 5, 2 * n - ns, ns, .0046, False), ("plain", 5, 0, 2 * n - ns, ns, .0046, True)]
    with ProcessPoolExecutor(6) as ex: o = list(ex.map(job, J))
    for z in o: print(z["rule"], z["set"], "E6", z["turn_forces_E6"], "forces", z["forces"], z["light"], z["touched"], "o3" if z["order3"] else "-", "%.3e" % (z["best_random"] - z["energy"]), z["tie"], z["number_of_turns"])
    json.dump(o, open("../data/toe_pass13188_turns.json", "w"), indent=1)
