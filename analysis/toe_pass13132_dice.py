"""Pass 13132a: grow a world with dice.  13131 grew a universe from averages.  Here single random events, one dimension of space (a ring), light cones exact.
Rule: a new layer (random places) receives as many events as it takes that the counts of ITS OWN events, read off the actual dice, balance on average.  1+1: N1-2N2+N3 = 1/2 (Sorkin; Benincasa-Dowker).  Balance there means: ln(size) goes on as a straight line.
 eps=1 : the raw count.   eps<1 : counts spread over about 1/eps neighbours (Benincasa-Dowker smearing).  Past given up to time .8 (size exp(.5 eta)), then six layers of .06; ring = length of the world."""
import json, sys, numpy as np
from multiprocessing import Pool
T0, DT, LAYERS, RHO, H0 = .8, .06, 6, 400., .5


def order(A, B, RING):
    d = abs(A[:, None, 1] - B[None, :, 1]); d = np.minimum(d, RING - d); return ((B[None, :, 0] - A[:, None, 0]) >= d) & (B[None, :, 0] > A[:, None, 0])


def f(n, e): return np.where(n == 0, 1., np.where(n == 1, -2., np.where(n == 2, 1., 0.))) if e == 1 else (1 - e)**n * (1 - 2 * e * n / (1 - e) + e * e * n * (n - 1) / (2 * (1 - e)**2))


def one(j):
    e, RING, s = j; r = np.random.default_rng([s, 32]); m = r.poisson(RHO * RING * (np.exp(2 * H0 * T0) - 1) / (2 * H0)); P = np.column_stack([np.log(1 + r.random(m) * (np.exp(2 * H0 * T0) - 1)) / (2 * H0), r.random(m) * RING]); out = []; C = order(P, P, RING).astype(np.float32)
    for k in range(LAYERS):
        t = T0 + k * DT; top = 3.5 * np.exp(2 * H0 * t); K = r.poisson(RHO * RING * DT * top); X = np.column_stack([t + r.random(K) * DT, r.random(K) * RING]); mark = r.random(K) * top; CX = order(P, X, RING).astype(np.float32); XX = order(X, X, RING).astype(np.float32); base = C @ CX
        def g(y):
            a = mark < y
            if a.sum() < 3: return -.5
            n = base[:, a] + CX[:, a] @ XX[np.ix_(a, a)]; q = XX[np.ix_(a, a)]; return float(e * ((CX[:, a] * f(n, e)).sum() + (q * f(q @ q, e)).sum()) / a.sum() - .5)
        ys = np.geomspace(top / 60, top, 14); v = [g(y) for y in ys]; want = np.log(np.exp(2 * H0 * (t + DT / 2))); c = [i for i in range(13) if v[i] * v[i + 1] <= 0]
        if not c: out.append(None); break
        i = min(c, key=lambda i: abs(np.log(ys[i]) - 2 * (out[-1][1] if out else H0 * t))); lo, hi = ys[i], ys[i + 1]; sg = np.sign(v[i]) or 1
        for _ in range(9):
            mid = (lo * hi)**.5
            if np.sign(g(mid)) == sg: lo = mid
            else: hi = mid
        y = (lo * hi)**.5; a = mark < y; out.append([t + DT / 2, float(np.log(y) / 2), float(want / 2), int(a.sum())]); n = len(P); Q = np.zeros((n + a.sum(),) * 2, np.float32); Q[:n, :n] = C; Q[:n, n:] = CX[:, a]; Q[n:, n:] = XX[np.ix_(a, a)]; C = Q; P = np.concatenate([P, X[a]])
    return dict(eps=e, ring=RING, seed=s, layers=out)


if __name__ == "__main__":
    CASES = ((1, 3.), (.3, 3.), (.1, 3.), (.03, 3.), (.1, 7.), (.03, 7.)); J = [(e, g, s) for e, g in CASES for s in range(8 if g < 5 else 5)][::-1]
    with Pool(4) as p: R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13132_dice.json", "w"), indent=1)
    for e, g in CASES:
        G = [r["layers"] for r in R if (r["eps"], r["ring"]) == (e, g)]; d = [x[1] - x[2] for q in G for x in q if x]; print("eps", e, "ring", g, "finished", sum(None not in q for q in G), "of", len(G), "spread of ln size", round(float(np.sqrt(np.mean(np.square(d)))), 2), "mean", round(float(np.mean(d)), 2), "last layer", [round(q[-1][1] - q[-1][2], 2) if q[-1] else None for q in G])
