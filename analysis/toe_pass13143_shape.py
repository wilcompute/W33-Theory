"""Pass 13143c2: shape of worlds with two wishes (as toe_pass13142_shape.py, reads toe_pass13143_wishes.cpp).  Waves on its texts: on a round three-sphere the levels are 0, then 4 equal, then 9 equal at
8/3 times the first.  Also: how the texts spread over partner numbers."""
import json
import sys

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

if __name__ == "__main__":
    out = []
    for p in sys.argv[1:]:
        h, *e = open(p).read().strip().split("\n")
        n, fam, pairs, E, E2, ok = map(int, h.split())
        e = np.array([list(map(int, x.split())) for x in e])
        _, e[:, :2] = (lambda u: (u[0], u[1].reshape(-1, 2)))(np.unique(e[:, :2], return_inverse=True))
        A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n))
        A = (A + A.T).tocsr()
        dg = np.asarray(A.sum(1)).ravel()
        w = np.sort(eigsh((diags(dg) - A).tocsc(), 32, sigma=-1e-3, return_eigenvectors=False))
        B = []
        for v in range(0, n, max(1, n // 60)):
            s, fr, g = {v}, {v}, []
            while fr:
                fr = {int(b) for a in fr for b in A.indices[A.indptr[a] : A.indptr[a + 1]]} - s
                s |= fr
                g.append(len(s))
            B.append(g)
        far = max(map(len, B))
        ball = np.mean([g + [n] * (far - len(g)) for g in B], 0)
        fs = np.bincount(e[:, 2])
        x = dict(file=p.replace("\\", "/").split("/")[-1], n=n, families=fam, closed=bool(ok) and n - pairs + fam == 0, per_pair=6 * fam / pairs, discomfort_per_text=E / n, first=w[1:5].tolist(), second=w[5:14].tolist(), spread1=float(np.ptp(w[1:5]) / w[1:5].mean()), ratio=float(w[5:14].mean() / w[1:5].mean()), dim=float(np.log(ball[2] / ball[1]) / np.log(3.5 / 2.5)), balls=ball.round(1).tolist(), pair_counts=fs.tolist(), good=float(fs[5:7].sum() / fs.sum()), partners_max=int(dg.max()), partners_12_16=float(((dg >= 12) & (dg <= 16)).mean()))
        out.append(x)
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in x.items() if k not in ("second",)})
    json.dump(out, open("../data/toe_pass13143_shape.json", "w"), indent=1)
