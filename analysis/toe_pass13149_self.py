"""Pass 13149d: lengths from entanglement alone.  Given: only the list of partners of an untidy flat floor (true lengths hidden, used for marking).
A field without mass lives on the list; its pair pull is w = 1/l^p.  Shared information I ~ 1/r^4, so distance = I^(-1/4), read directly for partners, or
from the best flat drawing of every text with all its partners ("patch").  Put the lengths back into w, repeat until they rest; start from equal lengths
and from the true ones.  Marks: likeness to the hidden lengths, and mean gap |2 pi - sum of angles| around the pairs (0 = flat, no tearing).
usage: self.py SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from toe_pass13147_clock import random_floor
from toe_pass13147_lengths import angles

ent = lambda v: (v + 0.5) * np.log(v + 0.5) - np.where(v > 0.5 + 1e-13, (v - 0.5) * np.log(np.maximum(v - 0.5, 1e-300)), 0)

if __name__ == "__main__":
    seed = int(sys.argv[1])
    T, X = random_floor(500, 1.0, seed, 6)
    T = np.sort(T, 1)
    N = len(X)
    E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
    i, j = E.T
    key = i * N + j
    ie = np.stack([np.searchsorted(key, T[:, a] * N + T[:, b]) for a, b in combinations(range(4), 2)], 1)
    d = X[j] - X[i]
    t = np.linalg.norm(d - np.round(d), axis=1)
    t /= t.mean()
    adj = np.eye(N, dtype=bool)
    adj[i, j] = adj[j, i] = True
    balls = [np.where(adj[a])[0] for a in range(N)]

    def read(w):
        W = np.zeros((N, N))
        W[i, j] = W[j, i] = -w / w.mean()
        W[np.arange(N), np.arange(N)] = -W.sum(1)
        w2, U = np.linalg.eigh(W + 1e-3 * np.eye(N))
        A, B = (U * (0.5 / np.sqrt(w2))) @ U.T, (U * (0.5 * np.sqrt(w2))) @ U.T
        a, b = np.diag(A), np.diag(B)
        s = ent(np.sqrt(a * b))
        tr = a[:, None] * b[:, None] + a[None] * b[None] + 2 * A * B
        de = (np.outer(a, a) - A**2) * (np.outer(b, b) - B**2)
        z = np.sqrt(np.maximum(tr**2 / 4 - de, 0))
        inf = s[:, None] + s[None] - ent(np.sqrt(tr / 2 + z)) - ent(np.sqrt(np.maximum(tr / 2 - z, 0.25)))
        np.fill_diagonal(inf, 1)
        D = np.maximum(inf, 1e-15) ** -0.25
        np.fill_diagonal(D, 0)
        return D

    def patch(D):
        acc, c = np.zeros((N, N)), np.zeros((N, N))
        for b in balls:
            J = np.eye(len(b)) - 1 / len(b)
            w, v = np.linalg.eigh(-J @ D[np.ix_(b, b)] ** 2 @ J / 2)
            x = v[:, -3:] * np.sqrt(np.maximum(w[-3:], 0))
            acc[np.ix_(b, b)] += np.linalg.norm(x[:, None] - x[None], axis=2)
            c[np.ix_(b, b)] += 1
        return acc[i, j] / c[i, j]

    def marks(l):
        with np.errstate(invalid="ignore"):
            th = angles((l / l.mean())[ie])
        bad = np.isnan(th).any(1)  # six lengths that close no block at all
        gap = 2 * np.pi - np.bincount(ie.ravel(), np.nan_to_num(th).ravel(), len(E))
        ok = np.bincount(ie.ravel(), np.repeat(bad, 6), len(E)) == 0
        return dict(impossible=float(bad.mean()), like=float(np.corrcoef(l, t)[0, 1]) if l.std() > 1e-9 else 0.0, error=float(np.std(l / t) / np.mean(l / t)), spread=float(l.std() / l.mean()), gap=float(np.degrees(np.abs(gap[ok]).mean())))

    # rule without entanglement: partners at distance 1, partners of partners at distance x
    counts = []
    for x in (1.3, 1.5, 1.7, 2.0):
        S = np.where(adj, 1.0, x)
        np.fill_diagonal(S, 0)
        l = patch(S)
        counts.append(dict(x=x, **marks(l / l.mean())))
        print("counting steps", counts[-1])
    out = dict(seed=seed, texts=N, equal=marks(np.ones(len(E))), truth=marks(t), counting=counts, runs=[])
    print(out["equal"], out["truth"])
    for mode in ("direct", "patch"):
        for p in (0, 1, 2):
            ends = []
            for st in ("equal", "truth"):
                l = np.ones(len(E)) if st == "equal" else t.copy()
                for it in range(25):
                    D = read(l**-p)
                    new = D[i, j] if mode == "direct" else patch(D)
                    new = new / new.mean()
                    if it == 0:
                        one = marks(new)
                    ch = float(abs(new - l).max())
                    if ch < 1e-5:
                        break
                    l = np.sqrt(l * new)
                ends.append(l)
                out["runs"].append(dict(read=mode, p=p, start=st, one_step=one, end=marks(l), steps=it + 1, change=ch))
                r = out["runs"][-1]
                print(mode, p, st, it + 1, round(ch, 5), {k: round(v, 3) for k, v in one.items()}, {k: round(v, 3) for k, v in r["end"].items()}, flush=True)
            out["runs"][-1]["ends_differ"] = float(np.std(ends[0] - ends[1]))
    json.dump(out, open(f"../data/toe_pass13149_self_{seed}.json", "w"), indent=1)
