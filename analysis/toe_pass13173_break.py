"""Pass 13173 D: can the square be broken?  Ring of L places, Q = sum J_j a_j a_{j+1} x_j + g sum x_j.   Lowest energy per place, L up to 13:
 uneven : J random (0.5..1.5), 6 rings each;   alone : a way may also act alone, with strength g.   usage: break.py"""
import json, sys
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from toe_pass13172_partners import maj
def low(L, J, g):
    m = maj(2 * L); Q = sum(J[j] * 1j * m[j] @ m[(j + 1) % L] @ m[L + j] + g * m[L + j] for j in range(L)).tocsr()
    if Q.shape[0] <= 256: return float(np.linalg.eigvalsh((Q @ Q).toarray())[0])
    return float(eigsh(LinearOperator(Q.shape, matvec=lambda v: Q @ (Q @ v), dtype=complex), k=1, which="SA", return_eigenvectors=False, tol=1e-6, ncv=30)[0])
if __name__ == "__main__":
    r = np.random.default_rng(0); out = []
    for L in range(5, 13):
        out.append(dict(kind="uneven", L=L, g=0, per_place=float(np.mean([low(L, r.uniform(.5, 1.5, L), 0) for _ in range(6 if L < 11 else 3)]) / L)))
    for g in (.1, .3, 1., 2.):
        for L in range(5, 13): out.append(dict(kind="alone", L=L, g=g, per_place=low(L, np.ones(L), g) / L))
    json.dump(out, open("../data/toe_pass13173_break.json", "w"), indent=1)
    for kd, g in [("uneven", 0)] + [("alone", g) for g in (.1, .3, 1., 2.)]: print(kd, g, [round(x["per_place"], 4) for x in out if x["kind"] == kd and x["g"] == g])
