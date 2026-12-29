"""Pass 13122a: time counted by events.
On a line, meetings form a light-cone lattice (u,v): place = u-v, layer = u+v.  Call a meeting an EVENT if it leaves a record; let that happen with
probability p.  The time between two events is the largest number of events on a causal chain between them.  For rare events the pattern is a random
sprinkling in the light cone, for which the longest chain is 2 sqrt(p u v) = sqrt(p) sqrt(t^2-x^2) (Hammersley; Brightwell-Gregory: causal sets): proper time.
 a) dilation against sqrt(1-v^2), for several p;  b) a traveller out and back;  c) event rate p e^{2ax}: longest chains against the fall in an accelerated
 frame, x_mid = ln cosh(aT/2)/a;  d) a soup on a line whose right half has little blank memory: events = pages written."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def chain(n, p, seed):
    np.random.seed(seed); L = np.zeros((n + 1, n + 1), np.int32)
    for i in range(1, n + 1):
        for j in range(1, n + 1): L[i, j] = max(L[i - 1, j], L[i, j - 1]) + (np.random.random() < p)
    return L


def dilate(j):
    p, n, s = j; L = chain(n, p, s); T = n; out = []                     # total layers u+v = T
    for b in (0., .2, .4, .6, .8, .9, .98): u = int(T * (1 + b) / 2); out.append([b, int(L[u, T - u])])
    return dict(p=p, layers=T, seed=s, speed_and_ticks=out)


@njit(cache=True)
def fall(T, W, rate, seed):
    """places -W..W, layers 0..T; events with probability rate[x]; returns the mid position of the longest chains from (0,0) to (0,T)"""
    np.random.seed(seed); E = np.random.random((T + 1, 2 * W + 1)).astype(np.float32); F = np.full((T + 1, 2 * W + 1), np.int32(-10**6), np.int32); G = F.copy(); F[0, W] = 0; G[T, W] = 0
    for t in range(T + 1):
        for x in range(2 * W + 1): E[t, x] = E[t, x] < rate[x]
    for t in range(1, T + 1):
        for x in range(1, 2 * W): F[t, x] = max(F[t - 1, x - 1], F[t - 1, x + 1]) + int(E[t, x])
    for t in range(T - 1, -1, -1):
        for x in range(1, 2 * W): G[t, x] = max(G[t + 1, x - 1] + int(E[t + 1, x - 1]), G[t + 1, x + 1] + int(E[t + 1, x + 1]))
    m = T // 2; b = (F[m] + G[m]).max(); s = 0.; k = 0
    for x in range(2 * W + 1):
        if F[m, x] + G[m, x] == b: s += x - W; k += 1
    return s / k, b


def drop(j): a, p, T, s = j; W = T // 2 + 2; x = np.arange(-W, W + 1); r = np.minimum(p * np.exp(2 * a * x), .5); m, b = fall(T, W, r, s); return dict(a=a, p=p, T=T, seed=s, middle=float(m), ticks=int(b), predicted=float(np.log(np.cosh(a * T / 2)) / a) if a else 0.)


@njit(cache=True)
def line(M, T, Rl, Rr, wipe, seed):
    """two-type soup of 13120 on a line, right half with small supply; event = a page is written"""
    np.random.seed(seed); S = np.zeros(M, np.int64); left = np.zeros(M, np.int64); ev = np.zeros((T, M), np.uint8)
    for i in range(M): S[i] = np.random.random() < .1; left[i] = Rl if i < M // 2 else Rr
    for t in range(T):
        for a0 in range(t % 2, M - 1, 2):
            a, b = a0, a0 + 1
            if np.random.random() < .5: a, b = b, a
            x, y = S[a], S[b]
            if x == 1 or x == 2:
                if y and left[b] > 0 and np.random.random() < wipe * (2 if x == 2 else 1): left[b] -= 1; y = 0; ev[t, a0] = 1
                S[b] = x if y == 0 else (0 if y == x else (3 if y != 3 else 3 - x))
            for i in (a, b):
                if np.random.random() < 1e-3: S[i] = (S[i] + 1 + np.random.randint(3)) % 4
    return ev, left


@njit(cache=True)
def rest(ev, x0, t0, t1):
    """longest chain of events from (t0,x0) to (t1,x0); and mean middle position"""
    M = ev.shape[1]; n = t1 - t0; F = np.full((n + 1, M), -10**6); G = F.copy(); F[0, x0] = 0; G[n, x0] = 0
    for k in range(1, n + 1):
        for x in range(1, M - 1): F[k, x] = max(F[k - 1, x - 1], F[k - 1, x + 1]) + ev[t0 + k - 1, x]
    for k in range(n - 1, -1, -1):
        for x in range(1, M - 1): G[k, x] = max(G[k + 1, x - 1] + ev[t0 + k, x - 1], G[k + 1, x + 1] + ev[t0 + k, x + 1])
    m = n // 2; b = (F[m] + G[m]).max(); s = 0.; c = 0
    for x in range(M):
        if F[m, x] + G[m, x] == b: s += x; c += 1
    return b, s / c - x0


def soup(s):
    M, T = 1200, 1600; ev, left = line(M, T, 10**6, 5, .05, s); t0, t1 = 800, 1400; R = {n: rest(ev, x, t0, t1) for n, x in (("alive", M // 4 + 1), ("border", M // 2 + 1), ("spent", 3 * M // 4 + 1))}
    return dict(seed=s, ticks={k: int(v[0]) for k, v in R.items()}, middle={k: float(v[1]) for k, v in R.items()}, events_per_meeting=[float(ev[t0:t1, :M // 2].mean() * 2), float(ev[t0:t1, M // 2:].mean() * 2)])


if __name__ == "__main__":
    with Pool(5) as P:
        A = P.map(dilate, [(p, n, s) for p, n in ((.3, 4000), (.1, 4000), (.03, 6000), (.01, 8000), (.003, 10000)) for s in (1, 2, 3)], chunksize=1)
        B = P.map(drop, [(a, p, 2400, s) for p in (.02, .005) for a in (0., 3e-4, 6e-4) for s in range(1, 17)], chunksize=1); C = P.map(soup, range(1, 13))
    json.dump(dict(dilation=A, fall=B, soup=C), open("data/toe_pass13122_time.json", "w"), indent=1)
    for p in (.3, .1, .03, .01, .003): q = [np.array(r["speed_and_ticks"]) for r in A if r["p"] == p]; m = np.mean(q, 0); print("p", p, "rest/ideal", round(m[0, 1] / np.sqrt(p) / A[[r["p"] for r in A].index(p)]["layers"], 3), "ratio", np.round(m[:, 1] / m[0, 1], 3))
    print("sqrt(1-v^2)            ", np.round(np.sqrt(1 - m[:, 0]**2), 3))
    for p in (.02, .005):
        for a in (0., 3e-4, 6e-4): q = [r["middle"] for r in B if r["a"] == a and r["p"] == p]; print("p", p, "a", a, "middle", round(np.mean(q), 1), "+-", round(np.std(q) / np.sqrt(15), 1), "predicted", round([r["predicted"] for r in B if r["a"] == a][0], 1))
    print("soup ticks", {k: round(np.mean([c["ticks"][k] for c in C]), 1) for k in C[0]["ticks"]}, "middle", {k: (round(np.mean([c["middle"][k] for c in C]), 1), round(np.std([c["middle"][k] for c in C]) / np.sqrt(11), 1)) for k in C[0]["middle"]}, "event rates", np.round(np.mean([c["events_per_meeting"] for c in C], 0), 4))
