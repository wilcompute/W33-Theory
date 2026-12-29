"""Pass 13133a: light cones from copying alone.

(1) exact line: copies run left and right, every meeting becomes a kept record with
    chance q-weights (geometric).  Longest chain is q(m+n)+2 sqrt(q m n) over (1-q)
    (Johansson 2000).  With t=m+n, x=m-n:  own time = [q t + sqrt(q) sqrt(t^2-x^2)]/(1-q).
(2) places on a grid or thrown at random, neighbours meet at random times and each takes
    over all marks of the other.  No light rule.  M rare events leave a mark.
    Order: a before b when the place of b holds the mark of a at b's time.
usage: cone.py line | cone.py net KIND SIDE M SEED [RADIUS OF PASTS off]
"""
import json
import sys

import numpy as np
from numba import njit
from scipy.spatial import cKDTree


@njit(cache=True)
def lpp(q, n, seed):
    np.random.seed(seed)
    G = np.zeros((n + 1, n + 1))
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            w = np.random.geometric(1 - q) - 1
            G[i, j] = max(G[i - 1, j], G[i, j - 1]) + w
    return G


def line():
    out = []
    for q in (0.5, 0.1, 0.01, 0.001):
        n = 3000 if q > 0.005 else 6000
        G = lpp(q, n, 1)
        t = n  # m+n = t
        vs = np.array([0, 0.3, 0.6, 0.8, 0.95])
        r = [G[int(round(t * (1 + v) / 2)), int(round(t * (1 - v) / 2))] for v in vs]
        r = np.array(r) / r[0]
        s = np.sqrt(1 - vs**2)
        ex = (q + np.sqrt(q) * s) / (q + np.sqrt(q))
        out.append(
            dict(
                q=q,
                v=vs.tolist(),
                measured=r.tolist(),
                exact=ex.tolist(),
                moving_clock=s.tolist(),
            )
        )
        print(q, np.round(r, 3), np.round(ex, 3), np.round(s, 3))
    return out


@njit(cache=True)
def sweep(ci, order_ev, ea, eb, site, M, S, W):
    """ci: codes in time order; code>=0 contact edge; code<0 marked event -(k+1)"""
    have = np.zeros((S, W), np.uint64)
    past = np.zeros((M, W), np.uint64)
    one = np.uint64(1)
    for c in ci:
        if c >= 0:
            a, b = ea[c], eb[c]
            for w in range(W):
                x = have[a, w] | have[b, w]
                have[a, w] = x
                have[b, w] = x
        else:
            k = -c - 1
            s = site[k]
            for w in range(W):
                past[k, w] = have[s, w]
            have[s, k >> 6] |= one << np.uint64(k & 63)
    return past


def net(kind, side, M, seed):
    rng = np.random.default_rng(seed)
    if kind == "line":
        S, d = side, 1
        P = np.arange(S)[:, None].astype(float)
        E = np.array([(i, (i + 1) % S) for i in range(S)])
    elif kind == "grid":
        S, d = side * side, 2
        P = np.array([(i, j) for i in range(side) for j in range(side)], float)
        ix = np.arange(S).reshape(side, side)
        E = np.concatenate(
            [
                np.stack([ix.ravel(), np.roll(ix, -1, a).ravel()], 1)
                for a in (0, 1)
            ]
        )
    elif kind == "cube":
        S, d = side**3, 3
        ix = np.arange(S).reshape((side,) * 3)
        P = np.stack(np.unravel_index(np.arange(S), (side,) * 3), 1).astype(float)
        E = np.concatenate([np.stack([ix.ravel(), np.roll(ix, -1, a).ravel()], 1) for a in range(3)])
    else:
        S, d = side * side, 2
        P = rng.random((S, 2)) * side
        E = cKDTree(P, boxsize=side).query_pairs(1.6, output_type="ndarray")
    # speed guess, enough time for a mark to cross 0.45 of the world
    c0 = dict(line=1.0, grid=2.2, random=5.0, cube=3.2)[kind]
    T = 0.45 * side / c0
    nc = rng.poisson(len(E) * T)
    e = rng.integers(0, len(E), nc)
    tc = rng.random(nc) * T
    te = np.sort(rng.random(M) * T)
    site = rng.integers(0, S, M)
    codes = np.concatenate([e, -(np.arange(M) + 1)])
    codes = codes[np.argsort(np.concatenate([tc, te]))]
    W = (M + 63) // 64
    past = sweep(codes, 0, E[:, 0], E[:, 1], site, M, S, W)
    R = (
        np.unpackbits(past.view(np.uint8), axis=1, bitorder="little")[:, :M]
        .astype(bool)
        .T
    )  # R[a,b]: a before b
    dx = P[site][None] - P[site][:, None]
    dx -= side * np.round(dx / side)
    dt = te[None] - te[:, None]
    return R, dt, dx, T, d


@njit(cache=True)
def chains(R, step):
    M = len(R)
    L = np.zeros((M, M), np.int32)
    for a in range(0, M, step):
        for b in range(a + 1, M):
            if R[a, b]:
                m = 0
                for k in range(a + 1, b):
                    if R[k, b] and L[a, k] > m:
                        m = L[a, k]
                L[a, b] = m + 1
    return L


def study(kind, side, M, seed):
    R, dt, dx, T, d = net(kind, side, M, seed)
    r = np.sqrt((dx**2).sum(-1))
    up = dt > 0
    # best single speed: cone that agrees with most pairs
    cs = np.linspace(0.5, 12, 1151) if kind != "line" else np.linspace(0.5, 2, 301)
    sp = np.where(up, r / np.where(up, dt, 1), np.inf)
    lim = up & (dt < 0.999 * T)
    x, rel = sp[lim], R[lim]
    o = np.argsort(x)
    # errors(c) = related pairs with x>c + unrelated with x<=c
    cr = np.concatenate([[0], np.cumsum(rel[o])])
    cu = np.concatenate([[0], np.cumsum(~rel[o])])
    k = np.searchsorted(x[o], cs)
    err = (cr[-1] - cr[k]) + cu[k]
    i = err.argmin()
    c = cs[i]
    wrong = err[i] / rel.sum()
    # direction dependence of the front: speed at which half the pairs are linked
    iso = {}
    if d == 2:
        ang = np.degrees(np.arctan2(np.abs(dx[..., 1]), np.abs(dx[..., 0])))
        ang = np.minimum(ang, 90 - ang)
        for nm, lo, hi in (("along", 0, 10), ("diagonal", 35, 45)):
            z = lim & (ang >= lo) & (ang < hi) & (dt > 0.3 * T)
            xx, rr = sp[z], R[z]
            oo = np.argsort(xx)
            a1 = np.concatenate([[0], np.cumsum(rr[oo])])
            a2 = np.concatenate([[0], np.cumsum(~rr[oo])])
            kk = np.searchsorted(xx[oo], cs)
            iso[nm] = float(cs[((a1[-1] - a1[kk]) + a2[kk]).argmin()])
    step = max(1, M // 500)
    L = chains(R, step)
    own = up & (r <= c * dt)  # control: the same events, exact cone
    L0 = chains(own, step)
    # own time against moving-clock law at fixed dt window
    z = up & (dt > 0.6 * T) & (dt < 0.8 * T) & R
    z[np.arange(M) % step != 0] = False
    v = r / np.where(up, dt, 1) / c
    y = L / np.where(up, dt, 1)
    bins = [(0, 0.15), (0.25, 0.35), (0.55, 0.65), (0.75, 0.85), (0.9, 0.97)]
    tab = []
    for lo, hi in bins:
        q = z & (v >= lo) & (v < hi)
        q0 = q & own
        tab.append((float(np.sqrt(1 - v[q] ** 2).mean()), float(y[q].mean()), float((L0 / np.where(up, dt, 1))[q0].mean())))
    f = [(a / tab[0][0], b / tab[0][1], e / tab[0][2]) for a, b, e in tab]
    # number of events between two, power against own interval
    n2 = R.astype(np.float32) @ R.astype(np.float32)
    s = np.sqrt(np.clip((c * dt) ** 2 - r**2, 0, None))
    q = z & (n2 > 5) & (s > 0)
    pw = np.polyfit(np.log(s[q]), np.log(n2[q]), 1)[0]
    # observers: events between two events at equal own interval, at rest and moving
    s0 = 0.55 * c * T
    near = lim & R & (np.abs(s / s0 - 1) < 0.1)
    base = [n2[near & (v >= a) & (v < b)] / s[near & (v >= a) & (v < b)] ** (d + 1) for a, b in ((0, 0.25), (0.35, 0.5), (0.5, 0.65), (0.65, 0.78))]
    boost = [float(b.mean() / base[0].mean()) for b in base]
    res = dict(
        boost=boost,
        kind=kind, side=side, M=M, seed=seed, speed=float(c), wrong=float(wrong),
        front=iso, moving_clock=[a[0] for a in f], measured=[a[1] for a in f], exact_cone=[a[2] for a in f], chain_ratio=tab[0][1] / tab[0][2],
        between_power=float(pw), true_power=d + 1,
    )
    print(json.dumps({k: (np.round(v, 3).tolist() if isinstance(v, list) else v) for k, v in res.items()}), flush=True)
    return res


if __name__ == "__main__":
    if sys.argv[1] == "line":
        json.dump(line(), open("data/toe_pass13133_cone_line.json", "w"), indent=1)
    else:
        k, side, M, s = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        r = study(k, side, M, s)
        json.dump(r, open(f"data/toe_pass13133_cone_{k}_{side}_{M}_{s}.json", "w"), indent=1)
