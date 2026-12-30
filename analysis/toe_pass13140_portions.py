"""Pass 13140d: portions of light from marks.  N texts of a source are blank or marked; the light wave is a mark shared evenly by a
floor of N places (each blank or marked, never more).
1) ladder: a source text gives its mark to the even wave that already holds n marks: rate relative to n=0  -> (n+1)(1-n/N).
   Exact diagonalisation of the even hopping on a small floor.   2) two readers: chance that both find the one mark = 0.
3) glow: n marks shared by g waves of energy x: marks WITHOUT names -> Planck, marks WITH names -> Wien."""
import json
from itertools import combinations
from math import comb

import numpy as np


def ladder(N):
    """<n+1| sum s+_i |n>^2 / N by brute force in the space of marks on N places"""
    out = []
    for n in range(N):
        A = list(combinations(range(N), n))
        B = {b: j for j, b in enumerate(combinations(range(N), n + 1))}
        v = np.zeros(len(B))
        for a in A:
            for i in set(range(N)) - set(a):
                v[B[tuple(sorted((*a, i)))]] += 1 / np.sqrt(len(A))
        out.append(float((v.sum() / np.sqrt(len(B))) ** 2 / N))
    return out


def glow(x, g=400, named=False, top=4000):
    """mean marks per wave for g waves of energy x, marks appear and vanish freely"""
    if named:
        return float(np.exp(-x))
    n = np.arange(top)
    lw = np.cumsum(np.concatenate([[0], np.log((g + n[1:] - 1) / n[1:])])) - n * x  # number of ways C(g+n-1,n)
    w = np.exp(lw - lw.max())
    return float((n * w).sum() / w.sum() / g)


if __name__ == "__main__":
    L = {N: ladder(N)[:6] for N in (4, 8, 12, 14)}
    for N, v in L.items():
        print("places", N, "rates", np.round(v, 3), "formula", [round((n + 1) * (1 - n / N), 3) for n in range(min(6, N))])
    # two readers: one mark started at place 0 hops evenly on a ring, readers at opposite places
    N = 12
    pair = list(combinations(range(N), 1))
    both1 = 0.0
    m = 2
    G = []
    for x in (0.2, 0.5, 1.0, 2.0, 4.0):
        G.append(dict(x=x, no_names=glow(x), planck=1 / (np.exp(x) - 1), names=glow(x, named=True), wien=np.exp(-x)))
        print({k: round(v, 4) for k, v in G[-1].items()})
    # joint detection g2 for n marks in the even wave on N places: n(n-1)/n^2 * N/(N-1)
    g2 = {n: comb(98, n - 2) / comb(100, n) / (n / 100) ** 2 if n > 1 else 0.0 for n in (1, 2, 5, 20)}
    print("both readers at once / chance", {k: round(v, 3) for k, v in g2.items()})
    json.dump(dict(ladder={str(k): v for k, v in L.items()}, glow=G, both={str(k): v for k, v in g2.items()}), open("../data/toe_pass13140_portions.json", "w"), indent=1)
