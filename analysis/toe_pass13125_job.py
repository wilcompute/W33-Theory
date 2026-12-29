"""Pass 13125d: a copier that stays on the job.  As 13124e (one run per meeting, no loop), but heads can walk off the page:
 circle: heads go round the 16 cells (13124e; a finished copy is undone);  line: heads run over all whole numbers, off the page nothing is written (still reversible);
 look: line + writes only into empty cells (costs one blank record per refused write, so not free under a law that never erases).
wait: a program that reaches an empty cell of its own text stops there and goes on at the next meeting (an unfinished copy waits until its text has arrived).
mark: a program acts only when its last cell is filled, so an unfinished copy stays quiet.
Heads pointing to a cleared place start afresh.  Founder: k copying triples + 4 cells of payload that does nothing."""
import json, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
L = 16; NAMES = ("circle", "line", "look", "line+wait", "look+wait", "line+mark", "look+mark")


@njit(cache=True)
def act(p, q, a, b, mode):
    mode = mode - 4 if mode >= 5 else mode; ref = 0; wait = mode >= 3; mode = mode - 2 if wait else mode                 # 3: line+wait, 4: look+wait
    for i in range(L):
        o = p[i]
        if o == 1: a -= 1
        elif o == 2: a += 1
        elif o == 3: b -= 1
        elif o == 4: b += 1
        elif o == 7:
            if mode == 0: a %= L; b %= L
            if wait and 0 <= a < L and p[a] == 0: break
            if 0 <= a < L and 0 <= b < L and p[a]:
                if mode == 2 and q[b]: ref += 1
                else: q[b] ^= p[a]
    return a, b, ref


@njit(cache=True)
def run(S, H, m, wipe, mut, T, seed, mode):
    np.random.seed(seed); N = m * m; ref = 0
    for t in range(T):
        for _ in range(N):
            i = np.random.randint(N); d = np.random.randint(4); x, y = i // m, i % m; j = ((x + (d == 0) - (d == 1)) % m) * m + (y + (d == 2) - (d == 3)) % m
            if mode >= 5 and S[i, L - 1] == 0: continue
            H[i, d, 0], H[i, d, 1], c = act(S[i], S[j], H[i, d, 0], H[i, d, 1], mode); ref += c
        for _ in range(np.random.poisson(mut * N * L)): S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        for _ in range(np.random.poisson(wipe * N)):
            i = np.random.randint(N); S[i] = 0; H[i] = 0; x, y = i // m, i % m
            for d in range(4): H[((x - (d == 0) + (d == 1)) % m) * m + (y - (d == 2) + (d == 3)) % m, d] = 0
    return ref


def clean(p, mode):
    p = np.array(p); q = np.zeros(L, np.int64); a = b = 0
    for t in range(1, 65):
        a, b, _ = act(p, q, a, b, mode)
        if (q == p).all(): return t
    return 0


def one(j):
    mode, k, wipe, s = j; m = 40; N = m * m; p = np.zeros(L, np.int64); p[:3 * k] = [7, 2, 4] * k; p[12:] = [13, 11, 14, 12]
    if not k: p[:] = 0
    r = np.random.default_rng(s); S = np.zeros((N, L), np.int64); S[r.random(N) < .05] = p; H = np.zeros((N, 4, 2), np.int64); ref = 0
    for b in range(20): ref += run(S, H, m, wipe, 1e-5 if k else 1e-4, 100, 1000 * s + b, mode)
    c = [(x, n) for x, n in Counter(map(tuple, S.tolist())).most_common(40) if n >= 5 and any(x) and clean(x, mode)]
    return dict(mode=NAMES[mode], triples=k, wipe=wipe, seed=s, payload=float((S[:, 12:] == p[12:]).all(1).mean()) if k else None, exact=float((S == p).all(1).mean()) if k else None, copiers=sum(n for _, n in c) / N, refused_per_place_round=ref / N / 2000, winners=[[list(map(int, x)), n, clean(x, mode)] for x, n in c[:2]])


if __name__ == "__main__":
    J = [(q, k, w, s) for q in range(7) for k in (1, 2, 4) for w in (.003, .01, .03, .1) for s in (1, 2, 3)] + [(q, 0, w, s) for q in (1, 2, 5, 6) for w in (.01, .03) for s in (1, 2)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13125_job.json", "w"), indent=1)
    for q in NAMES:
        for k in (1, 2, 4): print(q, k, {w: [(round(r["exact"], 2), round(r["payload"], 2)) for r in R if (r["mode"], r["triples"], r["wipe"]) == (q, k, w)] for w in (.003, .01, .03, .1)})
    print("blank", [(r["mode"], r["wipe"], round(r["copiers"], 2), r["winners"][:1]) for r in R if not r["triples"]]); print("refused", {q: round(float(np.mean([r["refused_per_place_round"] for r in R if r["mode"] == q])), 3) for q in NAMES})
