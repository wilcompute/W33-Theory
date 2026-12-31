"""Pass 13163e: can a failing birth be foreseen?   Same worlds as 13162_births; every attempt is written down with what could be known beforehand:
 bulge of the family, its largest and smallest side, its volume, how early the newborn is, how uneven the numbers c are, age differences of the four, partners of the four, loudest frequency.
usage: wise.py run SEED SECONDS   |   wise.py learn"""
import glob
import importlib
import json
import os
import sys

import numpy as np

NAMES = ["bulge", "largest side", "smallest side", "volume", "uneven numbers", "age difference", "partners", "refused before", "texts"]


def run(seed, limit):
    import toe_pass13162_births  # noqa: F401  compiled geometry: must come first, the exact routine wraps it

    M = importlib.import_module("toe_pass13160_level")
    L, log, before = M.L, [], {}
    W = type(L.make(1, 0.005, 5, None))
    grow = W.grow

    def noted(f, q, c):
        family, q = q, list(q)
        Z = np.array([f.Z[u] for u in q])
        Y = Z[:, 1:] / np.linalg.norm(Z[:, 1:], axis=1)[:, None]
        t = np.array([f.t[u] for u in q])
        s = Z.sum(0)
        d = np.arccos(np.clip(Y @ Y.T, -1, 1))[np.triu_indices(4, 1)]
        k = tuple(sorted(int(u) for u in q))
        log.append([float(np.arctanh(min(0.999999, s[0] / np.linalg.norm(s[1:]))) - t.max()), float(d.max()), float(d.min()), float(abs(np.linalg.det(Y)) / 6), float(np.max(c) - np.min(c)), float(np.ptp(t)), float(np.mean([sum(u in p for p in f.T) for u in q])), float(before.get(k, 0)), float(len(f.Y)), 0.0])
        before[k] = before.get(k, 0) + 1
        return grow(f, family, c)

    W.grow = noted

    def top(f):
        w, bad = M.top(f)
        if log and not bad:
            log[-1][-1] = 1.0
        if len(log) % 5 == 0:
            json.dump(dict(names=NAMES, seed=seed, rows=log), open(f"../data/toe_pass13163_wise_{seed}.json", "w"))
        return w, bad

    L.PASS, L.top = "13163_noted", top
    L.small(5, seed, 3.0, limit, float(os.environ.get("LAG", 0.1)))
    json.dump(dict(names=NAMES, seed=seed, rows=log), open(f"../data/toe_pass13163_wise_{seed}.json", "w"))


def rank(p, y):
    """chance that a good birth gets a higher mark than a bad one"""
    a, b = p[y > 0], p[y == 0]
    return float(((a[:, None] > b).mean() + (a[:, None] == b).mean() / 2)) if len(a) and len(b) else float("nan")


def fair(p, x):
    """the same, but only attempts made while the world had the same number of texts are compared"""
    y, n, a, b = x[:, -1], x[:, -2], 0.0, 0
    for k in np.unique(n):
        g, h = p[(n == k) & (y > 0)], p[(n == k) & (y == 0)]
        a += (g[:, None] > h).sum() + (g[:, None] == h).sum() / 2
        b += len(g) * len(h)
    return float(a / b)


def learn():
    X = [np.array(json.load(open(f))["rows"]) for f in sorted(glob.glob("../data/toe_pass13163_wise_[0-9]*.json"))]
    out = dict(attempts=[len(x) for x in X], good=[int(x[:, -1].sum()) for x in X], single={}, others=[])
    A = np.concatenate(X)
    for k, n in enumerate(NAMES):
        out["single"][n] = float(np.mean([fair(x[:, k], x) for x in X]))
    for k in range(len(X)):  # learn on the other worlds, mark this one
        T = np.concatenate([x for j, x in enumerate(X) if j != k])
        m, s = T[:, :-1].mean(0), T[:, :-1].std(0) + 1e-9
        F = lambda x: np.c_[np.ones(len(x)), (x[:, :-1] - m) / s, ((x[:, :-1] - m) / s) ** 2]
        w, G, y = np.zeros(2 * len(NAMES) + 1), F(T), T[:, -1]
        for _ in range(60):
            p = 1 / (1 + np.exp(-np.clip(G @ w, -30, 30)))
            w += np.linalg.solve((G * (p * (1 - p))[:, None]).T @ G + 3 * np.eye(len(w)), G.T @ (y - p) - 3 * w)
        z = F(X[k]) @ w
        late = X[k][:, -2] >= 14  # where the time goes
        o = np.flatnonzero(late)[np.argsort(z[late])]
        half = o[: len(o) // 2]
        out["others"].append(dict(rank=rank(z, X[k][:, -1]), fair=fair(z, X[k]), late_attempts=int(late.sum()), late_good=int(X[k][late, -1].sum()), good_lost_if_worst_half_skipped=float(X[k][half, -1].sum() / max(1, X[k][late, -1].sum()))))
    print(json.dumps(out, indent=1))
    json.dump(out, open("../data/toe_pass13163_foresee.json", "w"), indent=1)


if __name__ == "__main__":
    run(int(sys.argv[2]), float(sys.argv[3])) if sys.argv[1] == "run" else learn()
