"""Pass 13128c,d: can a world invent a wall, and can accuracy be inherited and improve?  Page law of 13126; aids are symbols of the acting program:
 8 page end, 9 restraint, 10 wait until finished (13126);  5 WALL: a page containing it refuses all but its writer;  6 CHECK: a program looks again at a finished page it wrote and, if the text differs from its own, exchanges it for a blank one.
All changes strike pages at random with rate mut per cell and round.  'mask': symbols that mean nothing in this world (control for invention)."""
import json, sys, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
from toe_pass13126_lock import fresh, L


@njit(cache=True)
def meet(S, O, H, i, j, d, m5, m6):
    p = S[i]; q = S[j]; E = Lk = M = C = seven = wall = False
    for c in range(L):
        seven |= p[c] == 7; E |= p[c] == 8; Lk |= p[c] == 9; M |= p[c] == 10; C |= m6 and p[c] == 6; wall |= m5 and q[c] == 5
    if not seven: return 0
    if M and not (O[i] == -1 or O[i] == 9 or H[i, 1] >= L): return 0
    if (Lk or wall) and O[j] != 9 and O[j] != d: return 0
    if C and O[j] == d and H[j, 1] >= L:
        for c in range(L):
            if p[c] != q[c]: S[j] = 0; O[j] = 9; H[j] = 0; return 1
        return 0
    if O[j] == 9: O[j] = d
    a, b = H[j, 0], H[j, 1]
    for c in range(L):
        o = p[c]
        if o == 1: a -= 1
        elif o == 2: a += 1
        elif o == 3: b -= 1
        elif o == 4: b += 1
        elif o == 7:
            if not E: a %= L; b %= L
            if 0 <= a < L and 0 <= b < L: q[b] ^= p[a]
    H[j, 0], H[j, 1] = a, b
    return 0


@njit(cache=True)
def world(S, O, H, side, w, mut, T, seed, m5, m6):
    np.random.seed(seed); N = side * side; pages = 0
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side
        pages += meet(S, O, H, i, j, d, m5, m6)
        if np.random.random() < w: j = np.random.randint(N); S[j] = 0; O[j] = 9; H[j] = 0
        if np.random.random() < mut * L: S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
    return pages / (T * N)


@njit(cache=True)
def clean(x):
    S = np.zeros((2, L), np.int64); O = np.full(2, 9); H = np.zeros((2, 2), np.int64); S[0] = x; O[0] = -1
    for t in range(80):
        meet(S, O, H, 0, 1, 0, False, False)
        if (S[1] == S[0]).all(): return t + 1
    return 0


def families(S): return [(x, n) for x, n in Counter(map(tuple, S.tolist())).most_common(60) if n >= 5 and any(x) and clean(np.array(x))]
BODY = [7, 2, 4] * 4; G = dict(plain=[8, 13, 10] + BODY + [12], wall=[8, 5, 10] + BODY + [12], wallcheck=[8, 5, 10] + BODY + [6], check=[8, 13, 10] + BODY + [6], polite=[8, 9, 10] + BODY + [12], politecheck=[8, 9, 10] + BODY + [6]); side = 40; N = side * side


def one(j):
    kind, g, mut, rounds, m5, m6, s = j; r = np.random.default_rng(s); S, O, H, K = fresh(N); f = r.random(N) < .05; S[f] = G[g]; O[f] = -1; h = []; seen = {}
    for b in range(40):
        p = world(S, O, H, side, .003, mut, rounds // 40, 1000 * s + b, m5, m6); c = families(S); h.append([sum(n for _, n in c) / N, *[sum(n for x, n in c if q in x) / N for q in (5, 6, 9, 8, 10)], float((S[:, 3:15] == BODY).all(1).mean()), float(p)])
    return dict(kind=kind, start=g, errors=mut, rounds=rounds, wall_works=m5, check_works=m6, seed=s, history=h, winners=[[list(map(int, x)), n] for x, n in c[:3]])


if __name__ == "__main__":
    J = [("scan", g, e, 4000, True, True, s) for g in G for e in (1e-5, 3e-5, 1e-4, 3e-4, 1e-3) for s in range(3)]
    J += [("wall?", g, e, 40000, z, False, s) for g in ("polite", "plain") for e in (1e-6, 1e-5) for z in (True, False) for s in range(6)] + [("check?", "wall", e, 40000, True, z, s) for e in (1e-5, 3e-5) for z in (True, False) for s in range(6)] + [("both?", "polite", e, 40000, True, True, s) for e in (1e-5, 3e-5) for s in range(6)] + [("keep?", "wallcheck", 1e-6, 40000, True, z, s) for z in (True, False) for s in range(4)]
    with Pool(5) as P: R = P.map(one, J[::-1], chunksize=1)[::-1]
    json.dump(R, open("data/toe_pass13128_evolve.json", "w"))
    for g in G: print("scan", g, {e: [round(r["history"][-1][0], 2) for r in R if (r["kind"], r["start"], r["errors"]) == ("scan", g, e)] for e in (1e-5, 3e-5, 1e-4, 3e-4, 1e-3)})
    for r in R:
        if r["kind"] != "scan": k = 1 if r["kind"] == "wall?" else 2; b2 = [round(r["history"][b][1], 2) for b in (3, 9, 19, 39)] if r["kind"] == "both?" else ""; print(r["kind"], r["start"], r["errors"], "works" if (r["wall_works"] if k == 1 else r["check_works"]) else "control", r["seed"], "all", [round(r["history"][b][0], 2) for b in (3, 9, 19, 39)], "walls" if b2 else "", b2, "with", [round(r["history"][b][k], 2) for b in (3, 9, 19, 39)], r["winners"][:1])
