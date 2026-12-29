"""Pass 13122b,d: a living world run backwards; the first copier; the cliff.
Law of 13121b, neighbours only, self-made dice.  Repair of a gap found by the other track (Life v0.6): with a page counter that STOPS at an empty store, two
pasts can share one future.  Here the counter never stops: every throw that asks for a page moves it on, and a page is exchanged only while the counter points into the store.
Counts of life are the same as before, and now each meeting is a permutation (the counter is a number modulo 2^63; finite runs never wrap).  `back` is its inverse.
 a) world forward T rounds, then backward: is the first moment recovered, symbol by symbol?
 b) beginning without any copier: every place blank, plus one fair coin in its stirring word.
 c) wipe rate scan from a plain copier and from an evolved one (level 5): where does learning stop, where does holding on to skill stop?"""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13115_soup import L, W, ANC, run
from toe_pass13116_task import level, Q
from toe_pass13118_closed import copiers
from toe_pass13121_local import pair, stir, u01
C = np.uint64(0x9E3779B97F4A7C15); K = np.uint64(0xD6E8FEB86659FD93); KI = np.uint64(pow(0xD6E8FEB86659FD93, -1, 2**64))


@njit(cache=True)
def unstir(z, a, b):
    x, y = z[a], z[b]; x -= y; y ^= y >> np.uint64(32); y *= KI; y ^= x; x = (x >> np.uint64(13)) | (x << np.uint64(51)); x -= y + C; z[a] = x; z[b] = y


@njit(cache=True)
def page(S, P, ptr, i, d):
    if d < 0: ptr[i] -= 1
    if ptr[i] < P.shape[1]: x = P[i, ptr[i]].copy(); P[i, ptr[i]] = S[i]; S[i] = x
    if d > 0: ptr[i] += 1


@njit(cache=True)
def meet(S, H, a, b, s):
    tp = np.zeros(W, np.int64); h = np.zeros(2, np.int64); tp[:L] = S[a]; tp[L:] = S[b]; h[0] = H[a]; h[1] = (H[b] + L) % W; run(tp, h, True, s); S[a] = tp[:L]; S[b] = tp[L:]; H[a] = h[0]; H[b] = (h[1] - L) % W


@njit(cache=True)
def forth(S, H, P, ptr, z, m, t0, T, wipe, mut):
    N = m * m; lev = np.array([level(S[i]) for i in range(N)])
    for t in range(t0, t0 + T):
        for k in range(N // 2):
            a, b = pair(m, k, t); lo, hi = min(a, b), max(a, b)
            if u01(z[a], 1) < .5: a, b = b, a
            if u01(z[a], 2) < Q[lev[a]]: page(S, P, ptr, b, 1)
            meet(S, H, a, b, 1)
            for i in (a, b):
                if u01(z[i], 5) < wipe: page(S, P, ptr, i, 1)
                for j in range(L):
                    if u01(z[i], 10 + j) < mut: S[i, j] = (S[i, j] + 1 + int(15 * u01(z[i], 50 + j))) % 16
                lev[i] = level(S[i])
            stir(z, lo, hi)


@njit(cache=True)
def back(S, H, P, ptr, z, m, t0, T, wipe, mut):
    N = m * m
    for t in range(t0 + T - 1, t0 - 1, -1):
        for k in range(N // 2 - 1, -1, -1):
            a, b = pair(m, k, t); unstir(z, min(a, b), max(a, b))
            if u01(z[a], 1) < .5: a, b = b, a
            for i in (b, a):
                for j in range(L):
                    if u01(z[i], 10 + j) < mut: S[i, j] = (S[i, j] - 1 - int(15 * u01(z[i], 50 + j))) % 16
                if u01(z[i], 5) < wipe: page(S, P, ptr, i, -1)
            meet(S, H, a, b, -1)
            if u01(z[a], 2) < Q[level(S[a])]: page(S, P, ptr, b, -1)


def one(j):
    kind, R, wipe, seed, founder, T = j; m = 32; N = m * m; r = np.random.default_rng(seed); S = np.zeros((N, L), np.int64); f = r.random(N) < (.5 if kind == "coin" else .05)
    if kind != "coin": S[f] = founder
    z = f.astype(np.uint64); P = np.zeros((N, R, L), np.int64); ptr = np.zeros(N, np.int64); H = np.zeros(N, np.int64); S0, z0 = S.copy(), z.copy(); out = []; step = 40; champ = None
    for b in range(T // step):
        forth(S, H, P, ptr, z, m, b * step, step, wipe, 1e-3); c = copiers(S); n = c.sum(); out.append([(b + 1) * step, float(n / N), float(c @ np.arange(6) / max(n, 1)), float((ptr < R).mean())])
        if kind == "champion" and c[5] > .2 * N:
            u, q = np.unique(S, axis=0, return_counts=True); champ = next(u[i].tolist() for i in np.argsort(-q) if level(u[i]) == 5 and (u[i] == 9).any()); break
    h = np.array(out); ok = h[:, 1] > .03; res = dict(kind=kind, wipe=wipe, seed=seed, rounds=len(out) * step, first_copiers=float(h[ok, 0][0]) if ok.any() else None, best_skill=float(h[ok, 2].max()) if ok.any() else 0., late_skill=float(h[-10:, 2].mean()), late_copiers=float(h[-10:, 1].mean()), final_copiers=float(h[-1, 1]), counter_past_store=bool((ptr > R).any()), history=out)
    if champ: res["champion"] = champ
    if kind in ("coin", "film"):
        distinct = len(np.unique(S, axis=0)); back(S, H, P, ptr, z, m, 0, len(out) * step, wipe, 1e-3); res.update(strings_at_end=distinct, start_recovered=bool((S == S0).all() and (z == z0).all() and not P.any() and not ptr.any() and not H.any()))
    return res


if __name__ == "__main__":
    ch = one(("champion", 800, .2, 1, ANC, 2560)); g = np.array(ch["champion"]); print("champion", ch["champion"], "at", ch["rounds"])
    J = [("coin", 800, .2, s, None, 2600) for s in range(1, 7)] + [("film", 100, .2, s, ANC, 600) for s in (1, 2)] + [(k, 800, w, s, f, 1800) for k, f in (("plain", ANC), ("skilled", g)) for w in (.2, .22, .24, .26, .28, .3, .32, .34) for s in (1, 2, 3, 4)]
    with Pool(7) as p: R = p.map(one, J, chunksize=1)
    json.dump([ch] + R, open("data/toe_pass13122_film.json", "w"), indent=1)
    for r in R[:8]: print(r["kind"], r["seed"], "first copiers", r["first_copiers"], "best", round(r["best_skill"], 2), "final copiers", round(r["final_copiers"], 3), "counter past store", r["counter_past_store"], "RECOVERED", r["start_recovered"], r["strings_at_end"])
    for k in ("plain", "skilled"):
        for w in (.2, .22, .24, .26, .28, .3, .32, .34): q = [r for r in R if r["kind"] == k and r["wipe"] == w]; print(k, w, "best", [round(r["best_skill"], 1) for r in q], "late", [round(r["late_skill"], 1) for r in q], "copiers", [round(r["late_copiers"], 2) for r in q])
