"""Pass 13190 A: does the family turn settle by itself?  one E8 on the circle; three point rules for the mixed carriers (27,3):
 stopped (13189): net matter per label 16 - 2 ns; phased: nothing stopped, all E8 states only pick up the family phase: 16 - 6 - 2 ns.
 profile of the lowest energy against x for phases (x,-x,0), with the family carriers (net c8: 5 if all wind, 8 if the family force is stopped, 0 if the turn is fixed).  then both family angles free.
 complete alignment test (all Weyl images) for the phased rule."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13189_label as B
import toe_pass13189_orbit as O
KK = F.KK[:, None]; w5 = F.KK ** -5.
def V0(t, X, q):
    r, f = F.ROOT @ t, F.W27 @ t; v = F.K * 5 * ((np.cos(KK * r) / KK ** 5.).sum() + 6 * w5.sum()); g = -F.K * 5 * (np.sin(KK * r) / KK ** 4.).sum(0) @ F.ROOT; gx = np.zeros(3)
    for j, a in enumerate(X): h = f + 2 * np.pi * a; v += F.K * q * (np.cos(KK * h) / KK ** 5.).sum(); s = -F.K * q * (np.sin(KK * h) / KK ** 4.).sum(0); g = g + s @ F.W27; gx[j] = 2 * np.pi * s.sum()
    return v, g, gx
def Vf(X, c8):
    v = 2 * w5.sum() * c8; g = np.zeros(3)
    for a in range(3):
        for b in range(3):
            if a != b: u = 2 * np.pi * F.KK * (X[a] - X[b]); v += c8 * (np.cos(u) * w5).sum(); s = -2 * np.pi * c8 * (np.sin(u) * F.KK ** -4.).sum(); g[a] += s; g[b] -= s
    return F.K * v, F.K * g
def prof(z):
    x, q = z; r = np.random.default_rng(3); o = min((minimize(lambda t: V0(t, (x, -x, 0.), q)[:2], r.uniform(-9, 9, 6), jac=True, method="BFGS") for _ in range(25)), key=lambda o: o.fun); t = o.x; return float(o.fun), int(6 + (abs(np.exp(1j * F.ROOT @ t) - 1) < .05).sum())
def free(z):
    q, c8 = z; r = np.random.default_rng(5); best = None
    def f(y): X = np.array([y[6], y[7], -y[6] - y[7]]); v, g, gx = V0(y[:6], X, q); u, h = Vf(X, c8); h = h + gx; return v + u, np.r_[g, h[0] - h[2], h[1] - h[2]]
    for _ in range(60):
        o = minimize(f, np.r_[r.uniform(-9, 9, 6), r.uniform(-.5, .5, 2)], jac=True, method="BFGS"); best = o if best is None or o.fun < best.fun else best
    y = best.x; X = np.array([y[6], y[7], -y[6] - y[7]]); p = (F.W27 @ y[:6] / 2 / np.pi)[:, None] + X; return dict(matter=q, family=c8, energy=float(best.fun), turn=int(6 + (abs(np.exp(1j * F.ROOT @ y[:6]) - 1) < .02).sum()), label_differences=sorted(float(abs(a - np.round(a))) for a in (X[0] - X[1], X[1] - X[2], X[0] - X[2])), light=(abs(p - np.round(p)) < .01).sum(0).tolist())
def phased(z):
    x, ms = z; return [dict(v, rule="phased") for v in job(x, ms, 1, 8)]
def job(x, ms, ns, q):                                                     # as toe_pass13189_orbit.job with net matter q per label
    X = np.array([x, -x, 0.]); W = lambda t: V0(t, X, q)[:2]; r = np.random.default_rng(11); R = [minimize(W, r.uniform(-9, 9, 6), jac=True, method="BFGS", options=dict(gtol=1e-10)) for _ in range(40)]; T = O.images(min(R, key=lambda o: o.fun).x); ph = T @ F.W27.T / 2 / np.pi; out = []
    for m in ms:
        co = (m * B.CL).round(12); sp = {c: B.T8.spl(c) for c in np.unique(co) if c > 0}; e = np.zeros(len(T))
        for c, s in sp.items():
            for k, j in zip(*np.where(co == c)): e += ns * s((ph[:, k] + X[j]) % 1)
        def V(t):
            v, g = W(t)
            for c, s in sp.items(): k, j = np.where(co == c); u = (F.W27[k] @ t / 2 / np.pi + X[j]) % 1; v += ns * s(u).sum(); g = g + ns * s(u, 1) @ F.W27[k] / 2 / np.pi
            return v, g
        S = []; last = -1
        for i in np.argsort(e):
            if e[i] > last + 1e-11: S.append(i); last = e[i]
            if len(S) == 8: break
        o = min((minimize(V, T[i], jac=True, method="BFGS", options=dict(gtol=1e-10)) for i in S), key=lambda o: o.fun); t = o.x; un = abs(np.exp(1j * F.ROOT @ t) - 1) < .05; p = (F.W27 @ t / 2 / np.pi)[:, None] + X; L = abs(p - np.round(p)) < .012; out.append(dict(x=x, cost=m, energy=float(o.fun), forces=int(4 + (un & B.HH).sum()), turn=int(6 + un.sum()), light=L.sum(0).tolist(), touched=[int((L[:, j] & B.tt).sum()) for j in range(3)], t=t.tolist()))
    return out
if __name__ == "__main__":
    xs = np.linspace(0, .5, 26); o = dict(x=xs.tolist(), profile={}, free=None)
    with ProcessPoolExecutor(6) as ex:
        for q in (14, 8): o["profile"][str(q)] = list(ex.map(prof, [(x, q) for x in xs]))
        o["free"] = list(ex.map(free, [(q, c) for q in (14, 8) for c in (5, 8)])); o["phased"] = sum(ex.map(phased, [(x, (.0045,)) for x in (.05, .1, .15, .2, .25, .3, 1 / 3, .36, .38, .4, .42, .44, .47, .5)]), [])
    for q in ("14", "8"):
        for c in (0, 5, 8): y = np.array([p[0] + Vf((x, -x, 0.), c)[0] for p, x in zip(o["profile"][q], xs)]); i = y.argmin(); o.setdefault("minimum", {})[q + "," + str(c)] = float(xs[i]); print("matter", q, "family", c, "lowest at x =", round(xs[i], 3), "E(.4) - min", "%.2e" % (y[20] - y.min()))
    [print(z) for z in o["free"]]; [print({k: v for k, v in z.items() if k not in ("t", "energy")}) for z in o["phased"]]; json.dump(o, open("../data/toe_pass13190_settle.json", "w"), indent=1)
