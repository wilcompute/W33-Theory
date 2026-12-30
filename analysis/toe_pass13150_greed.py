"""Pass 13150a2: texts that chase entanglement.  Closed list of families (sphere), moves 2-3 / 3-2 (a pair is born or lost).  Goal: mean over places of
(cut pairs of a text with all its partners) / (texts inside)^(2/3); the number of pairs is held near its start, so that only shape can pay.  Goal sign
+1 more, -1 less, 0 chance.  Marks: how many texts lie within 2 and 3 steps, longest way.  usage: greed.py SIGN SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import ConvexHull

if __name__ == "__main__":
    sign, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(seed)
    N = 500
    X = rng.normal(size=(N, 4))
    X /= np.linalg.norm(X, axis=1)[:, None]
    for _ in range(60):
        d = X[:, None] - X[None]
        r = (d**2).sum(2) + np.eye(N)
        X += 0.3 / N * (d / r[..., None] ** 2).sum(1) * N ** (-2 / 3)
        X /= np.linalg.norm(X, axis=1)[:, None]
    T = set(map(lambda t: tuple(sorted(map(int, t))), ConvexHull(X).simplices))
    nb = [dict() for _ in range(N)]  # partner -> number of families round the pair
    tri = {}
    for t in T:
        for a, b in combinations(t, 2):
            nb[a][b] = nb[a].get(b, 0) + 1
            nb[b][a] = nb[b].get(a, 0) + 1
        for x in t:
            tri.setdefault(tuple(y for y in t if y != x), set()).add(x)
    E0 = sum(map(len, nb)) // 2
    E = E0

    def f(x):
        p = len(nb[x])
        s = sum(len(nb[y]) for y in nb[x])
        return (s - p - 2 * (3 * p - 6)) / (1 + p) ** (2 / 3)

    def add(t, k):
        for x in t:
            g = tuple(y for y in t if y != x)
            s = tri.setdefault(g, set())
            s.add(x) if k > 0 else s.discard(x)
            if not s:
                del tri[g]
        for a, b in combinations(t, 2):
            for u, v in ((a, b), (b, a)):
                c = nb[u].get(v, 0) + k
                if c:
                    nb[u][v] = c
                else:
                    del nb[u][v]
        T.add(t) if k > 0 else T.discard(t)

    S = lambda *x: tuple(sorted(x))

    def marks():
        A = np.zeros((N, N), bool)
        for x in range(N):
            A[x, list(nb[x])] = True
        B = np.eye(N, dtype=bool)
        v = []
        while not B.all():
            B = B | (B.astype(np.float32) @ A.astype(np.float32) > 0)
            v.append(float(B.sum(1).mean()))
        return dict(goal=float(np.mean([f(x) for x in range(N)])), within=v[:4], longest=len(v), pairs=E, most_partners=max(map(len, nb)))

    out = dict(sign=sign, seed=seed, texts=N, start=marks(), rows=[])
    print(out["start"])
    L = list(T)
    beta, n = 3.0, 60000
    for it in range(n):
        if it % 2000 == 0:
            L = list(T)
        t = L[rng.integers(len(L))]
        if t not in T:
            continue
        if rng.random() < 0.5:
            k = int(rng.integers(4))
            g = t[:k] + t[k + 1 :]
            a, b = tri[g]
            if b in nb[a]:
                continue
            old, new = [S(a, *g), S(b, *g)], [S(a, b, *p) for p in combinations(g, 2)]
            dE = 1
        else:
            a, b = (t[z] for z in rng.choice(4, 2, replace=False))
            if nb[a][b] != 3:
                continue
            u = [x for x in t if x not in (a, b)]
            c = [y for x in u for y in tri[S(a, b, x)] if y not in t]
            g = S(u[0], u[1], c[0])
            if g in tri or len(set(c)) != 1:
                continue
            old, new = [S(a, b, *p) for p in combinations(g, 2)], [S(a, *g), S(b, *g)]
            dE = -1
        near = {a, b} | set(nb[a]) | set(nb[b])
        q0 = sum(map(f, near))
        for x in old:
            add(x, -1)
        for x in new:
            add(x, 1)
        q1 = sum(map(f, near))
        cost = -sign * beta * (q1 - q0) + 0.02 * ((E + dE - E0) ** 2 - (E - E0) ** 2)
        if cost > 0 and rng.random() > np.exp(-cost):
            for x in new:
                add(x, -1)
            for x in old:
                add(x, 1)
        else:
            E += dE
        if it % (n // 4) == n // 4 - 1:
            out["rows"].append(dict(move=it + 1, **marks()))
            print(out["rows"][-1], flush=True)
    json.dump(out, open(f"../data/toe_pass13150_greed_{sign:g}_{seed}.json", "w"), indent=1)
