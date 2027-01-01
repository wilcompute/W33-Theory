"""Pass 13189 G: complete alignment test for the E8 world.  without contact every symmetry image of a turn has the same energy; the contact chooses among them.  take the best turns without contact, build all images under the 51840 symmetries of E6, compute the contact energy of each, relax the ten best different ones."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13189_label as B
KK = F.KK[:, None]
def images(t):
    al = F.ROOT; S = [al[0]]; L2 = al[0] @ al[0]; h = np.random.default_rng(0).normal(size=6); P = al[al @ h > 0]; S = [p for p in P if not any(abs(p - a - b).max() < 1e-9 for i, a in enumerate(P) for b in P[:i])]; seen = {tuple(np.round(t, 6)): t}; new = [t]
    while new:
        N = np.array(new); new = []
        for s in S:
            for y in N - 2 * (N @ s)[:, None] / L2 * s:
                k = tuple(np.round(y, 6) + 0.)
                if k not in seen: seen[k] = y; new.append(y)
    return np.array(list(seen.values()))
def job(z):
    x, ms, ns = z; X = np.array([x, -x, 0.])
    def V0(t):
        r, f = F.ROOT @ t, F.W27 @ t; v = F.K * 5 * (np.cos(KK * r) / KK ** 5.).sum(); g = -F.K * 5 * (np.sin(KK * r) / KK ** 4.).sum(0) @ F.ROOT
        for a in X: h = f + 2 * np.pi * a; q = F.K * (16 - 2 * ns); v += q * (np.cos(KK * h) / KK ** 5.).sum(); g = g - q * (np.sin(KK * h) / KK ** 4.).sum(0) @ F.W27
        return v, g
    r = np.random.default_rng(11); R = [minimize(V0, r.uniform(-9, 9, 6), jac=True, method="BFGS", options=dict(gtol=1e-10)) for _ in range(40)]; b = min(o.fun for o in R); base = min(R, key=lambda o: o.fun).x; T = images(base); ph = (T @ F.W27.T / 2 / np.pi); out = []; second = sorted({round(o.fun, 9) for o in R})[:3]
    for m in ms:
        co = (m * B.CL).round(12); sp = {c: B.T8.spl(c) for c in np.unique(co) if c > 0}; e = np.zeros(len(T))
        for c, s in sp.items():
            for k, j in zip(*np.where(co == c)): e += ns * s((ph[:, k] + X[j]) % 1)
        def V(t):
            v, g = V0(t)
            for c, s in sp.items(): k, j = np.where(co == c); u = (F.W27[k] @ t / 2 / np.pi + X[j]) % 1; v += ns * s(u).sum(); g = g + ns * s(u, 1) @ F.W27[k] / 2 / np.pi
            return v, g
        od = np.argsort(e); S = []; last = -1
        for i in od:
            if e[i] > last + 1e-11: S.append(i); last = e[i]
            if len(S) == 10: break
        Q = [minimize(V, T[i], jac=True, method="BFGS", options=dict(gtol=1e-10)) for i in S]; C = []
        for o in sorted(Q, key=lambda o: o.fun)[:3]: t = o.x; un = (abs(np.exp(1j * F.ROOT @ t) - 1) < .05); p = (F.W27 @ t / 2 / np.pi)[:, None] + X; L = abs(p - np.round(p)) < .012; C.append(dict(energy=float(o.fun), forces=int(4 + (un & B.HH).sum()), turn=int(6 + un.sum()), light=L.sum(0).tolist(), touched=[int((L[:, j] & B.tt).sum()) for j in range(3)], t=t.tolist()))
        out.append(dict(x=x, ns=ns, cost=m, images=len(T), turns_without_contact=second, best=C))
    return out
if __name__ == "__main__":
    J = [(x, (.0018, .0045, .01), 1) for x in (.36, .37, .38, .39, .4, .41, .42, .43)]
    with ProcessPoolExecutor(5) as ex: o = sum(ex.map(job, J), [])
    for z in o: print("x %.2f m %.4f" % (z["x"], z["cost"]), z["images"], [("%.8f" % c["energy"], c["forces"], c["turn"], c["light"], c["touched"]) for c in z["best"]][:2])
    json.dump(o, open("../data/toe_pass13189_orbit.json", "w"), indent=1)
