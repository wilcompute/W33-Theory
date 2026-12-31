"""Pass 13167 D: how many families?  (1) for every law of E6 the number of complete 27s that keeps every force weak at short distance, and where the second
order gives a resting point.  (2) tens and fivebars of SU(5) in the exceptional ladder D5,E6,E7,E8."""
import json, os
from fractions import Fraction as Fr
from collections import Counter
from itertools import product, combinations
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def forces():
    # T(27)=3 for each simple factor of index one (T(fund)=1/2)
    out = {}
    for name, CA in dict(SU2=2, SU3=3, SU4=4, SU5=5, SU6=6, SO8=6, SO10=8, E6=12).items():
        b = [Fr(11 * CA, 3) - Fr(2, 3) * 3 * n for n in range(1, 30)]; nmax = sum(x > 0 for x in b); out[name] = dict(most_families=nmax, b={n: str(b[n - 1]) for n in (1, 2, 3, 4, 5)})
    # SU(N) with 27 = 6 N-plets+... : count as Dirac flavours of the fundamental for SU2, SU3
    two = {}
    for N in (2, 3):
        CF = Fr(N * N - 1, 2 * N)
        for n in range(1, 7):
            nf = 3 * n; b0 = Fr(11 * N, 3) - Fr(2, 3) * nf; b1 = Fr(34 * N * N, 3) - nf * (Fr(10, 3) * N + 2 * CF) * Fr(1, 2) * 2 / 1 * Fr(1, 1) * Fr(1, 1)
            b1 = Fr(34 * N * N, 3) - nf * (Fr(10 * N, 3) + 2 * CF)
            a = float(-4 * np.pi * b0 / b1) if b0 > 0 and b1 < 0 else None; crit = float(np.pi / (3 * CF))
            two[f"SU{N}, {n} families"] = dict(flavours=nf, b0=str(b0), b1=str(b1), resting_strength=a, needed_to_tie=crit, ties=None if b0 <= 0 else (a is None or a > crit))
    return out, two


def e8():
    v = [np.array(s) for i, j in combinations(range(8), 2) for s in ([2 * a * (k == i) + 2 * b * (k == j) for k in range(8)] for a in (1, -1) for b in (1, -1))]
    v += [np.array(s) for s in product((1, -1), repeat=8) if np.prod(s) == 1]
    return np.array(v)                      # doubled; norm 8


def ladder():
    A = e8(); ip = lambda x, y: int(x @ y) // 4
    chain = [A[0]]                          # simple roots of E8 by greedy search of the diagram a1-a3-a4-a5-a6-a7-a8 , a2-a4
    g = np.array([1, .61, .37, .23, .149, .097, .053, .031]); pos = [a for a in A if a @ g > 0]; S = {tuple(a) for a in pos}
    simple = [a for a in pos if not any(tuple(a - b) in S for b in pos)]; D = np.array([[ip(a, b) for b in simple] for a in simple]); nb = {i: [j for j in range(8) if D[i, j] == -1] for i in range(8)}
    c = next(i for i in nb if len(nb[i]) == 3); arms = []
    for s in nb[c]:
        a = [s]; prev = c
        while True:
            n = [j for j in nb[a[-1]] if j != prev]
            if not n: break
            prev = a[-1]; a.append(n[0])
        arms.append(a)
    arms.sort(key=len); a2, (a3, a1), rest = arms[0][0], arms[1], arms[2]; assert len(rest) == 4
    order = [a1, a2, a3, c] + rest; B = np.array([simple[i] for i in order]); coef = np.round(np.linalg.solve(B.T.astype(float), A.T)).astype(int).T
    five = [B[0], B[2], B[3], B[1]]         # A4: a1-a3-a4-a2
    res = {}
    for name, r in (("SO(10)", 5), ("E6", 6), ("E7", 7), ("E8", 8)):
        sub = [a for a, k in zip(A, coef) if not k[r:].any()]; lab = Counter()
        left = [a for a, k in zip(A, coef) if not k[r:].any() and k[4:r].any() and next(x for x in k[r-1::-1] if x) > 0]
        for a in left:
            d = tuple(ip(a, f) for f in five)
            lab[{(1, 0, 0, 0): "5", (0, 0, 0, 1): "5bar", (0, 1, 0, 0): "10", (0, 0, 1, 0): "10bar", (0, 0, 0, 0): "1"}.get(d, "-")] += 1
        fam = [a for a in sub if all(ip(a, f) == 0 for f in five)]
        n = dict(tens=lab["10"] + lab["10bar"], ten=lab["10"], tenbar=lab["10bar"], five=lab["5"], fivebar=lab["5bar"], singles=lab["1"], roots=len(sub), roots_blind_to_SU5=len(fam)); res[name] = n
    return res


if __name__ == "__main__":
    f, t = forces(); l = ladder(); json.dump(dict(forces=f, second_order=t, ladder=l), open(HERE + "/../data/toe_pass13167_families.json", "w"), indent=1)
    for d in (f, t, l):
        for k, v in d.items(): print(k, v)
