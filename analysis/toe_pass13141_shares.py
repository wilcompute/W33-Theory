"""Pass 13141e: what makes equal shares?  N kinds with speeds c_i, turning into each other.  a) any rule 'kind i -> kind i+g' (letters added
as on a clock face, or in several clock faces: an Abelian group), with an arrow; b) the same without arrow; c) all turnings equal;
d) random.  Relative spread of the long wave speeds.  e) a real turning (left-right copy) for two kinds."""
import json
from itertools import product

import numpy as np


def spread(c, M, k=1e-3):
    e0, U = np.linalg.eigh(M)
    out, i = [], 0
    while i < len(c):  # kinds with equal rest energy: diagonalise the speeds inside
        j = i
        while j < len(c) and e0[j] - e0[i] < 1e-9:
            j += 1
        V = U[:, i:j]
        out += list(np.linalg.eigvalsh(V.conj().T @ np.diag(c**2) @ V))
        i = j
    s = np.sqrt(out)
    return float(np.ptp(s) / s.mean())


if __name__ == "__main__":
    r = np.random.default_rng(41)
    out = []
    for shape in ((2,), (3,), (5,), (8,), (2, 2), (3, 3), (3, 3, 3), (3, 3, 3, 3)):
        G = list(product(*map(range, shape)))
        N = len(G)
        ix = {g: i for i, g in enumerate(G)}
        minus = lambda g: tuple(-a % s for a, s in zip(g, shape))
        diff = np.array([[ix[tuple((a - b) % s for a, b, s in zip(g, h, shape))] for h in G] for g in G])
        c = r.uniform(0.7, 1.3, N)
        z = r.normal(size=N) + 1j * r.normal(size=N)
        z = np.array([z[ix[g]] + np.conj(z[ix[minus(g)]]) for g in G])
        Q = r.normal(size=(N, N))
        x = dict(group="x".join(map(str, shape)), N=N, before=float(np.ptp(c) / c.mean()), arrow=spread(c, z[diff]), no_arrow=spread(c, z.real[diff]), all_equal=spread(c, np.ones((N, N))), random=spread(c, Q + Q.T))
        out.append(x)
        print({k: round(v, 6) if isinstance(v, float) else v for k, v in x.items()})
    json.dump(out, open("../data/toe_pass13141_shares.json", "w"), indent=1)
