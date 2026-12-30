"""Pass 13150e: law of angles and entanglement together make lengths.  Given: only the list of partners of an untidy flat floor.  Among all flat sets of
lengths (gap 2 pi - sum of angles = 0 around every pair) take the one nearest to a guess: equal lengths, counted steps, or entanglement (13149 self).
Then put it into the sea, read again, make flat again, repeat.  usage: both.py SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from toe_pass13147_clock import random_floor
from toe_pass13147_lengths import angles
from toe_pass13149_self import ent

if __name__ == "__main__":
    seed = int(sys.argv[1])
    T, X = random_floor(200, 1.0, seed, 6)
    T = np.sort(T, 1)
    N = len(X)
    E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
    m = len(E)
    i, j = E.T
    ie = np.stack([np.searchsorted(i * N + j, T[:, a] * N + T[:, b]) for a, b in combinations(range(4), 2)], 1)
    d = X[j] - X[i]
    t = np.linalg.norm(d - np.round(d), axis=1)
    t /= t.mean()
    adj = np.eye(N, dtype=bool)
    adj[i, j] = adj[j, i] = True
    balls = [np.where(adj[a])[0] for a in range(N)]

    def gaps(l):
        with np.errstate(invalid="ignore"):
            th = angles(l[ie])
        return 2 * np.pi - np.bincount(ie.ravel(), th.ravel(), m)

    # which pairs go round the box: known from the list alone (closed ways that cannot shrink); taken here from the drawing, any choice is as good
    wind = -np.round(d)
    v4 = np.stack([np.zeros((len(T), 3))] + [np.round(X[T[:, 0]] - X[T[:, k]]) for k in (1, 2, 3)], 1)
    side = np.sign(np.linalg.det((X[T] + v4)[:, 1:] - (X[T] + v4)[:, :1]))
    par = 3 * N + 9
    r_ = np.arange(m)

    def flat(goal):
        """a flat set of lengths = places Y of the texts in a box B (any shape) with no block turned inside out; nearest to the goal"""
        L = np.zeros((N, N))
        L[i, j] = L[j, i] = -1
        L[np.arange(N), np.arange(N)] = -L.sum(1)
        rhs = np.zeros((N, 3))
        np.add.at(rhs, i, wind)
        np.add.at(rhs, j, -wind)
        Y = np.linalg.lstsq(L, rhs, rcond=None)[0]  # every text in the middle of its partners
        z = np.r_[Y.ravel(), np.eye(3).ravel()]
        z *= 1 / np.linalg.norm((Y[j] - Y[i] + wind), axis=1).mean()
        v0 = 0.02

        def res(z):
            Y, B = z[: 3 * N].reshape(N, 3), z[3 * N :].reshape(3, 3)
            e = Y[j] - Y[i] + wind @ B
            l = np.linalg.norm(e, axis=1)
            u = e / l[:, None]
            J = np.zeros((m + len(T), par))
            for x in range(3):
                J[r_, 3 * j + x] += u[:, x]
                J[r_, 3 * i + x] -= u[:, x]
                for y in range(3):
                    J[r_, 3 * N + 3 * y + x] = wind[:, y] * u[:, x]
            q = Y[T] + v4 @ B
            a = q[:, 1:] - q[:, :1]
            vol = side * np.linalg.det(a)
            cr = side[:, None, None] * np.stack([np.cross(a[:, 1], a[:, 2]), np.cross(a[:, 2], a[:, 0]), np.cross(a[:, 0], a[:, 1])], 1)
            bad = vol < v0
            k = np.where(bad)[0]
            w = 30.0
            for c in range(3):
                for x in range(3):
                    J[m + k, 3 * T[k, c + 1] + x] -= w * cr[k, c, x]
                    J[m + k, 3 * T[k, 0] + x] += w * cr[k, c, x]
                    for y in range(3):
                        J[m + k, 3 * N + 3 * y + x] -= w * cr[k, c, x] * (v4[k, c + 1, y] - v4[k, 0, y])
            return np.r_[l - goal, w * np.where(bad, v0 - vol, 0)], J, l, float(vol.min())

        mu = 1e-2
        r, J, l, vm = res(z)
        for it in range(150):
            H = J.T @ J
            s = np.linalg.solve(H + mu * np.eye(par), -J.T @ r)
            r2, J2, l2, v2 = res(z + s)
            if r2 @ r2 < r @ r:
                done = (r @ r - r2 @ r2) < 1e-9 * (r @ r)
                z, r, J, l, vm, mu = z + s, r2, J2, l2, v2, max(mu / 4, 1e-8)
                if done:
                    break
            else:
                mu *= 5
                if mu > 1e8:
                    break
        last["least_block"] = vm
        return l / l.mean(), it

    last = {}
    def sea(w):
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
        y = acc[i, j] / c[i, j]
        return y / y.mean()

    def marks(l):
        g = np.degrees(np.abs(gaps(l)))
        return dict(like=float(np.corrcoef(l, t)[0, 1]) if l.std() > 1e-9 else 0.0, error=float(np.std(l / t) / np.mean(l / t)), gap=float(np.nanmean(g)), torn=int(np.isnan(g).sum()))

    S = np.where(adj, 1.0, 2.0)
    np.fill_diagonal(S, 0)
    out = dict(seed=seed, texts=N, pairs=m, rows=[])

    def note(name, l, it=None):
        out["rows"].append(dict(name=name, steps=it, **marks(l), **(last if it is not None else {})))
        print(out["rows"][-1], flush=True)

    note("equal", np.ones(m))
    e = patch(sea(np.ones(m)))
    for name, goal in (("equal", np.ones(m)), ("steps", patch(S)), ("entanglement", e)):
        l, it = flat(goal)
        note("flat near " + name, l, it)
    l, it = flat(t)
    note("control, flat near truth", l, it)
    l = flat(e)[0]
    for start, l in (("list", l), ("truth", t)):
        for k in range(4):
            q, it = flat(patch(sea(l**-2.0)))
            ch = float(np.abs(q - l).max())
            l = q
            note(f"loop from {start} {k + 1}, change {ch:.4f}", l, it)
    json.dump(out, open(f"../data/toe_pass13150_both_{seed}.json", "w"), indent=1)
