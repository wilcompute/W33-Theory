"""Pass 13117a: programs set each other's tasks (reversible soup, food = blank partner).

Law (reversible, simpler than 13116): a program acts on its partner; every 9 XORs the whole genome onto it; 11..15 act
on numbers (r0=x, r1=y, r2=0) as in 13116, now mod 2^16; other letters do nothing.
A program's answer is the function left in r2.  Program a may eat b (b is blanked, then written) if a passes through
b's answer on the way to its own, different answer: a can do what b does, and more.  No outside target exists.
Each round it faces K = 16 programs drawn from the soup; one win earns a blank partner.  (First version: only its own
partner could be eaten; that gave food in 0.2-0.4% of meetings and no effect.)
Control: same amount of food, epoch by epoch, regardless of skill.  Skill counted among working copiers only.
"""
import json, sys, numpy as np
from numba import njit
from multiprocessing import Pool
M = 65535; BG = 0.3; K = 16
XY = np.array([[3, 40009], [51234, 7], [777, 12345], [60001, 33333]])


@njit(cache=True)
def path(g, out):
    """hashes of r2 after every change; returns number of steps that gave a new value"""
    v = np.zeros((4, 3), np.int64); n = 0; last = 0
    for k in range(4): v[k, 0], v[k, 1] = XY[k]
    for o in g:
        if o < 11: continue
        h = 0
        for k in range(4):
            if o == 11: v[k, 2] = (v[k, 2] + v[k, 0]) & M
            elif o == 12: v[k, 2] = (v[k, 2] + v[k, 1]) & M
            elif o == 13: v[k, 2] ^= v[k, 0]
            elif o == 14: v[k, 0] = (v[k, 0] + v[k, 1]) & M
            else: v[k, 1] = (v[k, 1] + v[k, 0]) & M
            h = (h * 1000003 + v[k, 2] + (1 if v[k, 2] else 0)) & 0x3FFFFFFFFFFF
        if h != last: out[n] = h; n += 1; last = h
    return n


@njit(cache=True)
def eats(A, na, B, nb):
    if nb == 0 or na == 0 or A[na - 1] == B[nb - 1]: return False
    for i in range(na - 1):
        if A[i] == B[nb - 1]: return True
    return False


@njit(cache=True)
def world(S, task, yoke, mut, epochs, seed):
    np.random.seed(seed); N, L = S.shape; P = np.zeros((N, L), np.int64); n = np.zeros(N, np.int64); qs = np.zeros(epochs)
    for i in range(N): n[i] = path(S[i], P[i])
    for e in range(epochs):
        p = np.random.permutation(N); tot = 0
        for k in range(N // 2):
            a, b = p[2 * k], p[2 * k + 1]
            win = False
            if task:
                for _ in range(K):
                    o = np.random.randint(N)
                    if n[o] and eats(P[a], n[a], P[o], n[o]): win = True; break
            else: win = np.random.random() < yoke[e]
            if win: S[b] = 0; tot += 1
            c = 0
            for o in S[a]: c += o == 9
            if c & 1: S[b] ^= S[a]; n[b] = path(S[b], P[b])
        qs[e] = tot / (N // 2)
        for _ in range(np.random.poisson(BG * N)): i = np.random.randint(N); S[i] = 0; n[i] = 0
        for _ in range(np.random.poisson(mut * N * L)): i = np.random.randint(N); S[i, np.random.randint(L)] = np.random.randint(16); n[i] = path(S[i], P[i])
    return qs


def copiers(S, least=2):
    u, c = np.unique(S[((S == 9).sum(1) & 1) == 1], axis=0, return_counts=True); k = c >= least; return u[k], c[k]
def info(g): o = np.zeros(len(g), np.int64); n = path(g, o); return o, n
def beat(X, cx, Y, cy, rng, m=20000):
    if not len(X) or not len(Y): return None
    A = [info(g) for g in X]; B = [info(g) for g in Y]; i = rng.choice(len(X), m, p=cx / cx.sum()); j = rng.choice(len(Y), m, p=cy / cy.sum()); return float(np.mean([eats(*A[a], *B[b]) for a, b in zip(i, j)]))


def one(job):
    L, seed, epochs, N = job; out = dict(L=L, seed=seed); yoke = np.zeros(epochs); E = epochs // 10
    for task in (True, False):
        rng = np.random.default_rng(seed); S = np.zeros((N, L), np.int64); S[:N // 20, 0] = 9; S[N // 20:N // 10] = rng.integers(0, 16, (N // 10 - N // 20, L)); qs = []; H = []; snap = []; seen = set()
        for b in range(10):
            qs.append(world(S, task, yoke[b * E:(b + 1) * E], 5e-4, E, seed * 100 + b)); u, c = copiers(S); I = [info(g) for g in u]; f = [int(o[n - 1]) if n else 0 for o, n in I]; seen |= set(f)
            H.append(dict(copiers=float(c.sum() / N), mean_steps=float(np.average([n for _, n in I], weights=c)) if len(u) else 0., most=max((n for _, n in I), default=0), functions=len(set(f)), functions_so_far=len(seen))); snap.append((u, c))
        if task: yoke = np.concatenate(qs)
        r2 = np.random.default_rng(1); pick = (1, 3, 5, 7, 9)
        out["task" if task else "control"] = dict(food=float(np.concatenate(qs)[-2 * E:].mean()), history=H, eats_matrix=[[beat(*snap[i], *snap[j], r2, 4000) for j in pick] for i in pick])
    return out


if __name__ == "__main__":
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else 3000; J = [(L, s, ep, 4096) for L in (32, 16, 8) for s in (1, 2, 3)]
    with Pool(4) as p: R = p.map(one, J, chunksize=1)
    json.dump(dict(epochs=ep, runs=R), open("data/toe_pass13117_race.json", "w"), indent=1)
    for r in R:
        for k in ("task", "control"): h = r[k]["history"]; m = r[k]["eats_matrix"]; print(r["L"], r["seed"], k, "food %.3f" % r[k]["food"], "copiers %.3f" % h[-1]["copiers"], "steps", [round(x["mean_steps"], 1) for x in h], "functions", h[-1]["functions"], h[-1]["functions_so_far"], "late eats early", m[-1][0], "early eats late", m[0][-1])
