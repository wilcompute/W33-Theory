"""Pass 13153f: why did the world with 12 births blow up (L854)?  Same births and swaps as tents.py (same dice).  For the finished list: one thin layer of curved blocks (tick .01 at t = .3).
Link of the two sides of the layer = - inertia / tick.  Its nonzero part has pairs - 4 N + 10 members, one per wave.  A wave with inertia of the wrong sign runs away at any tick.
'swaps' = list as tents.py left it; 'finished' = partner swaps carried on until no fifth text lies in the ball of a family (hull).   usage: inertia.py"""
import json
from itertools import combinations

import numpy as np
from scipy.spatial import ConvexHull
from toe_pass13151_curved import ETA, P4, second
from toe_pass13151_rule import sphere
from toe_pass13152_tents import Front


def grow(seed, dt, rounds, births, flips=4):
    Y, T = sphere(120, seed)
    T = np.sort(T, 1)
    E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
    f = Front(Y, T, 0.0, np.zeros((len(E), 10)), E, 10)
    f.kick, f.dt = 0.05, dt
    rng, made = np.random.default_rng(seed), 0
    for r in range(rounds):
        for v in rng.permutation(len(f.Y)):
            f.t[v] = (r + 1) * dt
            f.Z[v] = np.r_[np.sinh(f.t[v]), np.cosh(f.t[v]) * f.Y[v]]
        if made < births:
            for _ in range(min(births // max(1, rounds // 2) + 1, births - made)):
                q = sorted(f.T)[rng.integers(len(f.T))]
                f.birth(q, rng)
                made += 1
                k = 0
                for tr in combinations(q, 3):
                    if k < flips and f.flip(tr, "straight", rng):
                        k += 1
    return np.array(f.Y), np.array(sorted(f.T))


def inertia(Y, T, t0=0.3, tick=0.01):
    N = len(Y)
    T = np.sort(T, 1)
    E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
    m, key = len(E), {tuple(e): k for k, e in enumerate(E.tolist())}
    Z = np.r_[np.c_[np.full(N, np.sinh(t0)), np.cosh(t0) * Y], np.c_[np.full(N, np.sinh(t0 + tick)), np.cosh(t0 + tick) * Y]]
    VV, ids = [], []
    for t in T.tolist():
        for c in range(4):
            v = [(t[i], 0) for i in range(c + 1)] + [(t[i], 1) for i in range(c, 4)]
            VV.append([p + N * s for p, s in v])
            r = []
            for a, b in P4:
                (p, s), (q, u) = v[a], v[b]
                r.append(2 * m + p if p == q else key[p, q] + (0 if (s, u) == (0, 0) else m if s == 1 else 2 * m + N))
            ids.append(r)
    VV, ids = np.array(VV), np.array(ids)
    h = second(np.einsum("bic,c,bjc->bij", Z[VV], ETA, Z[VV]))
    H = np.zeros((3 * m + N,) * 2)
    np.add.at(H, (ids[:, :, None].repeat(10, 2), ids[:, None].repeat(10, 1)), h)
    s = slice(2 * m, None)
    Q = H[: 2 * m, : 2 * m] - H[: 2 * m, s] @ np.linalg.pinv((H[s, s] + H[s, s].T) / 2, rcond=1e-11, hermitian=True) @ H[s, : 2 * m]
    z = np.linalg.eigvalsh((H[s, s] + H[s, s].T) / 2)
    z = z[abs(z) > 1e-9 * abs(z).max()]
    C = -(Q[:m, m:] + Q[:m, m:].T) / 2 * tick
    e, v = np.linalg.eigh(C)
    n = m - 4 * N + 10
    o = np.argsort(-abs(e))[:n]
    lo = o[np.argmin(e[o])]
    w = np.argsort(-abs(v[:, lo]))[:6]
    return dict(inner=[int((z < 0).sum()), int((z > 0).sum())], texts=N, pairs=m, waves=n, wrong_sign=int((e[o] < 0).sum()), least=float(e[o].min()), usual=float(np.median(e[o])), next_after=float(np.sort(-abs(e))[n]), where=[E[k].tolist() for k in w])


if __name__ == "__main__":
    out = []
    for name, a in (("tidy", None), ("calm 6 births", (1, 0.04, 12, 6)), ("calm 12 births", (2, 0.01, 12, 12)), ("blow-up 12 births", (2, 0.01, 20, 12))):
        if a is None:
            Y, T = sphere(120, 1)
        else:
            Y, T = grow(*a)
        rows = [("swaps", T)] + ([("finished", ConvexHull(Y).simplices)] if a else [])
        for kind, t in rows:
            q = inertia(Y, t)
            out.append(dict(world=name, partners=kind, **q))
            print(out[-1], flush=True)
    json.dump(out, open("../data/toe_pass13153_inertia.json", "w"), indent=1)
