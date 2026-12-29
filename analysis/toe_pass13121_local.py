"""Pass 13121a,b: evolution at rest with a law between neighbours only, and dice that make themselves.
Theorem.  Every place has its own clock t_x.  Meetings follow a fixed pattern (layer t pairs x with one neighbour).  A link term acts when both
clocks read t:  h = 1/2 (|t,t><t,t| + |t+1,t+1><t+1,t+1|)x1 - 1/2 (|t+1,t+1><t,t| x U_link + h.c.),  U = the soup's meeting rule, dice and pages stored
at the two places.  Psi = sum over all consistent clock readings (cuts) of |cut> x U(cut)|beginning>.  Each h annihilates Psi and h>=0, so Psi is a lowest-energy
state.  (Space-time histories: Breuckmann, Terhal, arXiv:1311.6101; here used with quantum dice and a soup.)
 Wipe rate .26 = 1-exp(-.3), as in 13118b.  With .30 learning vanished in every world (well mixed too): a cliff, kept in the scan.
 a) exact check on a line of cells.   b) soups on a sheet, neighbours only, own pages:  dice fresh, or read from a scrambler: one 64-bit word
 per place, blank at the start, stirred by a reversible neighbour rule for ever; the only chance is the founder amplitude, equal at every place."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13115_soup import L, W, ANC, run
from toe_pass13116_task import level, Q
from toe_pass13118_closed import copiers


def exact(n=5, T=3, q=.3):
    """cells 0,1,2 on a line; gate on (x,x+1) at layer t if x+t even: die 0: x copies to x+1, 1: x+1 copies to x, 2: type flip of x. Founder amplitude at every cell."""
    pr = np.array([.45, .35, .2]); gates = [(x, t) for t in range(T) for x in range(n - 1) if (x + t) % 2 == 0]
    act = lambda x, t: any(g in ((x, t), (x - 1, t)) for g in gates)
    def U(c, d, x, inv=False):
        a, b = c[x], c[x + 1]
        def cp(p, r): return r if p == 0 else (p if r == 0 else (0 if r == p else r))
        if d == 0: b = cp(a, b)
        elif d == 1: a = cp(b, a)
        else: a = {0: 0, 1: 2, 2: 1}[a]
        return c[:x] + (a, b) + c[x + 2:]
    # a place that has no partner in a layer lets its clock pass by a one-place term
    amp = {}; start = [((), 1.)]
    for _ in range(n): start = [(c + (v,), a * w) for c, a in start for v, w in ((0, np.sqrt(1 - q)), (1, np.sqrt(q)))]
    from itertools import product
    first = (0,) * n
    for dice in product(range(3), repeat=len(gates)):
        w = np.sqrt(np.prod(pr[list(dice)])); D = dict(zip(gates, dice))
        for c, a in start:
            seen = {first: c}; st = [first]
            while st:
                k = st.pop(); s = seen[k]
                for k2, s2 in moves(k, s, D, n, T, gates, U):
                    if k2 not in seen: seen[k2] = s2; st.append(k2)
                    else: assert seen[k2] == s2
            for k, s in seen.items(): amp[(k, s, dice)] = amp.get((k, s, dice), 0) + a * w
    out = {}
    for (k, s, dice), a in amp.items():                       # H Psi: forward and backward partner of every term
        D = dict(zip(gates, dice)); back = 0
        for k2, s2 in moves(k, s, D, n, T, gates, U):
            out[(k, s, dice)] = out.get((k, s, dice), 0) + a / 2; out[(k2, s2, dice)] = out.get((k2, s2, dice), 0) - a / 2
        for k2, s2 in moves(k, s, D, n, T, gates, U, back=True):
            out[(k, s, dice)] = out.get((k, s, dice), 0) + a / 2; out[(k2, s2, dice)] = out.get((k2, s2, dice), 0) - a / 2
    cuts = {k for k, _, _ in amp}; prof = {t: [sum(a * a * s.count(v) for (k, s, _), a in amp.items() if k == (t,) * n) for v in (1, 2)] for t in range(T + 1)}
    return dict(cells=n, layers=T, terms=len(amp), cuts=len(cuts), most_uneven=max(max(k) - min(k) for k in cuts), norm_H_Psi=float(np.sqrt(sum(v * v for v in out.values()))), copiers_when_all_clocks_agree=prof)


def moves(k, s, D, n, T, gates, U, back=False):
    r = []
    for x in range(n):
        t = k[x] - back
        if not 0 <= t < T: continue
        if (x, t) in D:
            if k[x + 1] == k[x]: r.append((k[:x] + (k[x] + (-1 if back else 1),) * 2 + k[x + 2:], U(s, D[(x, t)], x)))          # every U is its own inverse
        elif (x - 1, t) not in D: r.append((k[:x] + (k[x] + (-1 if back else 1),) + k[x + 1:], s))
    return r


@njit(cache=True)
def u01(z, salt):
    h = z ^ (np.uint64(salt) * np.uint64(0x9E3779B97F4A7C15)); h ^= h >> np.uint64(31); h *= np.uint64(0xBF58476D1CE4E5B9); h ^= h >> np.uint64(27); h *= np.uint64(0x94D049BB133111EB); h ^= h >> np.uint64(31); return (h >> np.uint64(11)) * (1. / 9007199254740992.)


@njit(cache=True)
def stir(z, a, b):
    x, y = z[a], z[b]; x += y + np.uint64(0x9E3779B97F4A7C15); x = (x << np.uint64(13)) | (x >> np.uint64(51)); y ^= x; y *= np.uint64(0xD6E8FEB86659FD93); y ^= y >> np.uint64(32); x += y; z[a] = x; z[b] = y


@njit(cache=True)
def rnd(own, z, i, salt): return u01(z[i], salt) if own else np.random.random()


@njit(cache=True)
def pair(m, k, t):
    """layer t of the m x m sheet: k-th pair"""
    r, c = divmod(k, m // 2)
    if t % 4 == 0: return r * m + 2 * c, r * m + 2 * c + 1
    if t % 4 == 2: return r * m + 2 * c + 1, r * m + (2 * c + 2) % m
    if t % 4 == 1: return 2 * c * m + r, (2 * c + 1) * m + r
    return (2 * c + 1) * m + r, ((2 * c + 2) % m) * m + r


@njit(cache=True)
def types(m, R, adv, mut, T, own, seed):
    np.random.seed(seed); N = m * m; S = np.zeros(N, np.int64); z = np.zeros(N, np.uint64); left = np.full(N, R); H = np.zeros((T, 3))
    for i in range(N):
        if np.random.random() < .1: S[i] = 1; z[i] = np.uint64(1)
    for t in range(T):
        for k in range(N // 2):
            a, b = pair(m, k, t)
            if rnd(own, z, a, 1) < .5: a, b = b, a
            x, y = S[a], S[b]
            if x == 1 or x == 2:
                if y and left[b] > 0 and rnd(own, z, a, 2) < (.2 + adv if x == 2 else .2): left[b] -= 1; y = 0
                S[b] = x if y == 0 else (0 if y == x else (3 if y != 3 else 3 - x))
            for i in (a, b):
                if rnd(own, z, i, 3) < mut: S[i] = (S[i] + 1 + int(3 * rnd(own, z, i, 4))) % 4
            if own: stir(z, min(a, b), max(a, b))
        H[t, 0] = (S == 1).sum() / N; H[t, 1] = (S == 2).sum() / N; H[t, 2] = left.sum() / N
    return H


@njit(cache=True)
def tasks(S, H, P, ptr, z, m, t0, T, own, wipe, move):
    """genome soup of 13116/13118b, neighbours only; P[x]: the pages of place x"""
    N = m * m; R = P.shape[1]; tp = np.zeros(W, np.int64); h = np.zeros(2, np.int64); lev = np.array([level(S[i]) for i in range(N)])
    for t in range(t0, t0 + T):
        for q in range(move):                                    # wandering: neighbours change places, or not, by a throw
            for k in range(N // 2):
                a, b = pair(m, k, t + q)
                if rnd(own, z, a, 7) < .5: x = S[a].copy(); S[a] = S[b]; S[b] = x; y = H[a]; H[a] = H[b]; H[b] = y; y = lev[a]; lev[a] = lev[b]; lev[b] = y
                if own: stir(z, a, b)
        for k in range(N // 2):
            a, b = pair(m, k, t)
            if rnd(own, z, a, 1) < .5: a, b = b, a
            if ptr[b] < R and rnd(own, z, a, 2) < Q[lev[a]] * 1.: x = P[b, ptr[b]].copy(); P[b, ptr[b]] = S[b]; S[b] = x; ptr[b] += 1
            tp[:L] = S[a]; tp[L:] = S[b]; h[0] = H[a]; h[1] = (H[b] + L) % W; run(tp, h, True); S[a] = tp[:L]; S[b] = tp[L:]; H[a] = h[0]; H[b] = (h[1] - L) % W
            for i in (a, b):
                if ptr[i] < R and rnd(own, z, i, 5) < wipe: x = P[i, ptr[i]].copy(); P[i, ptr[i]] = S[i]; S[i] = x; ptr[i] += 1
                for j in range(L):
                    if rnd(own, z, i, 10 + j) < 1e-3: S[i, j] = (S[i, j] + 1 + int(15 * rnd(own, z, i, 50 + j))) % 16
                lev[i] = level(S[i])
            if own: stir(z, min(a, b), max(a, b))


def one(j):
    if j[0] == "types": _, R, adv, own, s = j; H = types(128, R, adv, 1e-3, 2000, own, s); sh = H[:, 1] / np.maximum(H[:, 0] + H[:, 1], 1e-9); return dict(kind="types", reserve=R, advantage=adv, dice="self-made" if own else "fresh", seed=s, best_share=float(np.convolve(sh, np.ones(20) / 20, "valid").max()), final_share=float(sh[-100:].mean()), pages_last=int((H[:, 2] > .02 * R).sum()), history=[[int(i)] + [float(v) for v in H[i]] for i in np.unique(np.geomspace(1, 1999, 40).astype(int))])
    _, R, own, wipe, move, s = j; m = 32; r = np.random.default_rng(s); N = m * m; S = np.zeros((N, L), np.int64); f = r.random(N) < .05; S[f] = ANC; z = f.astype(np.uint64); P = np.zeros((N, R, L), np.int64); ptr = np.zeros(N, np.int64); H = np.zeros(N, np.int64); out = []; step = 25; seedit(s)
    for b in range(int(3.2 * R) // step):
        tasks(S, H, P, ptr, z, m, b * step, step, own, wipe, move); c = copiers(S); n = c.sum(); out.append([(b + 1) * step, float(n / N), float(c @ np.arange(6) / max(n, 1)), float(1 - ptr.mean() / R)])
    h = np.array(out); ok = h[:, 1] > .03; return dict(kind="tasks", reserve=R, dice="self-made" if own else "fresh", wipe=wipe, moves=move, seed=s, best_skill=float(h[ok, 2].max()) if ok.any() else 0., peak_copiers=float(h[:, 1].max()), final_copiers=float(h[-3:, 1].mean()), history=out)


@njit(cache=True)
def seedit(s): np.random.seed(s)


if __name__ == "__main__":
    ex = [exact(4, 3), exact(5, 3)]; [print(e) for e in ex]
    J = [("tasks", 800, own, .26, mv, s) for mv in (100, 30, 10, 3, 1, 0) for own in (False, True) for s in (1, 2, 3, 4)] + [("tasks", 800, True, w, 0, s) for w in (.15, .2, .3) for s in (1, 2, 3, 4)] + [("tasks", 800, True, .3, 30, s) for s in (1, 2, 3, 4)] + [("types", R, a, own, s) for own in (False, True) for a, R in ((.2, 1), (.2, 10), (.2, 100), (0., 100)) for s in (1, 2, 3)]
    with Pool(7) as p: X = p.map(one, J, chunksize=1)
    json.dump(dict(exact=ex, runs=X), open("data/toe_pass13121_local.json", "w"), indent=1)
    for r in X: r["kind"] == "tasks" and print(*[round(v, 3) if isinstance(v, float) else v for k, v in r.items() if k != "history"])
