"""Pass 13142a2: why flat?  In flat and saddle worlds (rule tables of 13141): a) lowest energy of a wave held inside r steps (flat: falls to 0,
long waves exist; saddle: stays up); b) reach of a still source: potential and what is left of it at each step."""
import json

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, spsolve
from toe_pass13141_symmetry import replay

if __name__ == "__main__":
    from itertools import combinations

    seen, out = set(), []
    for line in open("../data/toe_pass13141_universes.txt"):
        h = line.split("|")[0].split()
        if h[0] != "open" or h[7] in seen or h[7] not in ("12", "17", "20", "23", "28", "37"):
            continue
        seen.add(h[7])
        _, t = replay(line, 40000, "FAMS=1")
        n = len(t[0].split())
        T = np.array([x.split() for x in t[1:] if x], int)
        P = np.unique(np.sort(np.concatenate([T[:, list(c)] for c in combinations(range(4), 2)]), 1), axis=0)
        A = coo_matrix((np.ones(len(P)), (P[:, 0], P[:, 1])), shape=(n, n)).tocsr()
        A = A + A.T
        tri = np.sort(np.concatenate([T[:, list(c)] for c in combinations(range(4), 3)]), 1)
        u, c = np.unique(tri, axis=0, return_counts=True)
        edge = set(u[c == 1].ravel().tolist())
        lap = (diags(np.asarray(A.sum(1)).ravel()) - A).tocsr()
        s, fr, shells = {0}, [0], [[0]]
        while not (set(fr) & edge) and len(s) < n:
            fr = sorted({int(b) for a in fr for b in A.indices[A.indptr[a] : A.indptr[a + 1]]} - s)
            s |= set(fr)
            shells.append(fr)
        shells = shells[:-1]
        low = []
        for r in range(2, len(shells)):
            ix = np.concatenate(shells[: r + 1]).astype(int)
            M = lap[ix][:, ix].tocsc()
            low.append([r, len(ix), float(eigsh(M, 1, sigma=0, return_eigenvectors=False)[0])])
        b = np.zeros(M.shape[0])
        b[0] = 1
        x = spsolve(M, b)
        k = np.cumsum([0] + [len(q) for q in shells])
        pot = [float(x[k[i] : k[i + 1]].mean()) for i in range(len(shells))]
        kind = "saddle" if h[7] in ("20", "23") else "flat"
        out.append(dict(rules=int(h[7]), kind=kind, low=low, potential=pot, edge_share=len(shells[-1]) / k[-1]))
        print(kind, h[7], "lowest energy by r", [(r, round(e, 3)) for r, _, e in low], "potential/first", np.round(np.array(pot[1:]) / pot[1], 4).tolist()[:9], "share in last shell %.2f" % out[-1]["edge_share"], flush=True)
    json.dump(out, open("../data/toe_pass13142_reach.json", "w"), indent=1)
