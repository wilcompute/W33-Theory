"""Pass 13178 B: the parallel track (quantum_tree_fields) found: of all 1024 sign choices for the ten pairs the signed tree count is lowest for one time direction.  Equal rates there.  Here: unequal rates z_e > 0 (any spread).  Is the lowest still one time + three space?  And which pairs carry the other sign?"""
import json
from itertools import product, combinations
from collections import Counter
import numpy as np
E = list(combinations(range(5), 2)); D = np.zeros((10, 4)); 
for k, (i, j) in enumerate(E):
    if i < 4: D[k, i] = 1
    if j < 4: D[k, j] = -1
W = np.array(list(product((1, -1), repeat=10)), float); r = np.random.default_rng(0); out = []
def star(w):
    for s in (1, -1):
        n = [E[k] for k in range(10) if w[k] == s]
        for h in range(5):
            if n and all(h in e for e in n): return len(n)
    return 0
for sp in (0, .1, .3, .6, 1., 1.5, 2.5):
    c = Counter(); st = Counter(); N = 1 if sp == 0 else 400
    for _ in range(N):
        z = np.exp(sp * r.normal(size=10)); M = np.einsum("we,e,ei,ej->wij", W, z, D, D); d = np.linalg.det(M); T = np.linalg.det(np.einsum("e,ei,ej->ij", z, D, D)); i = np.flatnonzero(d < d.min() + 1e-9 * T)
        for a in i[:1] if sp else i: e = np.linalg.eigvalsh(M[a]); n = int((e < 0).sum()); c[min(n, 4 - n)] += 1; st[star(W[a])] += 1
    out.append(dict(spread=sp, draws=N, one_time={str(k): v for k, v in c.items()}, star_size={str(k): v for k, v in st.items()})); print(out[-1])
json.dump(out, open("../data/toe_pass13178_sign.json", "w"), indent=1)
