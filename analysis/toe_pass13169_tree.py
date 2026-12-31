"""Pass 13169 A: why should the short exchanges form a tetrahedron?
1. family trees: five places that descend from one; an exchange between two takes as long as the way to their common ancestor.  All shapes of trees with
   five leaves, chances under equal splitting (Yule).  Exchange of level k has odds x^k (x=1/2: the clock of the other track).  Winner = most faithful of 103 laws, length noted.
2. geometry: five points at random in d dimensions; are the six shortest of the ten distances a tetrahedron?
3. feedback: exchanges that keep the ruling law get short."""
import json
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np
from toe_pass13166_rivals import union
from toe_pass13165_gates import closure, kind
from incidence import pentagram, edges
R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64); P, w0, tet = union(); n = P.shape[1]; ix = {e: i for i, e in enumerate(edges)}
FAM = lambda z: "SU(3)^3" if z < 40 else "SU(6)xSU(2)" if z < 76 else "SO(10)"


def change(level, x=.5):
    w = x ** np.array(level, float); w /= w.sum(); lv = np.array(level); mu = np.zeros(n)
    for z in range(n):
        a = {y: sum(np.sqrt(w[(P[:, z] == y) & (lv == g)]).sum() ** 2 for g in set(level)) for y in set(P[:, z])}; mu[z] = 1 - a.get(z, 0) / sum(a.values())
    return mu


def best(level, x=.5):
    mu = change(level, x); m = mu.min(); return m, sorted({FAM(z) for z in range(n) if mu[z] < m + 1e-9}), [int(z) for z in range(n) if mu[z] < m + 1e-9]


def trees():
    """ranked binary trees by splitting; level of a pair = order of its last common split (5 leaves: 4 splits); returns {levels: chance}"""
    out = defaultdict(Fr)
    def rec(blocks, lv, p, t):
        if t == 4: out[tuple(lv)] += p; return
        k = len(blocks)                                        # run forward: 1 block of leaves, Yule: forward split uniform among lineages is the same as backward joining of a random pair
        for a, b in combinations(range(k), 2):
            l2 = list(lv)
            for i in blocks[a]:
                for j in blocks[b]: l2[ix[tuple(sorted((i, j)))]] = t
            rec([c for q, c in enumerate(blocks) if q not in (a, b)] + [blocks[a] + blocks[b]], l2, p / Fr(k * (k - 1), 2), t + 1)
    rec([(i,) for i in range(5)], [0] * 10, Fr(1), 0); return out


if __name__ == "__main__":
    T = trees(); res = {}
    two = Counter(); rows = Counter(); full = Counter()
    for lv, p in T.items():
        top = max(lv); L2 = [int(v == top) for v in lv]; k = (10 - sum(L2), sum(L2)); m, f, _ = best(L2); two[(k, kind(closure(R[[i for i in range(10) if not L2[i]]])), "/".join(f), round(m, 5))] += p
        m, f, z = best(lv); full[("/".join(f))] += p
    res["oldest_split_only"] = [dict(short_long=k[0], law_of_short=k[1], winner=k[2], change=k[3], chance=float(v)) for k, v in two.items()]; res["all_levels_x_half"] = {k: float(v) for k, v in full.items()}
    for x in (.7, .3, .1):
        c = Counter()
        for lv, p in list(T.items()): c["/".join(best(lv, x)[1])] += p
        res[f"all_levels_x_{x}"] = {k: float(v) for k, v in c.items()}
    r = np.random.default_rng(0); geo = {}
    for d in (1, 2, 3, 4, 8):
        X = r.normal(size=(20000, 5, d)); D = np.stack([np.linalg.norm(X[:, a] - X[:, b], axis=1) for a, b in edges], 1); o = np.argsort(D, 1)[:, :6]; deg = np.zeros((len(X), 5), int)
        for a, (i, j) in enumerate(edges): h = (o == a).any(1); deg[h, i] += 1; deg[h, j] += 1
        geo[d] = float((np.sort(deg, 1) == [0, 3, 3, 3, 3]).all(1).mean())
    res["six_shortest_are_tetrahedron"] = geo; res["by_chance"] = 5 / 210
    fb = {}
    for a, b in ((0, 40), (40, 76), (76, 103)):
        for z in range(a, b):
            keep = P[:, z] == z; lv = [int(not k) for k in keep]; mu = change(lv); fb.setdefault((FAM(z), int(keep.sum())), []).append((round(float(mu[z]), 4), bool(mu[z] < mu.min() + 1e-9)))
    res["feedback"] = [dict(family=k[0], exchanges_that_keep_it=k[1], laws=len(v), change=sorted({q[0] for q in v}), rules_itself=sum(q[1] for q in v)) for k, v in sorted(fb.items())]
    json.dump(res, open("../data/toe_pass13169_tree.json", "w"), indent=1)
    for k, v in res.items(): print(k, v if not isinstance(v, list) else ""); [print("   ", q) for q in (v if isinstance(v, list) else [])]
