"""Pass 13123a: time as the longest chain of events in two and three space dimensions, with and without a grid.
 grid: rare events on a square grid; influence spreads (i) step by step to neighbours, cone |x|+|y|<=t, or (ii) as a long wave, whose front is round.
 gas : no grid.  Photons fly straight in the plane; an event is a meeting of two (closest approach < r).  Influence: round cone, or only along the photons themselves.
Test: intervals with the same proper time but different speed must hold equally long chains."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def chain(X, diamond):
    n, d = X.shape; h = np.ones(n, np.int64)
    for i in range(1, n):
        for j in range(i - 1, -1, -1):
            if h[j] < h[i]: continue
            t = X[i, 0] - X[j, 0]; s = 0.
            for k in range(1, d): u = X[i, k] - X[j, k]; s += abs(u) if diamond else u * u
            if (s <= t) if diamond else (s <= t * t): h[i] = h[j] + 1
    return h.max() if n else 0


def inside(X, end, diamond=False):
    f = (lambda D: np.abs(D[:, 1:]).sum(1) <= D[:, 0]) if diamond else (lambda D: (D[:, 1:]**2).sum(1) <= D[:, 0]**2)
    Y = X[f(X) & f(end - X)]; return Y[np.argsort(Y[:, 0], kind="stable")]


@njit(cache=True)
def meetings(P, V, T, r, cap):
    n = len(P); E = np.zeros((cap, 3)); W = np.zeros((cap, 2), np.int64); c = 0
    for i in range(n):
        for j in range(i):
            a = P[i, 0] - P[j, 0]; b = P[i, 1] - P[j, 1]; u = V[i, 0] - V[j, 0]; v = V[i, 1] - V[j, 1]; m = a * v - b * u; w = u * u + v * v
            if m * m < r * r * w:
                t = -(a * u + b * v) / w
                if 0 < t < T and c < cap: E[c, 0] = t; E[c, 1] = (P[i, 0] + P[j, 0] + t * (V[i, 0] + V[j, 0])) / 2; E[c, 2] = (P[i, 1] + P[j, 1] + t * (V[i, 1] + V[j, 1])) / 2; W[c, 0] = i; W[c, 1] = j; c += 1
    return E[:c], W[:c]


def one(j):
    kind, d, v, s = j; r = np.random.default_rng([s, int(100 * v), d, len(kind)]); g = 1 / np.sqrt(1 - v * v)
    if kind in ("grid", "gridwave"):                      # fixed T, direction along axis or diagonal
        out = {}; T = 160; p = .012
        t, x, y = np.nonzero(r.random((T + 1, 2 * T + 1, 2 * T + 1)) < p); X = np.stack([t, x - T, y - T], 1).astype(float); dia = kind == "grid"
        for name, e in (("axis", (v * T, 0)), ("diagonal", (v * T / 2**.5, v * T / 2**.5))): Y = inside(X, np.array([T, *e]), dia); out[name] = int(chain(Y, dia))
        return dict(kind=kind, d=2, v=v, seed=s, chains=out)
    if kind == "random":                                  # same proper time 1
        rho = {2: 1.2e4 / (np.pi / 12), 3: 1.2e4 / (np.pi / 24)}[d]; T = g; R = T; n = r.poisson(rho * T * (2 * R)**d); X = np.column_stack([r.random(n) * T, (2 * r.random((n, d)) - 1) * R]); e = np.zeros(d + 1); e[:2] = T, v * T; Y = inside(X, e); return dict(kind=kind, d=d, v=v, seed=s, events=len(Y), chain=int(chain(Y, False)))
    q = .0008; rho = 1.2e4 / (np.pi / 12); ns = np.sqrt(rho / (q * 4 / np.pi)); T = g; lo = np.array([-.5 * T - T / 2, -T]); hi = np.array([v * T + T, T]); lo[0] = -T; n = r.poisson(ns * np.prod(hi - lo)); P = lo + r.random((n, 2)) * (hi - lo); a = 2 * np.pi * r.random(n)
    E, W = meetings(P, np.column_stack([np.cos(a), np.sin(a)]), T, q, 3_000_000); e = np.array([T, v * T, 0.]); f = (E[:, 0] >= np.hypot(E[:, 1], E[:, 2])) & (T - E[:, 0] >= np.hypot(e[1] - E[:, 1], E[:, 2])); E, W = E[f], W[f]; o = np.argsort(E[:, 0]); E, W = E[o], W[o]; h = {}; m = 0
    for x, y in W.tolist(): k = 1 + max(h.get(x, 0), h.get(y, 0)); h[x] = h[y] = k; m = max(m, k)
    return dict(kind="gas", d=2, v=v, seed=s, events=len(E), chain=int(chain(E, False)), along_photons=m)


if __name__ == "__main__":
    J = [("gas", 2, v, s) for v in (.8, .6, .3, 0.) for s in range(4)] + [("random", d, v, s) for d in (2, 3) for v in (0., .3, .6, .8) for s in range(4)] + [(k, 2, v, s) for k in ("grid", "gridwave") for v in (0., .3, .6, .8) for s in range(3)]
    with Pool(4) as p: R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13123_space.json", "w"), indent=1); m = lambda q: (round(np.mean(q), 1), round(np.std(q), 1))
    for k, d in (("random", 2), ("random", 3), ("gas", 2)):
        for v in (0., .3, .6, .8): q = [r for r in R if r["kind"] == k and r["d"] == d and r["v"] == v]; print(k, d, v, "events", m([r["events"] for r in q]), "chain", m([r["chain"] for r in q]), "along photons", m([r["along_photons"] for r in q]) if k == "gas" else "")
    for k in ("grid", "gridwave"):
        z = np.mean([r["chains"]["axis"] for r in R if r["kind"] == k and r["v"] == 0])
        for v in (.3, .6, .8): print(k, v, "expected", round(np.sqrt(1 - v * v), 3), {a: round(np.mean([r["chains"][a] for r in R if r["kind"] == k and r["v"] == v]) / z, 3) for a in ("axis", "diagonal")}, z)
