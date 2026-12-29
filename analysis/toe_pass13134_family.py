"""Pass 13134b2: a space that grows by families.  Start: three texts, all partners.  A child is born to a pair of
partners and becomes the partner of both; a pair has at most two children in common (so pairs make a surface).
A text may have at most n partners; when it has n, its two loose neighbours become partners and its circle is closed.
n = 5, 6, 7, or mixed 5/7, 5/6/7 by chance (average 6).  Read: ball growth around the first texts, and the dimension."""
import json
import sys

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path


def grow(draw, size, seed, front=False):
    r = np.random.default_rng(seed)
    A = [{1, 2}, {0, 2}, {0, 1}]
    lim = [draw(r) for _ in range(3)]
    nx, pv = {0: 1, 1: 2, 2: 0}, {1: 0, 2: 1, 0: 2}
    rim = [0, 1, 2]
    pos = {0: 0, 1: 1, 2: 2}
    closed = False

    def drop(v):
        i = pos.pop(v)
        w = rim.pop()
        if w != v:
            rim[i] = w
            pos[w] = i

    old = 0
    while len(A) < size and not closed:
        if front:  # oldest rim text first
            while old not in pos:
                old += 1
            a = old
        else:
            a = rim[r.integers(len(rim))]
        b = nx[a]
        c = len(A)
        A.append({a, b})
        lim.append(draw(r))
        A[a].add(c)
        A[b].add(c)
        nx[a], pv[c], nx[c], pv[b] = c, a, b, c
        pos[c] = len(rim)
        rim.append(c)
        todo = [a, b]
        while todo:
            v = todo.pop()
            if v not in pos or len(A[v]) < lim[v]:
                continue
            p, q = pv[v], nx[v]
            if len(rim) <= 3:
                closed = True
                break
            if q in A[p]:  # would pinch the surface: leave v open for ever
                continue
            A[p].add(q)
            A[q].add(p)
            nx[p], pv[q] = q, p
            drop(v)
            todo += [p, q]
    return A, len(rim), closed


def study(name, draw, size, seed, front=False):
    A, rim, closed = grow(draw, size, seed, front)
    n = len(A)
    i = np.repeat(np.arange(n), [len(a) for a in A])
    j = np.concatenate([list(a) for a in A])
    M = csr_matrix((np.ones(len(i)), (i, j)), shape=(n, n))
    D = shortest_path(M, unweighted=True, indices=np.arange(min(n, 20)))
    g = np.array([(D <= k).sum(1).mean() for k in range(200)])
    rr = np.array([k for k in range(1, 200) if g[k] < n / 3])
    dim = float(np.polyfit(np.log(rr + 0.5), np.log(g[rr]), 1)[0]) if len(rr) > 2 else None
    late = float(np.log(g[rr[-1]] / g[rr[-1] // 2]) / np.log((rr[-1] + 0.5) / (rr[-1] // 2 + 0.5))) if len(rr) > 3 else None
    out = dict(name=name, oldest_first=front, seed=seed, texts=n, closed=closed, rim=rim, reach=float(D.max()), dim=dim, late_dim=late, balls=g[:12].tolist())
    print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in out.items() if k != "balls"}, np.round(g[1:9], 1), flush=True)
    return out


if __name__ == "__main__":
    R = []
    for s in range(int(sys.argv[1])):
        for front in (False, True):
            for nm, d in (("5", lambda r: 5), ("6", lambda r: 6), ("7", lambda r: 7), ("5 or 7", lambda r: int(r.choice([5, 7]))), ("5 6 6 7", lambda r: int(r.choice([5, 6, 6, 7])))):
                R.append(study(nm, d, 20000, s, front))
    json.dump(R, open("data/toe_pass13134_family.json", "w"), indent=1)
