"""Pass 13172 D2: partners on longer rings and on small two-dimensional grids (lowest energy per place of H=Q^2).  usage: grid.py ring L | grid a b"""
import json, sys
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from toe_pass13172_partners import Qof
a = sys.argv[1:]
if a[0] == "ring": n = int(a[1]); E = [(j, (j + 1) % n) for j in range(n)]; name = f"ring_{n}"
else: x, y = int(a[1]), int(a[2]); n = x * y; E = [(i * y + j, ((i + 1) % x) * y + j) for i in range(x) for j in range(y)] + [(i * y + j, i * y + (j + 1) % y) for i in range(x) for j in range(y)]; name = f"grid_{x}_{y}"
Q = Qof(n, E).tocsr(); e = eigsh(LinearOperator(Q.shape, matvec=lambda v: Q @ (Q @ v), dtype=complex), k=2, which="SA", return_eigenvectors=False, tol=1e-7, ncv=40).min(); r = dict(kind=a[0], size=a[1:], places=n, exchanges=len(E), lowest=float(e), per_place=float(e / n), share=float(e / len(E))); print(r); json.dump(r, open(f"../data/toe_pass13172_{name}.json", "w"))
