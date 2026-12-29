"""Pass 13123d: a copier built from parts.  The instruction set of 13115 without the two copying instructions (9, 10 do nothing).  Left: move a head (1-4), add/subtract (5, 6),
combine ONE symbol with another by XOR (7, 8).  Law: both heads start at the first symbol of their string and go back there (moves are modulo 16 on the own and the partner string).
A string runs its 16 symbols 16 times over.  `7 2 4` copies one symbol, steps both heads: sixteen passes copy everything.
 a) how rare are whole copiers among random strings?  b) all places blank, no copier, copying errors: does one arise, and by which steps?"""
import json, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
L = 16


@njit(cache=True)
def act(p, q, s=1):
    a = b = 0
    for c in range(L):
        for i in range(L):
            o = p[i if s > 0 else L - 1 - i]
            if o == 1: a = (a - s) % L
            elif o == 2: a = (a + s) % L
            elif o == 3: b = (b - s) % L
            elif o == 4: b = (b + s) % L
            elif o == 7: q[b] ^= p[a]
    return a, b                                             # total displacement is 16 x (moves in one pass) = 0 mod 16


@njit(cache=True)
def kind(p):
    """0 no copier, 1 copier of itself onto a blank but not of any change (partial), 2 whole copier: also copies an added letter"""
    q = np.zeros(L, np.int64); act(p, q)
    if not (q == p).all() or not p.any(): return 0
    n = 0; k = 0
    for i in range(L):
        if p[i] == 0 or p[i] > 8:
            r = p.copy(); r[i] = 11 if p[i] != 11 else 12; q[:] = 0; act(r, q); n += 1; k += (q == r).all()
    return 2 if n and k == n else 1


@njit(cache=True)
def sample(n, seed):
    np.random.seed(seed); c = np.zeros(3, np.int64); p = np.zeros(L, np.int64)
    for _ in range(n):
        for i in range(L): p[i] = np.random.randint(16)
        c[kind(p)] += 1
    return c


@njit(cache=True)
def soup(S, wipe, mut, T, seed, copy):
    np.random.seed(seed); N = len(S)
    for t in range(T):
        o = np.random.permutation(N)
        if copy:
            for k in range(N // 2): act(S[o[2 * k]], S[o[2 * k + 1]])
        for _ in range(np.random.poisson(mut * N * L)): S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        for i in range(N):
            if np.random.random() < wipe: S[i] = 0


def families(S):
    """share of places holding a copier string that occurs at least 5 times (2.4% of random strings are copiers by chance, so single strings prove nothing)"""
    c = [(x, n) for x, n in Counter(map(tuple, S.tolist())).most_common(400) if n >= 5 and kind(np.array(x))]; return sum(n for _, n in c) / len(S), c[:3]


def one(j):
    if j[0] == "random": return dict(kind="random", n=j[1], counts=sample(j[1], j[2]).tolist())
    name, wipe, mut, s = j; S = np.zeros((4096, L), np.int64); h = []
    for b in range(60): soup(S, wipe, mut, 50, 1000 * s + b, name == "blank"); f, c = families(S); h.append([50 * b + 50, f])
    a = [x for x in h if x[1] > .02]
    return dict(kind=name, wipe=wipe, errors=mut, seed=s, first_family=a[0][0] if a else None, late=float(np.mean([x[1] for x in h[-10:]])), peak=max(x[1] for x in h), winners=[[list(x), n] for x, n in c], history=h)


if __name__ == "__main__":
    J = [("random", 10_000_000, s) for s in range(4)] + [("blank", w, u, s) for w in (.1, .2, .3) for u in (3e-4, 1e-3, 3e-3) for s in range(1, 5)] + [("no copying", .1, 1e-3, 1)]
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13123_parts.json", "w"), indent=1); print("random strings: none, partial, whole", np.sum([r["counts"] for r in R[:4]], 0))
    for w in (.1, .2, .3):
        for u in (3e-4, 1e-3, 3e-3): q = [r for r in R[4:-1] if r["wipe"] == w and r["errors"] == u]; print(w, u, "families from", [r["first_family"] for r in q], "late", [round(r["late"], 3) for r in q], "peak", [round(r["peak"], 2) for r in q])
    print("no copying", R[-1]["peak"]); print([r["winners"][:1] for r in R[4:-1] if r["winners"]][:4])
