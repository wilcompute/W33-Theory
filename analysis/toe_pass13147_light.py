"""Pass 13147a2: bending of light.  In the solution of lengths.py: do pairs stretch as much as clocks slow down?  Einstein: length factor
1 - gamma u with gamma = 1 (u = change of the clock, below zero near matter); then light is bent twice as much as Newton's force alone would do:
(1 + gamma)/2 = 1.  Lengths are only known up to moving the texts about, so: stretch of a pair = - gamma * u(middle) + movement of its two texts + an even
stretch of the whole box; gamma from least squares, over pairs away from the lump.  usage: light.py N..."""
import json
import re
import sys

import numpy as np
from scipy.sparse import coo_matrix, csr_matrix, hstack
from scipy.sparse.linalg import lsqr

src = open(__file__.replace("light", "lengths")).read()
body = src[src.index("        T, X, A = torus") : src.index("        # smooth space")]
body = re.sub("^        ", "", body, flags=re.M)
if __name__ == "__main__":
    from itertools import combinations

    from scipy.sparse import bmat, diags, eye
    from scipy.sparse.linalg import splu
    from toe_pass13140_cell import torus
    from toe_pass13147_lengths import angles

    out = []
    for n in map(int, sys.argv[1:]):
        exec(body)
        d3 = d @ A
        m = len(E)
        dirs = d3 / l0[:, None]
        R = np.arange(m)
        D = coo_matrix((np.concatenate([dirs[:, c] * s for c in range(3) for s in (1, -1)]), (np.tile(R, 6), np.concatenate([3 * E[:, w] + c for c in range(3) for w in (1, 0)]))), shape=(m, 3 * N)).tocsr()
        strain = np.stack([dirs[:, a] * dirs[:, b] * l0 for a in range(3) for b in range(a, 3)], 1)
        um = (u[E[:, 0]] + u[E[:, 1]]) / 2
        r = X[E[:, 0]] + d / 2 - X[src]
        r = np.linalg.norm(r - n * np.round(r / n), axis=1)
        for cut in (0.0, 0.8, 1.2, 1.6):
            W = diags((r > cut).astype(float))
            # remove everything that is movement, from both sides; then one-number fit
            P = W @ hstack([D, csr_matrix(strain)]).tocsr()
            f = lambda y: y - P @ lsqr(P, y, atol=1e-11, btol=1e-11, iter_lim=6000)[0]
            a, b = f(W @ (-um * l0)), f(W @ x)
            g = float(a @ b / (a @ a))
            left = float(np.linalg.norm(b - g * a) / np.linalg.norm(b))
            out.append(dict(n=n, beyond=cut, pairs=int((r > cut).sum()), gamma=g, left_over=left, light=(1 + g) / 2))
            print(out[-1], flush=True)
    json.dump(out, open("../data/toe_pass13147_light.json", "w"), indent=1)
