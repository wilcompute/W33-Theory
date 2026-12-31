"""Pass 13161e: one family of price lists:  price of a repair = sum |e|^p.   Far from an error the flow thins as 1/r^2, so the price outside r is  int r^(2-2p) dr :
finite for p > 3/2 (errors can part: free charges), growing as r^(3-2p) for p < 3/2 (errors are tied: confinement), logarithm at p = 3/2.
Check on a grid with reweighted least squares.   Two errors on a line in the middle, distance r, box M^3.
(p = 3/2 is the mirror of the law  |grad phi|^3  proposed for galaxies without dark matter (deep MOND, AQUAL): the pull then falls as 1/r.)"""
import json

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import cg

M = 25
ix = np.arange(M**3).reshape(M, M, M)
P = np.concatenate([np.c_[ix[1:].ravel(), ix[:-1].ravel()], np.c_[ix[:, 1:].ravel(), ix[:, :-1].ravel()], np.c_[ix[:, :, 1:].ravel(), ix[:, :, :-1].ravel()]])
k = np.arange(len(P))
B = coo_matrix((np.r_[np.ones(len(P)), -np.ones(len(P))], (np.r_[P[:, 0], P[:, 1]], np.r_[k, k])), (M**3, len(P))).tocsr()
out = {}
for p in (1.1, 1.3, 1.5, 2.0):
    row = []
    for r in (2, 4, 6, 8, 12):
        q = np.zeros(M**3)
        c = M // 2
        q[ix[c - r // 2, c, c]], q[ix[c - r // 2 + r, c, c]] = 1, -1
        e = np.ones(len(P)) * 0.1
        w, phi, last = np.ones(len(P)), None, 0
        for it in range(1 if p == 2 else 90):
            w = 1.0 if p == 2 else (e**2 + 1e-10) ** ((2 - p) / 2)
            A = B @ diags(np.ones(len(P)) * w) @ B.T
            d = A.diagonal()
            phi, info = cg(A, q, x0=phi, rtol=1e-7, maxiter=3000, M=diags(1 / d))
            new = w * (B.T @ phi)
            e = new if p == 2 else 0.5 * e + 0.5 * new
            now = (abs(new) ** p).sum()
            if abs(now - last) < 1e-6 * now:
                break
            last = now
        row.append([r, float((abs(new) ** p).sum())])
    d = np.array(row)
    grow = np.diff(d[:, 1]) / np.diff(d[:, 0])
    out[str(p)] = dict(price=row, pull=grow.tolist())
    print(p, np.round(d[:, 1], 3).tolist(), "pull", np.round(grow, 4).tolist(), "pull law r^%.2f" % np.polyfit(np.log([3, 5, 7]), np.log(np.maximum(grow[:3], 1e-9)), 1)[0], "expected r^%.1f" % (2 - 2 * p), flush=True)
json.dump(out, open("../data/toe_pass13161_price.json", "w"), indent=1)
