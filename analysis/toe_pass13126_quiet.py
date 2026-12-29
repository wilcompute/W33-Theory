"""Pass 13126a: a quiet state made only from events and their order (Johnston 2009, Sorkin 2017), as candidate for the state that the balance rule needs.
Random events in a diamond; C[x,y]=1 if x can influence y.  Field of mass m in 1+1: K = C/2 (1 + m^2 C/(2 rho))^-1.  Quiet state W = positive part of i(K-K^T).
 (1) same for every traveller?  neighbours at equal invariant distance, different speed; random events against a square grid of events.
 (2) capacity: S = sum mu ln|mu| over W v = mu iD v (Sorkin 2012) for a small diamond in a big one, 1+1 and 3+1, all modes or only waves longer than the grain; the cut must scale as in Sorkin and Yazdi 2016: a first run cut by number of modes and gave nonsense."""
import json, numpy as np
from scipy.special import k0
from multiprocessing import Pool


def pos(K):
    w, V = np.linalg.eigh(1j * (K - K.T)); return w, V


def cone(X, T=1.):
    r = np.sqrt((X[:, 1:]**2).sum(1)); return r + abs(X[:, 0]) < T / 2


def travel(j):
    grid, s = j; m, N = 10., 1400; T = 2**.5; r = np.random.default_rng(s)                                # diamond of area 1
    if grid: a = N**-.5; g = np.arange(-50, 51) * a; X = np.array([(t, x) for t in g + .013 * a * s for x in g + .37 * a])
    else: X = (r.random((2 * N, 2)) - .5) * T
    X = X[cone(X, T)]; n = len(X); d = X[None] - X[:, None]; C = (d[..., 0] >= abs(d[..., 1]) - 1e-12) & (d[..., 0] > 0); C = C.astype(float); K = np.linalg.solve(np.eye(n) + m * m / (2 * N) * C, C / 2); w, V = pos(K); p = w > 0; W = ((V[:, p] * w[p]) @ V[:, p].conj().T).real
    c = (abs(X) < .22).all(1); I, J = np.nonzero(np.triu(np.outer(c, c), 1)); D = d[I, J]; s2 = D[:, 1]**2 - D[:, 0]**2; out = []
    for lo, hi in ((.06, .1), (.1, .15), (.15, .22)):
        for e0, e1 in ((0, .4), (.4, .8), (.8, 1.2)):
            q = s2 > 0; q[q] = (np.sqrt(s2[q]) > lo) & (np.sqrt(s2[q]) < hi); eta = np.arctanh(np.minimum(abs(D[:, 0]) / np.maximum(abs(D[:, 1]), 1e-9), .9999)); q &= (eta >= e0) & (eta < e1); out.append((float((W[I, J][q] - k0(m * np.sqrt(s2[q])) / (2 * np.pi)).mean()), float((k0(m * np.sqrt(s2[q])) / (2 * np.pi)).mean()), int(q.sum())))
    return dict(kind="travel", grid=bool(grid), seed=s, bins=out)


def ent(Ks, Ws, keep):
    w, V = pos(Ks); o = np.argsort(-abs(w)); o = o[abs(w[o]) > 1e-9 * abs(w).max()]; o = o[abs(w[o]) > keep] if keep else o; V, w = V[:, o], w[o]; M = (V.conj().T @ Ws @ V) / w[:, None]; mu = np.linalg.eigvals(M).real; mu = mu[abs(mu) > 1e-12]; return float((mu * np.log(abs(mu))).sum())


def capacity(j):
    d, N, s = j; r = np.random.default_rng([d, N, s]); X = (r.random((40 * N, d)) - .5); X = X[cone(X)][:N]; D = X[None] - X[:, None]; C = (D[..., 0] > 0) & (D[..., 0]**2 >= (D[..., 1:]**2).sum(-1)); del D; C = C.astype(np.float32)
    if d == 2: K = C.astype(float) / 2
    else: K = np.where((C @ C) > .5, 0, C).astype(float) * np.sqrt(N / (np.pi / 24)) / (2 * np.pi * 6**.5)
    w, V = pos(K); out = []; rho = N * (2 if d == 2 else 24 / np.pi)                                      # a wave of length ~ grain in a diamond of height l has eigenvalue ~ rho^(1-1/d) l
    for name, al in (("all", 0), *((f"cut {a}", a) for a in ((.056,) if d == 2 else (.02, .04, .08)))):
        cut = lambda l: al * rho**(1 - 1 / d) * l * (2**.5 if d == 2 else 1)
        o = np.nonzero(w > cut(1.))[0]; W = (V[:, o] * w[o]) @ V[:, o].conj().T
        for l in (.4, .5, .6, .7, .8): q = np.nonzero(cone(X, l))[0]; Kq = K[np.ix_(q, q)]; out.append(dict(modes=name, l=l, events=len(q), S=ent(Kq, W[np.ix_(q, q)], cut(l))))
    return dict(kind="capacity", d=d, N=N, seed=s, rows=out)


def go(j): return travel(j[1:]) if j[0] == "t" else capacity(j[1:])


if __name__ == "__main__":
    J = [("t", 0, s) for s in range(6)] + [("t", 1, 0)] + [("c", 2, 1000, s) for s in range(3)] + [("c", 4, 2000, s) for s in range(3)]
    with Pool(3) as p: R = p.map(go, J, chunksize=1)
    json.dump(R, open("data/toe_pass13126_quiet.json", "w"), indent=1)
    for g in (False, True): q = [r["bins"] for r in R if r["kind"] == "travel" and r["grid"] == g]; print("grid" if g else "random", [(round(float(np.mean([b[i][0] for b in q])), 4), round(float(np.std([b[i][0] for b in q]) / max(len(q) - 1, 1)**.5), 4), round(q[0][i][1], 4), q[0][i][2]) for i in range(9)])
    for d in (2, 4):
        for k in ("all", "cut 0.056") if d == 2 else ("all", "cut 0.02", "cut 0.04", "cut 0.08"):
            q = {l: np.mean([x["S"] for r in R if r["kind"] == "capacity" and r["d"] == d for x in r["rows"] if x["modes"] == k and x["l"] == l]) for l in (.4, .5, .6, .7, .8)}; print(d, k, {a: round(float(b), 2) for a, b in q.items()}, "exponent in length", round(float(np.polyfit(np.log(list(q)), np.log(np.abs(list(q.values()))), 1)[0]), 2))
