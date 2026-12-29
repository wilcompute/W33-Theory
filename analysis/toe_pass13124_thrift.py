"""Pass 13124d: thrift among programs under a law that never erases (world of 13122: sheet, neighbours, own dice, page counters that never stop).
New: when the dice order that a place be cleared and its partner carries the mark TIDY (symbol 12 in the last cell), then in half of the cases, chosen by the dice, the place is cleared by un-copying against the partner:
equal -> blank, blank -> equal (its own inverse), without using a page (anything else stays).  Otherwise a page is used as before.
(A first version used a page whenever un-copying was impossible.  Both ways can leave the same blank: that law forgets, and the backward run failed.)  Control mark 13 has no effect.  Both are inherited."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13115_soup import L, W, ANC, fertile
from toe_pass13116_task import level, Q
from toe_pass13121_local import pair, stir, u01
from toe_pass13122_film import page, meet, unstir
from toe_pass13118_closed import copiers


@njit(cache=True)
def clear(S, P, ptr, i, o, d, z):
    if S[o, L - 1] == 12 and u01(z[i], 6) < .5:
        e = True; b = True
        for k in range(L): e &= S[i, k] == S[o, k]; b &= S[i, k] == 0
        if e: S[i] = 0; return
        if b: S[i] = S[o]
        return
    page(S, P, ptr, i, d)


@njit(cache=True)
def forth(S, H, P, ptr, z, m, t0, T, wipe, mut):
    N = m * m
    for t in range(t0, t0 + T):
        for k in range(N // 2):
            a, b = pair(m, k, t); lo, hi = min(a, b), max(a, b)
            if u01(z[a], 1) < .5: a, b = b, a
            if u01(z[a], 2) < Q[level(S[a])]: page(S, P, ptr, b, 1)
            meet(S, H, a, b, 1)
            for i, o in ((a, b), (b, a)):
                if u01(z[i], 5) < wipe: clear(S, P, ptr, i, o, 1, z)
                for j in range(L):
                    if u01(z[i], 10 + j) < mut: S[i, j] = (S[i, j] + 1 + int(15 * u01(z[i], 50 + j))) % 16
            stir(z, lo, hi)


@njit(cache=True)
def back(S, H, P, ptr, z, m, t0, T, wipe, mut):
    N = m * m
    for t in range(t0 + T - 1, t0 - 1, -1):
        for k in range(N // 2 - 1, -1, -1):
            a, b = pair(m, k, t); unstir(z, min(a, b), max(a, b))
            if u01(z[a], 1) < .5: a, b = b, a
            for i, o in ((b, a), (a, b)):
                for j in range(L):
                    if u01(z[i], 10 + j) < mut: S[i, j] = (S[i, j] - 1 - int(15 * u01(z[i], 50 + j))) % 16
                if u01(z[i], 5) < wipe: clear(S, P, ptr, i, o, -1, z)
            meet(S, H, a, b, -1)
            if u01(z[a], 2) < Q[level(S[a])]: page(S, P, ptr, b, -1)


def world(mode, R, seed, m=32):
    N = m * m; r = np.random.default_rng(seed); S = np.zeros((N, L), np.int64); f = r.random(N) < .1; S[f] = ANC; g = r.random(N) < .5; S[f, L - 1] = np.where(g[f], 12, 13) if mode == "contest" else (12 if mode == "tidy" else 13)
    return S, np.zeros(N, np.int64), np.zeros((N, R, L), np.int64), np.zeros(N, np.int64), r.integers(0, 2**63, N).astype(np.uint64)


def living(S):
    """copiers by test (any place of the copying symbol), and their mean skill"""
    c = copiers(S); n = c.sum(0) if c.ndim == 1 else c.sum(); w = np.zeros(len(S), bool)
    for i in np.nonzero((S == 9).any(1))[0]: w[i] = fertile(S[i], True) > 0
    return w, float(c @ np.arange(6) / max(n, 1))


def one(j):
    mode, R, wipe, seed = j; m = 32; N = m * m; S, H, P, ptr, z = world(mode, R, seed); start = (S.copy(), z.copy()); h = []; step = 25; T = 0
    while T < 1200:
        forth(S, H, P, ptr, z, m, T, step, wipe, 1e-3); T += step; c, sk = living(S); h.append([T, float((c & (S[:, -1] == 12)).mean()), float((c & (S[:, -1] == 13)).mean()), float((ptr < R).mean()), float(c.mean()), float(sk)])
        if h[-1][4] < .01: break
    a = np.array(h); f = a[a[:, 4] > .05]; k = f[:, 1:3].sum(1) > .02; f = f[k]
    out = dict(mode=mode, pages=R, wipe=wipe, seed=seed, died=T if a[-1, 4] < .01 else None, mean_copiers=float(a[:, 4].mean()), best_skill=float(a[a[:, 4] > .03, 5].max()), tidy_share_last=float((f[-4:, 1] / f[-4:, 1:3].sum(1)).mean()) if len(f) else None, last_round_with_marks=float(f[-1, 0]) if len(f) else 0., history=h)
    if seed == 1: back(S, H, P, ptr, z, m, 0, T, wipe, 1e-3); out["start_recovered"] = bool((S == start[0]).all() and (z == start[1]).all() and not P.any() and not ptr.any())
    return out


if __name__ == "__main__":
    J = [(k, 400, .2, s) for k, n in (("tidy", 9), ("plain", 9), ("contest", 17)) for s in range(1, n)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13124_thrift.json", "w"), indent=1)
    for k in ("tidy", "plain", "contest"): q = [r for r in R if r["mode"] == k]; print(k, "died", [r["died"] for r in q], "copiers", [round(r["mean_copiers"], 2) for r in q], "skill", [round(r["best_skill"], 1) for r in q], "tidy share", [None if r["tidy_share_last"] is None else round(r["tidy_share_last"], 2) for r in q], "until", [r["last_round_with_marks"] for r in q])
    print("recovered", [r["start_recovered"] for r in R if "start_recovered" in r])
