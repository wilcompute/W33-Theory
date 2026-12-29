"""Pass 13134c: the light rule in old texts.  Floor of 13133 (neighbour copying, rare events).  Every place holds a
diary of at most m marks.  A mark = (name, step), step = 1 + highest step in the diary at that moment.  Two neighbours
that meet both keep the m marks with the highest steps of the two diaries together.  At each event the diary is kept
('fossil').  The reader gets undated, unplaced fossils: a before b if a's own mark (its highest step) stands in b;
then chains are closed (a before b before c).  Compared with the full past (m = all).
args: KIND SIDE M SEED"""
import json
import sys

import numpy as np
from numba import njit
from toe_pass13132_order import dim


@njit(cache=True)
def sweep(codes, ea, eb, site, M, S, m):
    D = np.full((S, m), -1, np.int32)
    step = np.zeros(M, np.int32)
    foss = np.full((M, m), -1, np.int32)
    buf = np.empty(2 * m, np.int32)
    for c in codes:
        if c >= 0:
            a, b = ea[c], eb[c]
            same = True
            for i in range(m):
                if D[a, i] != D[b, i]:
                    same = False
                    break
            if same:
                continue
            i = j = n = 0
            while n < m and (i < m or j < m):  # both sorted by (step, name) downwards
                x = D[a, i] if i < m else -1
                y = D[b, j] if j < m else -1
                if x < 0 and y < 0:
                    break
                if x == y:
                    buf[n] = x
                    i += 1
                    j += 1
                elif y < 0 or (x >= 0 and (step[x] > step[y] or (step[x] == step[y] and x > y))):
                    buf[n] = x
                    i += 1
                else:
                    buf[n] = y
                    j += 1
                n += 1
            for q in range(m):
                v = buf[q] if q < n else -1
                D[a, q] = v
                D[b, q] = v
        else:
            k = -c - 1
            s = site[k]
            step[k] = 1 + (step[D[s, 0]] if D[s, 0] >= 0 else 0)
            for q in range(m - 1, 0, -1):
                D[s, q] = D[s, q - 1]
            D[s, 0] = k
            foss[k] = D[s]
    return foss, step


@njit(cache=True)
def close(R, o):
    for k in o:
        for a in range(len(R)):
            if R[a, k]:
                R[a] |= R[k]
    return R


def floor(kind, side, M, seed):
    rng = np.random.default_rng(seed)
    if kind == "line":
        S = side
        E = np.array([(i, (i + 1) % S) for i in range(S)])
        c, d = 1.0, 1
        P = np.arange(S)[:, None]
    else:
        S = side * side
        ix = np.arange(S).reshape(side, side)
        E = np.concatenate([np.stack([ix.ravel(), np.roll(ix, -1, a).ravel()], 1) for a in (0, 1)])
        c, d = 2.25, 2
        P = np.stack(np.unravel_index(np.arange(S), (side, side)), 1)
    T = 0.45 * side / c
    n = rng.poisson(len(E) * T)
    te = np.sort(rng.random(M) * T)
    codes = np.concatenate([rng.integers(0, len(E), n), -(np.arange(M) + 1)])
    codes = codes[np.argsort(np.concatenate([rng.random(n) * T, te]), kind="stable")]
    return S, E, rng.integers(0, S, M), codes, te, T, P, d, c


if __name__ == "__main__":
    kind, side, M, seed = sys.argv[1], *map(int, sys.argv[2:])
    S, E, site, codes, te, T, P, d, c = floor(kind, side, M, seed)
    full = None
    out = []
    mid = None
    for m in (M // 2, 64, 32, 16, 8, 4, 2):
        F, step = sweep(codes, E[:, 0], E[:, 1], site, M, S, m)
        R = np.zeros((M, M), bool)
        b, q = np.nonzero(F >= 0)
        R[F[b, q], b] = True
        np.fill_diagonal(R, False)
        direct = int(R.sum())
        R = close(R, np.argsort(step))
        if full is None:
            full = R.copy()
            past = full.sum(0).max()
            # events inside one causal diamond, for the dimension
            n2 = full.astype(np.float32) @ full.astype(np.float32)
            a, z = np.unravel_index((n2 * full).argmax(), n2.shape)
            mid = np.nonzero(full[a] & full[:, z])[0]
        r = dict(kind=kind, side=side, M=M, seed=seed, marks=m, largest_past=int(past), direct=direct / full.sum(), found=float((R & full).sum() / full.sum()), false=float((R & ~full).sum() / max(R.sum(), 1)), dimension=dim(max(1e-3, 2 * R[np.ix_(mid, mid)].sum() / len(mid) / (len(mid) - 1))), true_dimension=d + 1)
        out.append(r)
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
    json.dump(out, open(f"data/toe_pass13134_diary_{kind}_{seed}.json", "w"), indent=1)
