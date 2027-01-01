"""Pass 13192 F: the only way left for the partners: a mass of their own at the point (all 78 alike, so E6 is respected).  it moves their phases by d = mu R and weakens their pull on the turn: net carriers 8 cos(2 pi k d) - 3.  does the right world survive?  then the full count with mu = d / R (touched ones: mu and carrier mass together)."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13189_label as B
import toe_pass13191_full as A
import toe_pass13192_partner as Q
KK = F.KK[:, None]
def job(z):
    d, f, x = z; ca = F.K * (8 * np.cos(2 * np.pi * F.KK * d) - 3); X = np.array([x, -x, 0.])
    def V0(t):
        r, w = F.ROOT @ t, F.W27 @ t; v = (ca[:, None] * np.cos(KK * r) / KK ** 5.).sum(); g = -((ca[:, None] * np.sin(KK * r) / KK ** 4.).sum(0)) @ F.ROOT
        for a in X: h = w + 2 * np.pi * a; v += 14 * F.K * (np.cos(KK * h) / KK ** 5.).sum(); g = g - 14 * F.K * (np.sin(KK * h) / KK ** 4.).sum(0) @ F.W27
        return v, g
    r = np.random.default_rng(11); R = [minimize(V0, r.uniform(-9, 9, 6), jac=True, method="BFGS", options=dict(gtol=1e-10)) for _ in range(30)]; T = Q.OR.images(min(R, key=lambda o: o.fun).x); ph = T @ F.W27.T / 2 / np.pi; m = A.g2 * 2 * np.pi * f ** 2 * 9 / 7 * .207 ** 2; co = (m * B.CL).round(12); sp = {c: B.T8.spl(c) for c in np.unique(co) if c > 0}; e = np.zeros(len(T))
    for c, s in sp.items():
        for k, j in zip(*np.where(co == c)): e += s((ph[:, k] + X[j]) % 1)
    def V(t):
        v, g = V0(t)
        for c, s in sp.items(): k, j = np.where(co == c); u = (F.W27[k] @ t / 2 / np.pi + X[j]) % 1; v += s(u).sum(); g = g + s(u, 1) @ F.W27[k] / 2 / np.pi
        return v, g
    S = []; last = -1
    for i in np.argsort(e):
        if e[i] > last + 1e-11: S.append(i); last = e[i]
        if len(S) == 8: break
    o = min((minimize(V, T[i], jac=True, method="BFGS", options=dict(gtol=1e-10)) for i in S), key=lambda o: o.fun); t = o.x; un = abs(np.exp(1j * F.ROOT @ t) - 1) < .05; p = (F.W27 @ t / 2 / np.pi)[:, None] + X; L = (abs(p - np.round(p)) < .012).sum(0).tolist(); O = dict(d=d, f=f, x=x, forces=int(4 + (un & B.HH).sum()), turn=int(6 + un.sum()), light=L, t=t.tolist(), rows=[])
    if O["forces"] == 12 and L == [0, 0, 9]:
        for M in np.logspace(16.3, 17.7, 29):
            w, D, iR = A.count(t, x, M, f * M, 1., f * M, 2, True); w = A.count(t, x, M, f * M, d * iR, f * M); mv = np.sqrt(A.g2 / 2 * (A.C.TO @ np.array([1., 2 / 7]))) * f * M; k = un & ~B.HH; _, r = B.index(un & B.HH); w = w - 8 / 3 * ((A.lg(np.hypot(mv[k] / iR, d)) - A.lg(mv[k] / iR))[:, None] * r[k]).sum(0) / 2 / np.pi; O["rows"].append(dict(M=float(M), h=float(f * M), mu=float(d * iR), miss=float(np.ptp(w)), neutrino=float(A.neut(f * M, iR))))
    return O
if __name__ == "__main__":
    J = [(d, f, x) for x in (.4, 3 / 7) for f in (.07, .1, .14, .18, .24, .32) for d in (.003, .01, .02, .04, .06, .07)] + [(d, .1, .4) for d in (.08, .1, .12, .15)]
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(job, J))
    for z in O: g = [r for r in z["rows"] if r["miss"] < .5 and .025 < r["neutrino"] < .1]; print(z["d"], z["f"], z["forces"], z["turn"], z["light"], g and ("fits %d best %.2f M %.1e-%.1e h %.1e mu %.1e" % (len(g), min(r["miss"] for r in g), g[0]["M"], g[-1]["M"], g[0]["h"], g[0]["mu"])))
    json.dump(O, open("../data/toe_pass13192_own.json", "w"), indent=1)
