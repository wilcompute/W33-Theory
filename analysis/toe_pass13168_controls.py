"""Pass 13168 A2: does the choice of law by erased records depend on which exchanges are short?  All ways to make six of ten exchanges short (210), and all ten alike.
Best law of each family when only the length is known; and what the six short ones look like."""
import json
from itertools import combinations
from collections import Counter
import numpy as np
from toe_pass13166_rivals import union
from toe_pass13165_gates import closure, kind
from incidence import pentagram, edges
R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64); P, w0, tet = union(); n = P.shape[1]


def low(sh, w):
    mu = []
    for z in range(n):
        a = {y: sum(np.sqrt(w[(P[:, z] == y) & g]).sum() ** 2 for g in (sh, ~sh)) for y in set(P[:, z])}; mu.append(1 - a.get(z, 0) / sum(a.values()))
    return [round(min(mu[a:b]), 6) for a, b in ((0, 40), (40, 76), (76, 103))]


out = []
for s in combinations(range(10), 6):
    sh = np.zeros(10, bool); sh[list(s)] = True; m = low(sh, np.where(sh, .125, .0625)); deg = tuple(sorted(np.bincount([v for i in s for v in edges[i]], minlength=5).tolist(), reverse=True))
    out.append(dict(short=[edges[i] for i in s], shape=deg, law=kind(closure(R[list(s)])), lowest=m, winner=["SU(3)^3", "SU(6)xSU(2)", "SO(10)"][int(np.argmin(m))] if sorted(m)[0] < sorted(m)[1] else "tie"))
eq = low(np.ones(10, bool), np.full(10, .1)); C = Counter((str(o["shape"]), o["law"], o["winner"]) for o in out)
json.dump(dict(all_alike=eq, choices=out), open("../data/toe_pass13168_controls.json", "w"), indent=1); print("all alike", eq)
for k, v in C.items(): print(v, k)
print(low(w0 > .1, w0))
