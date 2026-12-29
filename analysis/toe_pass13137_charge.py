"""Pass 13137c: charge as a phase from records.
1) 1+1, constant field.  Hop a->b of the wave on ordered events gets the phase theta * (whole number of events in the strip between
   a and b on one side).  Hops have two corner ways (right-mover first / left-mover first).  Claim: they are the two components of
   Dirac's electron in the field:  S = C'/2 (1 + m^2/(2 rho) C')^-1 -> 1/2 1F1(1+iM/E;1;iEuv)  and 1/2 1F1(iM/E;1;iEuv), M = m^2/4.
2) 3+1, any moving charge.  Lienard-Wiechert phase along a path = sum over own moves of d ln(distance) at the last seen tick;
   the received ticks change ln(distance) by the rest, and the sum telescopes: so between two paths with the same ends
   (phase from my own moves) = - (phase from the ticks I receive), exactly, for any number of ticks."""
import json

import mpmath as mp
import numpy as np


def field(M, seed, mt=8.0, e=6.0):
    r = np.random.default_rng(seed)
    U = np.sqrt(2)  # box in u,v; own time of the whole = U, area dt dx = U^2/2 = 1
    u, v = np.sort(r.random(M)) * U, r.random(M) * U
    rho, m, E = float(M), mt / U, e / U**2
    C = (np.triu(np.ones((M, M)), 1) * (v[None] > v[:, None])).astype(float)
    N = np.rint(C @ C) * (C > 0)
    order = np.argsort(v)
    rank = np.argsort(order)
    # H[i,k] = number of events with u-rank < i and v-rank < k
    X = np.zeros((M + 1, M + 1))
    X[np.arange(M) + 1, rank + 1] = 1
    H = X.cumsum(0).cumsum(1)
    ia, ib = np.arange(M)[:, None], np.arange(M)[None]
    strip = lambda iu: H[iu, rank[None]] - H[iu, np.minimum(rank[:, None] + 1, M)]  # events with u below iu and v between a and b
    th = 2 * E / rho
    out = {}
    base = np.exp(-1j * th * strip(np.broadcast_to(ia, (M, M))) * (C > 0))
    n = N[C > 0].astype(int)
    top = int(np.quantile(n, 0.995))
    w = np.bincount(n, minlength=top + 1)[: top + 1]
    for name, iu, a in (("right first", ib, lambda M4: 1 + 1j * M4 / E), ("left first", ia, lambda M4: 1j * M4 / E)):
        Q = C * np.exp(1j * th * strip(np.broadcast_to(iu, (M, M))) * (C > 0))
        S = np.linalg.solve(np.eye(M) + m * m / (2 * rho) * Q, Q) / 2 * base
        y = [np.bincount(n, p[C > 0], minlength=top + 1)[: top + 1] / np.maximum(w, 1) for p in (S.real, S.imag)]
        ed = np.linspace(0, top, 11).astype(int)
        rows = []
        for lo, hi in zip(ed[:-1], ed[1:]):
            z = slice(lo, hi)
            uv = 2 * np.average(np.arange(lo, hi), weights=w[z]) / rho
            ex = complex(mp.hyp1f1(a(m * m / 4), 1, 1j * E * uv)) / 2
            free = float(mp.besselj(0, m * np.sqrt(uv))) / 2
            rows.append([uv, np.average(y[0][z], weights=w[z]), np.average(y[1][z], weights=w[z]), ex.real, ex.imag, free])
        rows = np.array(rows)
        d = np.sqrt(((rows[:, 1:3] - rows[:, 3:5]) ** 2).sum(1).mean())
        c = np.sqrt(((rows[:, 1:3] - np.stack([rows[:, 5], 0 * rows[:, 5]], 1)) ** 2).sum(1).mean())
        out[name] = dict(rows=rows.tolist(), rms_error=float(d), rms_from_free=float(c))
        print("field M", M, name, "rms difference to Dirac in field %.4f, to free wave %.4f" % (d, c))
        print(np.round(rows, 3))
    return out


def loops(ticks, seed):
    """source on an accelerated path; walker on two paths with the same ends; exact null tick reception"""
    K = lambda s: (np.stack([s, 0.3 * np.sin(1.2 * s), 0.2 * np.cos(0.9 * s), 0 * s], -1), np.stack([1 + 0 * s, 0.36 * np.cos(1.2 * s), -0.18 * np.sin(0.9 * s), 0 * s], -1))
    g = np.array([1, -1, -1, -1.0])
    lam = np.linspace(0, 1, 200001)
    ts = np.linspace(-6, 12, 200001)
    xs, us = K(ts)
    us = us / np.sqrt((us * us * g).sum(-1))[:, None]
    tau = np.concatenate([[0], np.cumsum(np.sqrt(((np.diff(xs, axis=0) ** 2) * g).sum(-1)))])
    r = np.random.default_rng(seed)
    tk = np.sort(r.uniform(0, tau[-1], int(ticks * tau[-1])))  # ticks per unit own time, irregular
    st = np.interp(tk, tau, ts)
    xk, uk = K(st)
    uk = uk / np.sqrt((uk * uk * g).sum(-1))[:, None]
    res = []
    for sgn in (1, -1):
        w = np.stack([8 * lam, 2 + 0.5 * lam + sgn * 0.7 * np.sin(np.pi * lam) * 1.0, sgn * 1.1 * np.sin(np.pi * lam), 0.8 * np.sin(2 * np.pi * lam) * sgn], -1)
        # retarded source time by bisection
        lo, hi = np.full(len(lam), -6.0), w[:, 0].copy()
        for _ in range(50):
            c = (lo + hi) / 2
            y = K(c)[0]
            ok = w[:, 0] - y[:, 0] > np.linalg.norm(w[:, 1:] - y[:, 1:], axis=1)
            lo, hi = np.where(ok, c, lo), np.where(ok, hi, c)
        y, uu = K(lo)
        uu = uu / np.sqrt((uu * uu * g).sum(-1))[:, None]
        R = ((w - y) * uu * g).sum(-1)
        dw = np.diff(w, axis=0)
        f = uu / R[:, None]
        LW = (((f[1:] + f[:-1]) / 2) * dw * g).sum()
        k = np.searchsorted(st, lo) - 1  # last tick seen
        d = ((w - xk[k]) * uk[k] * g).sum(-1)
        ch = np.nonzero(np.diff(k))[0] + 1
        dn = ((w[ch] - xk[k[ch - 1]]) * uk[k[ch - 1]] * g).sum(-1)  # distance judged by the old tick at the new place
        marks = np.log(d[ch] / dn).sum()
        own = np.log(dn / d[np.concatenate([[0], ch[:-1]])]).sum() + np.log(d[-1] / d[ch[-1]])
        res.append((LW, own, marks))
    a, b = res
    return [x - y for x, y in zip(a, b)]


if __name__ == "__main__":
    F = {str(M): field(M, 1) for M in (1000, 3000)}
    Z = []
    for t in (3, 10, 100, 1000):
        q = np.array([loops(t, s) for s in range(5)])
        Z.append(dict(ticks=t, lienard_wiechert=float(q[0, 0]), own_moves=q[:, 1].tolist(), marks=q[:, 2].tolist(), worst_sum=float(np.abs(q[:, 1] + q[:, 2]).max())))
        print("ticks per unit", t, "LW %.5f" % q[0, 0], "own", np.round(q[:, 1], 4), "marks", np.round(q[:, 2], 4), "sum", Z[-1]["worst_sum"], flush=True)
    json.dump(dict(field=F, loops=Z), open("../data/toe_pass13137_charge.json", "w"), indent=1)
