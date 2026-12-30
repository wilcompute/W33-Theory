"""Pass 13146e: can the far face disappear?  Toy of Fidkowski and Kitaev (2010): n Majorana zero modes, terms of two forbidden by a symmetry, terms of four
allowed.  How many states share the lowest energy, for random four-terms?   And: every sum that must vanish for one family of 16."""
import json
from itertools import combinations

import numpy as np

s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def majorana(n):
    k = (n + 1) // 2
    out = []
    for a in range(n):
        m = np.eye(1)
        for b in range(k):
            m = np.kron(m, s[3] if b < a // 2 else s[1 + a % 2] if b == a // 2 else s[0])
        out.append(m)
    return out


if __name__ == "__main__":
    out = dict(toy=[])
    r = np.random.default_rng(1)
    for n in range(2, 11, 2):
        g = majorana(n)
        c = []
        for _ in range(5):
            H = sum((r.normal() * g[a] @ g[b] @ g[x] @ g[y] for a, b, x, y in combinations(range(n), 4)), np.zeros_like(g[0]))
            e = np.linalg.eigvalsh(H)
            c.append(int((e - e[0] < 1e-9).sum()))
        out["toy"].append([n, sorted(set(c))])
    # which part of the lowest state does the mirror symmetry (time reversal) allow to be unique
    print("Majorana modes, states sharing the lowest energy", out["toy"])
    # colours, weak size, hypercharge; all left-handed
    fam = [(3, 2, 1 / 6), (-3, 1, -2 / 3), (-3, 1, 1 / 3), (1, 2, -1 / 2), (1, 1, 1), (1, 1, 0)]
    N = lambda c, w: abs(c) * w
    sums = dict(members=sum(N(c, w) for c, w, y in fam), Y=sum(N(c, w) * y for c, w, y in fam), Y3=sum(N(c, w) * y**3 for c, w, y in fam), strong2_Y=sum(w * y for c, w, y in fam if abs(c) == 3), weak2_Y=sum(abs(c) * y for c, w, y in fam if w == 2), strong3=sum(w * np.sign(c) for c, w, y in fam if abs(c) == 3), weak_doublets=sum(abs(c) for c, w, y in fam if w == 2))
    out["family"] = {a: round(float(b), 12) for a, b in sums.items()}
    print(out["family"])
    json.dump(out, open("../data/toe_pass13146_far.json", "w"), indent=1)
