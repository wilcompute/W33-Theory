"""Pass 13124e: a copier without built-in repetition.  As 13123d (no copying instruction), but a meeting runs the acting program ONCE.  Each place keeps its two heads for each neighbour,
so repeated meetings take over the part of the loop.  `7 2 4` written k times copies k symbols per meeting; the copy is complete after 16/k meetings, and as many more undo it.
Variant `start mark`: a program acts only if its last cell is not blank, so an unfinished copy (filled from the front) stays quiet."""
import json, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
L = 16


@njit(cache=True)
def act(p, q, a, b):
    for i in range(L):
        o = p[i]
        if o == 1: a = (a - 1) % L
        elif o == 2: a = (a + 1) % L
        elif o == 3: b = (b - 1) % L
        elif o == 4: b = (b + 1) % L
        elif o == 7: q[b] ^= p[a]
    return a, b


@njit(cache=True)
def run(S, H, m, wipe, mut, T, seed, gate):
    np.random.seed(seed); N = m * m
    for t in range(T):
        d = np.random.randint(4)
        for _ in range(N):
            i = np.random.randint(N); d = np.random.randint(4); x, y = i // m, i % m; x = (x + (d == 0) - (d == 1)) % m; y = (y + (d == 2) - (d == 3)) % m; j = x * m + y
            if gate and S[i, L - 1] == 0: continue
            H[i, d, 0], H[i, d, 1] = act(S[i], S[j], H[i, d, 0], H[i, d, 1])
        for _ in range(np.random.poisson(mut * N * L)): S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        for _ in range(np.random.poisson(wipe * N)): i = np.random.randint(N); S[i] = 0; H[i] = 0


def clean(p, n=64):
    """number of meetings after which a blank partner holds a full copy, or 0"""
    q = np.zeros(L, np.int64); a = b = 0; p = np.array(p)
    if not p.any(): return 0
    for t in range(1, n + 1):
        a, b = act(p, q, a, b)
        if (q == p).all(): return t
    return 0


def one(j):
    if j[0] == "random":
        r = np.random.default_rng(j[1]); c = Counter(clean(p) for p in r.integers(0, 16, (300000, L))); return dict(kind="random", counts={str(k): v for k, v in c.items()})
    _, k, wipe, s, gate = j; m = 48; N = m * m; p = np.zeros(L, np.int64); p[:3 * k] = [7, 2, 4] * k; p[-1] = 13 if k else 0; r = np.random.default_rng(s); S = np.zeros((N, L), np.int64); f = r.random(N) < .05; S[f] = p; H = np.zeros((N, 4, 2), np.int64); h = []
    for b in range(40):
        run(S, H, m, wipe, 1e-5 if k else 1e-4, 100, 100 * s + b, gate); c = [(x, n) for x, n in Counter(map(tuple, S.tolist())).most_common(60) if n >= 5 and clean(x)]; h.append([100 * b + 100, sum(n for _, n in c) / N, float((S == p).all(1).mean())])
    return dict(kind="life", start_mark=gate, triples=k, wipe=wipe, seed=s, founders=float(f.mean()), winners=[[list(x), n, clean(x)] for x, n in c[:4]], families=float(np.mean([x[1] for x in h[-10:]])), founder_string=float(np.mean([x[2] for x in h[-10:]])), history=h)


if __name__ == "__main__":
    J = [("random", s) for s in range(3)] + [("life", k, w, s, g) for g in (False, True) for k in (1, 2, 4) for w in (.001, .003, .01, .03, .1) for s in (1, 2)] + [("life", 0, w, s, False) for w in (.03, .1) for s in (1, 2)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13124_once.json", "w"), indent=1); c = Counter()
    for r in R[:3]: c.update({k: v for k, v in r["counts"].items()})
    print("random strings, meetings needed:", dict(c))
    print("winners", [r["winners"][:3] for r in R[3:] if r["winners"]][:4]); print("from blank", [(r["wipe"], round(r["families"], 3), r["winners"][:2]) for r in R[3:] if r["triples"] == 0])
    for g in (False, True):
        for k in (1, 2, 4): print("start mark", g, "triples", k, "families (two seeds) at wipe", {w: [round(r["families"], 3) for r in R[3:] if (r["start_mark"], r["triples"], r["wipe"]) == (g, k, w)] for w in (.001, .003, .01, .03, .1)})
