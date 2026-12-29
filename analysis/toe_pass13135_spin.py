"""Pass 13135a: spin from order alone (2+1).  Event x and three later events y1 < y2 < y3.  The number of events between
two events gives their own time, tau ~ N^(1/3); all constants cancel in
   cosh(eta_ij) = (tau_i^2 + tau_j^2 - tau_ij^2) / (2 tau_i tau_j)        (rapidity between directions x->yi, x->yj).
A frame carried x-direction 1 -> 2 -> 3 -> 1 without twisting comes back turned by the area A of the hyperbolic triangle
(Wigner turn).  A vector turns by A, spin 1/2 by A/2.  A is computed from six counts and compared with the true one.
Order: neighbour copying on a square floor, control exact cone.  args: SIDE M SEED"""
import json
import sys

import numpy as np
from toe_pass13133_cone import sweep


def diamond(side, M, seed, c0=2.33):
    """as cone.net for the square floor, but all M kept events lie inside one light diamond"""
    rng = np.random.default_rng(seed)
    S = side * side
    ix = np.arange(S).reshape(side, side)
    E = np.concatenate([np.stack([ix.ravel(), np.roll(ix, -1, a).ravel()], 1) for a in (0, 1)])
    T = 0.9 * side / c0
    q = rng.random((40 * M, 3))
    t, xy = q[:, 0] * T, (q[:, 1:] - 0.5) * side
    z = np.nonzero(np.hypot(*xy.T) < c0 * np.minimum(t, T - t))[0][:M]
    t, xy = t[z], np.floor(xy[z]).astype(int)
    o = np.argsort(t)
    t, xy = t[o], xy[o]
    site = ((xy + side // 2) % side) @ np.array([side, 1])
    n = rng.poisson(len(E) * T)
    codes = np.concatenate([rng.integers(0, len(E), n), -(np.arange(M) + 1)])
    codes = codes[np.argsort(np.concatenate([rng.random(n) * T, t]))]
    past = sweep(codes, 0, E[:, 0], E[:, 1], site, M, S, (M + 63) // 64)
    R = np.unpackbits(past.view(np.uint8), axis=1, bitorder="little")[:, :M].astype(bool).T
    dx = (xy[None] - xy[:, None]).astype(np.float32)
    return R, t[None] - t[:, None], dx, T, 2


def area(ch):
    e = np.arccosh(ch)  # eta12, eta13, eta23
    a, b, c = np.cosh(e).T
    sa, sb, sc = np.sinh(e).T
    ang = [(b * c - a) / (sb * sc), (a * c - b) / (sa * sc), (a * b - c) / (sa * sb)]
    ok = np.all([np.abs(z) <= 1 for z in ang], 0)
    return np.where(ok, np.pi - sum(np.arccos(np.clip(z, -1, 1)) for z in ang), np.nan)


def cosh3(t1, t2, t3, t12, t13, t23):
    return np.stack([(t1**2 + t2**2 - t12**2) / (2 * t1 * t2), (t1**2 + t3**2 - t13**2) / (2 * t1 * t3), (t2**2 + t3**2 - t23**2) / (2 * t2 * t3)], 1)


def study(side, M, seed, nmin=25, want=200000):
    R, dt, dx, T, d = diamond(side, M, seed)
    r = np.sqrt((dx**2).sum(-1))
    up = dt > 0
    cs = np.linspace(2.0, 2.5, 51)
    sp = np.where(up, r / np.where(up, dt, 1), np.inf)
    c = cs[np.argmin([(R & (sp > q)).sum() + (~R & (sp <= q)).sum() for q in cs])]
    out = dict(side=side, M=M, seed=seed, speed=float(c))
    for name, C in (("copied", R), ("exact", up & (sp <= c))):
        F = C.astype(np.float32)
        N = F @ F * C
        big = N >= nmin
        rng = np.random.default_rng(seed)
        kids = [np.nonzero(b)[0] for b in big]
        good = [i for i in range(M) if len(kids[i])]
        Q = []
        for _ in range(want):
            x = good[rng.integers(len(good))]
            h = [x]
            for _ in range(3):
                k = kids[h[-1]]
                if len(k) == 0:
                    break
                h.append(k[rng.integers(len(k))])
            if len(h) == 4:
                Q.append(h)
        Q = np.array(Q)
        Q = np.unique(Q, axis=0)
        x, a, b, e = Q.T
        pairs = ((x, a), (x, b), (x, e), (a, b), (a, e), (b, e))
        t = [(N[i, j] + 1) ** (1 / 3) for i, j in pairs]
        s = [np.sqrt(np.maximum((c * dt[i, j]) ** 2 - r[i, j] ** 2, 1e-9)) for i, j in pairs]
        ce, tr = cosh3(*t), cosh3(*s)
        ok = (ce > 1).all(1)
        A = np.full(len(Q), np.nan)
        A[ok] = area(ce[ok])
        B = area(np.maximum(tr, 1 + 1e-9))
        v = r[x, e] / dt[x, e] / c  # speed against the floor
        res = dict(tested=len(Q), defined=float(np.isfinite(A).mean()), rows=[])
        for lo, hi in ((0, 0.05), (0.05, 0.15), (0.15, 0.3), (0.3, 0.6), (0.6, 1.2)):
            z = (B >= lo) & (B < hi)
            g = z & np.isfinite(A)
            if g.sum() > 30:
                res["rows"].append([float(B[g].mean()), float(A[g].mean()), float(np.abs(A[g] - B[g]).mean()), int(g.sum()), float(g.sum() / z.sum())])
        g = np.isfinite(A) & np.isfinite(B)
        res["corr"] = float(np.corrcoef(A[g], B[g])[0, 1])
        res["mean_signless_error"] = float(np.abs(A[g] - B[g]).mean())
        res["half_turn_overlap"] = float(np.cos((A[g] - B[g]) / 2).mean())
        res["by_speed"] = [[lo, float((A - B)[g & (v >= lo) & (v < hi)].mean()), float(np.abs(A - B)[g & (v >= lo) & (v < hi)].mean()), int((g & (v >= lo) & (v < hi)).sum())] for lo, hi in ((0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8))]
        out[name] = res
        print(name, "tested", res["tested"], "defined %.2f corr %.2f err %.3f overlap %.4f" % (res["defined"], res["corr"], res["mean_signless_error"], res["half_turn_overlap"]), "true/meas", [[round(v, 3) for v in q] for q in res["rows"]], "by speed", [[round(v, 3) for v in q] for q in res["by_speed"]], flush=True)
    json.dump(out, open(f"data/toe_pass13135_spin_{side}_{M}_{seed}.json", "w"), indent=1)


if __name__ == "__main__":
    study(*map(int, sys.argv[1:4]))
