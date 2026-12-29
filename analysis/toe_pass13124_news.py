"""Pass 13124b: light that carries its own news.  Crossing light particles in the plane; influence passes only along the particles, changing over at meetings.
 (Meeting distance q must be small: each change of particle may skip ahead by q; a first run with q=.01 let news outrun light.)
 Only a share p of the meetings leaves a record (counts as an event).  Intervals of equal proper time at different speed: are the longest chains equal?"""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def meetings(P, V, T, v, r, cap):
    """meetings inside the double cone from (0,0) to (T, vT)"""
    n = len(P); E = np.zeros((cap, 3)); W = np.zeros((cap, 2), np.int64); c = 0
    for i in range(n):
        for j in range(i):
            a = P[i, 0] - P[j, 0]; b = P[i, 1] - P[j, 1]; u = V[i, 0] - V[j, 0]; w = V[i, 1] - V[j, 1]; m = a * w - b * u; q = u * u + w * w
            if m * m < r * r * q:
                t = -(a * u + b * w) / q
                if 0 < t < T:
                    x = (P[i, 0] + P[j, 0] + t * (V[i, 0] + V[j, 0])) / 2; y = (P[i, 1] + P[j, 1] + t * (V[i, 1] + V[j, 1])) / 2
                    if x * x + y * y <= t * t and (x - v * T)**2 + y * y <= (T - t)**2 and c < cap: E[c, 0] = t; E[c, 1] = x; E[c, 2] = y; W[c, 0] = i; W[c, 1] = j; c += 1
    return E[:c], W[:c]


@njit(cache=True)
def along(E, W, mark, n, T, vT):
    """longest number of marked meetings on a path of light particles inside the interval that starts at any meeting in it"""
    h = np.full(n, 0); b = 0
    for i in range(len(E)):
        k = max(h[W[i, 0]], h[W[i, 1]]) + mark[i]; h[W[i, 0]] = k; h[W[i, 1]] = k; b = max(b, k)
    return b


def one(j):
    v, M, events, s = j; r = np.random.default_rng([s, int(v * 100), int(M)]); g = 1 / np.sqrt(1 - v * v); T = g; rho = M / (np.pi / 12); q = {3000: .0003, 20000: .0005, 100000: .001}[M]; ns = np.sqrt(rho / (q * 4 / np.pi)); lo = np.array([-T, -T]); hi = np.array([v * T + T, T]); n = r.poisson(ns * np.prod(hi - lo)); P = lo + r.random((n, 2)) * (hi - lo); a = 2 * np.pi * r.random(n)
    E, W = meetings(P, np.column_stack([np.cos(a), np.sin(a)]), T, v, q, 1_000_000); o = np.argsort(E[:, 0]); E, W = E[o], W[o]
    return dict(v=v, meetings=M, events=events, jump_per_length=float(ns * q * q * 4 / np.pi), seed=s, particles=n, found=len(E), per_particle=float(2 * len(E) / len(np.unique(W))), chain=int(along(E, W, r.random(len(E)) < events / M, n, T, v * T)))


if __name__ == "__main__":
    J = [(v, M, 3000, s) for M in (100_000, 20_000, 3_000) for v in (.8, .6, 0.) for s in range(6)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13124_news.json", "w"), indent=1)
    for M in (3_000, 20_000, 100_000): print("meetings", M, "share recorded", 3000 / M, {v: (round(np.mean([r["chain"] for r in R if r["meetings"] == M and r["v"] == v]), 1), round(np.std([r["chain"] for r in R if r["meetings"] == M and r["v"] == v]) / 5**.5, 1)) for v in (0., .6, .8)}, "per particle", round(R[[r["meetings"] for r in R].index(M)]["per_particle"], 1))
