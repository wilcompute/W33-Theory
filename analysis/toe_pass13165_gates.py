"""Pass 13165 B: which forces survive when only some of the ten exchange gates act.

Ten roots of E6 sit on the ten edges of K5: inner product 1 iff the edges are disjoint
(other track, record_gluing_20261231).  For every subset of gates: the closed root system it
generates, and how the 27 falls apart under the group of its reflections.
"""
import json, os, sys
from collections import Counter
from itertools import combinations
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("entropy_constraint_20261231", "record_gluing_20261231", "exchange_volume_20261231"):
    sys.path.insert(0, os.path.join(HERE, "rocky_toe_replays", p))


def closure(R):
    S = {tuple(r) for r in R} | {tuple(-r) for r in R}
    while True:
        A = np.array(sorted(S))
        ip = A @ A.T // 4
        new = set(S)
        for i in range(len(A)):
            new |= set(map(tuple, A - ip[i][:, None] * A[i]))
        if new == S:
            return A
        S = new


def kind(A):
    """name of a simply laced root system"""
    G = abs(A @ A.T // 4) > 0
    left, names = set(range(len(A))), []
    while left:
        c = {min(left)}
        while True:
            n = set(np.nonzero(G[sorted(c)].any(0))[0])
            if n == c: break
            c = n
        left -= c
        r, n = np.linalg.matrix_rank(A[sorted(c)]), len(c)
        if n == r * (r + 1): names.append(f"A{r}")
        elif n == 2 * r * (r - 1): names.append(f"D{r}")
        else: names.append({72: "E6"}[n])
    return "+".join(sorted(names, reverse=True))


def orbits(perms, n=27):
    left, out = set(range(n)), []
    while left:
        q = [min(left)]; s = set(q)
        for a in q:
            for p in perms:
                b = int(p[a])
                if b not in s: s.add(b); q.append(b)
        left -= s; out.append(sorted(s))
    return out


def main():
    from clock import labels, branches
    from incidence import pentagram, edges
    R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64)
    P, C = labels()
    cost = branches()
    table = {}
    for m in range(1, 11):
        for s in combinations(range(10), m):
            k = kind(closure(R[list(s)]))
            o = tuple(sorted(map(len, orbits(P[list(s)])), reverse=True))
            t = table.setdefault((k, o), dict(count=0, fewest=m, example=[edges[i] for i in s]))
            t["count"] += 1
    short = [i for i in range(10) if cost[i] == 6]
    long_ = [i for i in range(10) if cost[i] == 8]
    A = closure(R[short])
    blocks = orbits(P[short])
    where = {v: b for b, B in enumerate(blocks) for v in B}
    # the cubic: triples of weights summing to zero, by block
    cub = Counter()
    for t in combinations(range(27), 3):
        if not C[list(t)].sum(0).any():
            cub[tuple(sorted(where[v] for v in t))] += 1
    # one completed return: probability that the block changes
    prob = 2.0 ** (-cost / 2)
    Q = sum(w * np.eye(27)[p] for w, p in zip(prob, P))
    B = np.zeros((3, 27))
    for v, b in where.items(): B[b, v] = 1
    M = B @ Q @ B.T / 9
    ev = np.sort(np.linalg.eigvals(M).real)[::-1]
    # five tetrahedra of K5 -> five of the 40 A2^3
    tri = []
    for v in range(5):
        s = [i for i, e in enumerate(edges) if v not in e]
        A5 = closure(R[s]); assert kind(A5) == "A2+A2+A2"
        tri.append(frozenset(map(tuple, A5)))
    shared = [len(a & b) // 2 for a, b in combinations(tri, 2)]
    # which gate goes with which exchange is a choice; slot 0 and colour 4 are special, 1,2,3 alike.
    # four long returns = one edge {04} plus one of three triples
    choices = {}
    for name, tr in dict(star_at_4=[(1, 4), (2, 4), (3, 4)], star_at_0=[(0, 1), (0, 2), (0, 3)], edge_and_triangle=[(1, 2), (1, 3), (2, 3)]).items():
        lo = [(0, 4)] + tr; sh = [i for i, e in enumerate(edges) if e not in lo]
        choices[name] = dict(short=kind(closure(R[sh])), split=sorted(map(len, orbits(P[sh])), reverse=True))
    # weights kept together with a price on long returns
    leak = []
    for x in (1, .1, .01, 1e-3):
        q = prob * np.where(cost == 8, x, 1); q /= q.sum()
        M1 = B @ sum(w * np.eye(27)[p] for w, p in zip(q, P)) @ B.T / 9
        leak.append([x, float(1 - np.trace(M1) / 3)])
    res = dict(edges=edges, cost=cost.tolist(), short_system=kind(A), long_system=kind(closure(R[long_])),
               short_blocks=[len(b) for b in blocks], long_blocks=sorted(map(len, orbits(P[long_]))),
               cubic_by_block={str(k): v for k, v in cub.items()}, block_matrix=M.tolist(), block_eigenvalues=ev.tolist(),
               roots_shared_by_two_tetrahedra=shared, leak_per_return=leak, choices=choices,
               table=[dict(system=k[0], split=k[1], **v) for k, v in sorted(table.items(), key=lambda z: (z[1]["fewest"], z[0]))])
    json.dump(res, open(os.path.join(HERE, "../data/toe_pass13165_gates.json"), "w"), indent=1)
    return res


if __name__ == "__main__":
    r = main(); t = r.pop("table")
    for k, v in r.items(): print(k, v)
    for x in t: print(x["system"], x["split"], x["count"], x["fewest"], x["example"])
