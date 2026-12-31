"""Pass 13171 B: the places and the exchanges as particles.  Complex version: Q = sum_{i<j} c_i c_j x_ij, 5 places + 10 ways = 15 fermions; Q^2=0, H = QQ+ + Q+Q.
 (1) charges: one number per place, 3 alike + 2 alike, sum 0 -> all charges of one family of matter.   (2) H local, symmetric under turning the places (SU(n)).
 (3) states of energy zero: counted in every sector and compared with the self-conjugate shapes (Jozefiak-Weyman, Sigg)."""
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import numpy as np


def charges():
    y = [F(1, 3)] * 3 + [F(-1, 2)] * 2; t = [0, 0, 0, F(1, 2), F(-1, 2)]; nm = {}
    q = [a + b for a, b in zip(y, t)]; places = [str(x) for x in q]; pairs = [str(-(q[i] + q[j])) for i, j in combinations(range(5), 2)]
    f = [(1, y[i]) for i in range(5)] + [(1, -(y[i] + y[j])) for i, j in combinations(range(5), 2)]
    return dict(places=places, pairs=pairs, sum_Y=str(sum(b for _, b in f)), sum_Y3=str(sum(b ** 3 for _, b in f)), sum_Q=str(sum(map(F, places + pairs))))


def shapes(n):
    out = []
    for bits in product((0, 1), repeat=n):                       # Frobenius (a|a), a in 0..n-1
        a = [k for k in range(n - 1, -1, -1) if bits[k]]; lam = [0] * n
        for r, x in enumerate(a):
            lam[r] = max(lam[r], x + r + 1)
            for q in range(r + 1, r + x + 1): lam[q] = max(lam[q], r + 1)
        dim = F(1)
        for i, j in combinations(range(n), 2): dim *= F(lam[i] - lam[j] + j - i, j - i)
        out.append((lam, int(dim)))
    return out


# the way is filled when two places are emptied, so the conserved numbers are place + ways
def spec(n):
    E = list(combinations(range(n), 2)); m = n + len(E); sec = defaultdict(list)
    for s in range(1 << m):
        d = [s >> i & 1 for i in range(n)]
        for k, (i, j) in enumerate(E):
            if s >> (n + k) & 1: d[i] += 1; d[j] += 1
        sec[tuple(d)].append(s)
    tot = Counter(); done = {}; bad = 0
    for d, st in sec.items():
        key = tuple(sorted(d))
        if key not in done:
            ix = {s: a for a, s in enumerate(st)}; M = np.zeros((len(st),) * 2)
            for s in st:
                for k, (i, j) in enumerate(E):
                    if s >> i & 1 and s >> j & 1 and not s >> (n + k) & 1:
                        u = s; sg = 1
                        for b in (j, i): sg *= (-1) ** bin(u & ((1 << b) - 1)).count("1"); u ^= 1 << b
                        sg *= (-1) ** bin(u & ((1 << (n + k)) - 1)).count("1"); u ^= 1 << (n + k); M[ix[u], ix[s]] += sg
            bad = max(bad, abs(M @ M).max()); done[key] = Counter([float(x) + 0. for x in np.round(np.linalg.eigvalsh(M @ M.T + M.T @ M), 6)])
        tot.update(done[key])
    return tot, bad


if __name__ == "__main__":
    ch = charges(); print(ch); rows = []
    for n in (2, 3, 4):
        t, bad = spec(n); s = shapes(n); rows.append(dict(places=n, states=sum(t.values()), zero_states=t[0.0], from_shapes=sum(x[1] for x in s), Q2=float(bad), energies={str(k): v for k, v in sorted(t.items())})); print(rows[-1])
    s5 = shapes(5); print("five places: quiet states", sum(x[1] for x in s5), "of 32768;", len(s5), "families of shapes:", s5)
    json.dump(dict(charges=ch, rows=rows, five=[dict(shape=a, dim=b) for a, b in s5]), open("../data/toe_pass13171_family.json", "w"), indent=1)
