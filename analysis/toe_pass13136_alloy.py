"""Pass 13136c2: does a flat space of fives and sixes exist at all?  The A15 pattern (tungsten, niobium-tin): neighbours by
Delaunay, families (tetrahedra) counted around each inner pair; do the sixes form unbroken lines?  Growth of k-step balls."""
import json
from collections import Counter

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.spatial import Delaunay

n = 9
B = np.array([(0, 0, 0), (2, 2, 2), (1, 2, 0), (3, 2, 0), (0, 1, 2), (0, 3, 2), (2, 0, 1), (2, 0, 3)]) / 4
P = np.concatenate([B + v for v in np.ndindex(n, n, n)])
P = P + np.random.default_rng(0).normal(0, 1e-7, P.shape)
T = Delaunay(P).simplices
c = Counter()
for i in range(4):
    for j in range(i + 1, 4):
        c.update(map(tuple, np.sort(T[:, [i, j]], 1)))
mid = (np.abs(P - n / 2) < n / 2 - 1.6).all(1)
E = [(e, k) for e, k in c.items() if mid[e[0]] and mid[e[1]]]
deg = Counter(k for _, k in E)
six = Counter()
for e, k in c.items():
    if k == 6:
        six.update(e)
ends = Counter(six[i] for i in np.nonzero(mid)[0])
ij = np.array(list(c))
D = shortest_path(csr_matrix((np.ones(len(ij)), ij.T), shape=(len(P),) * 2), directed=False, unweighted=True, indices=np.argsort(((P - n / 2) ** 2).sum(1))[:8])
g = [float((D <= k).sum(1).mean()) for k in range(1, 5)]
out = dict(families_per_pair={str(k): v for k, v in deg.items()}, sixes_per_text={str(k): v for k, v in ends.items()}, balls=g)
json.dump(out, open("data/toe_pass13136_alloy.json", "w"), indent=1)
print(out)
