"""Pass 13127c-e: the page law of 13126.
 learn : worlds from random texts; a finished program that solves a task (13116: x, x+y, 2x+y, (2x+y)^x, harder) may exchange its neighbour's page for a blank one with chance B*Q[level].  Control: same chance for all.
 pores : the three aids as symbols (13126), in a rock with pores of b x b places; meetings through a wall happen only with chance leak.  Every pore is emptied now and then (not the open field: a first run emptied that as a whole).
 fixed : dice-born life under a law without random meetings: fixed order of neighbour pairs, own stock of blank pages and dice at every place (what the static state needs)
 injective: every state of a small page model has one predecessor at most"""
import json, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
from toe_pass13116_task import level
from toe_pass13126_lock import step, clean, families, fresh, F, L
Q = np.array([0., .1, .25, .45, .7, 1.])


@njit(cache=True)
def learn(S, O, H, K, side, w, B, mut, T, seed, task, flat, lev):
    np.random.seed(seed); N = side * side; food = 0.; act = 0
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side
        if O[i] == -1 or O[i] == 9 or H[i, 1] >= L:
            if lev[i] < 0: lev[i] = level(S[i])
            q = B * (Q[lev[i]] if task else flat); food += q / B; act += 1
            if np.random.random() < q: S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0; lev[j] = 0
        a = K[j]; step(S, O, H, K, i, j, d, False, 0, 1)
        if K[j] != a: lev[j] = -1
        if np.random.random() < w: j = np.random.randint(N); S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0; lev[j] = 0
        if np.random.random() < mut * L: j = np.random.randint(N); S[j, np.random.randint(L)] = np.random.randint(16); lev[j] = -1
    return food / act


@njit(cache=True)
def pores(S, O, H, K, side, b, leak, w, clear, mut, T, seed, mode):
    np.random.seed(seed); N = side * side
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; u = (x + (d == 0) - (d == 1)) % side; v = (y + (d == 2) - (d == 3)) % side; j = u * side + v
        if (x // b == u // b and y // b == v // b) or np.random.random() < leak: step(S, O, H, K, i, j, d, False, mode, 1)
        if np.random.random() < w: j = np.random.randint(N); S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0
        if np.random.random() < mut * L: S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        if np.random.random() < clear / (b * b):
            x, y = np.random.randint(side // b) * b, np.random.randint(side // b) * b
            for u in range(b):
                for v in range(b): j = (x + u) * side + y + v; S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0


@njit(cache=True)
def fixed(S, O, H, K, side, stock, w, mut, T, t0, seed):
    np.random.seed(seed)                                      # the dice lie ready at every place
    for t in range(t0, t0 + T):
        for lay in range(8):                                  # 4 pairings x 2 directions, always in the same order
            for x in range(side):
                for y in range(side):
                    if (x if lay % 4 < 2 else y) % 2 != lay % 2: continue
                    u, v = ((x + 1) % side, y) if lay % 4 < 2 else (x, (y + 1) % side); i, j = x * side + y, u * side + v
                    if lay < 4: step(S, O, H, K, i, j, 0 if lay % 4 < 2 else 2, False, 0, 1)
                    else: step(S, O, H, K, j, i, 1 if lay % 4 < 2 else 3, False, 0, 1)
        for j in range(side * side):
            if np.random.random() < w and stock[j] > 0: stock[j] -= 1; S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0
            if np.random.random() < mut * L: S[j, np.random.randint(L)] = np.random.randint(16)


@njit(cache=True)
def injective(KM=3, HM=6):
    """2 cells, symbols 0..7; page j = (text 64, cover blank/me/other, heads -HM..HM, step count 0..KM); acts only on (blank, 0 steps, heads 0) or (me, >0 steps)"""
    M = 2 * HM + 1; n = 64 * 3 * M * M * (KM + 1); hits = 0; tested = 0
    for p in range(64):
        P = (p % 8, p // 8); seen = np.zeros(n, np.int64) - 1
        for z in range(n):
            q = [z % 64 % 8, z % 64 // 8]; r = z // 64; o = r % 3; r //= 3; a = r % M - HM; r //= M; b = r % M - HM; k = r // M; ok = True
            if (P[0] == 7 or P[1] == 7) and ((o == 0 and k == 0 and a == 0 and b == 0) or (o == 1 and k > 0)):
                o = 1; k += 1
                for c in P:
                    if c == 1: a -= 1
                    elif c == 2: a += 1
                    elif c == 3: b -= 1
                    elif c == 4: b += 1
                    elif c == 7 and 0 <= a < 2 and 0 <= b < 2: q[b] ^= P[a]
                ok = abs(a) <= HM and abs(b) <= HM and k <= KM
            if not ok: continue
            y = q[0] + 8 * q[1] + 64 * (o + 3 * (a + HM + M * (b + HM + M * k))); tested += 1
            if seen[y] >= 0: hits += 1
            seen[y] = z
    return tested, hits


side = 40; N = side * side


def one(j):
    kind, s = j[0], j[-1]; r = np.random.default_rng(s); S, O, H, K = fresh(N); h = []
    if kind == "injective": a, b = injective(); return dict(kind=kind, states=int(a), collisions=int(b))
    if kind == "learn":
        task, B = j[1], j[2]; S[:] = r.integers(0, 16, S.shape); O[:] = -1; lev = np.full(N, -1)
        for b in range(60):
            f = learn(S, O, H, K, side, .003, B, 3e-5, 200, 1000 * s + b, task, .1, lev); c = families(S, 0, 1); n = np.zeros(6)
            for x, k in c: n[level(np.array(x))] += k / N
            h.append([float(f), *n.tolist()])
        return dict(kind=kind, task=task, B=B, seed=s, history=h, winners=[[list(map(int, x)), k, int(level(np.array(x)))] for x, k in c[:3]])
    if kind == "fixed":
        S[:] = r.integers(0, 16, S.shape); O[:] = -1; st = np.full(N, 60)
        for b in range(30): fixed(S, O, H, K, side, st, .01, 1e-5, 100, 0, 1000 * s + b); c = families(S, 0, 1); h.append(sum(n for _, n in c) / N)
        return dict(kind=kind, seed=s, history=h, stock_left=float(st.mean()), empty=int((st == 0).sum()), winners=[[list(map(int, x)), n, int(np.count_nonzero(x))] for x, n in c[:3]])
    mode, b, leak, clear = j[1:5]; G = F.copy(); G[:3] = 8, 9, 10; f = r.random(N) < .05; S[f] = G; O[f] = -1
    for q in range(40): pores(S, O, H, K, side, b, leak, .003, clear, 1e-4, 100, 1000 * s + q, mode); c = families(S, mode, 1); h.append([sum(n for _, n in c) / N, sum(n for x, n in c if 9 in x and 8 in x) / N])
    return dict(kind=kind, mode="restraint" if mode == 1 else "wall", pore=b, leak=leak, clear=clear, seed=s, history=h)


if __name__ == "__main__":
    J = [("injective", 0)] + [("learn", t, B, s) for B in (.01, .03) for t in (True, False) for s in range(4)] + [("fixed", s) for s in range(4)] + [("pores", m, b, l, c if b < 40 else 0., s) for m in (1, 2) for b, l in ((40, 1.), (8, .01), (4, .01), (4, .001)) for c in (.001,) for s in range(3)]
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13127_page.json", "w")); print(R[0])
    for r in R[1:]:
        if r["kind"] == "learn": print("learn", r["task"], r["B"], r["seed"], [[round(x, 2) for x in r["history"][k]] for k in (9, 29, 59)], r["winners"][:1])
        if r["kind"] == "fixed": print("fixed", [round(x, 2) for x in r["history"][4::5]], r["stock_left"], r["empty"], r["winners"][:1])
    for m in ("restraint", "wall"):
        for b, l in ((40, 1.), (8, .01), (4, .01), (4, .001)): print(m, b, l, [[round(r["history"][k][1], 3) for k in (7, 23, 39)] for r in R if r["kind"] == "pores" and (r["mode"], r["pore"], r["leak"]) == (m, b, l)])
