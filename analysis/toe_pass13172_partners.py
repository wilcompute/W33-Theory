"""Pass 13172 D: do partners survive on a long chain?  N=1 square H=Q^2, Q=sum_j J a_j a_{j+1} x_j  (places a_j, ways x_j real fermions, ring of L places).
 lowest energy per place > 0 for long rings: the symmetry between particle and partner is broken by itself.
 Brick: complete graph of n=4,5 places.   E: square and repair: n exchanges at one place against n far ones: largest energy n^2 against n."""
import json
import numpy as np, scipy.sparse as sp
from itertools import combinations, product
from scipy.sparse.linalg import eigsh


def maj(m):
    q = (m + 1) // 2; X, Y, Z = sp.csr_matrix([[0, 1], [1, 0]], dtype=complex), sp.csr_matrix([[0, -1j], [1j, 0]]), sp.diags([1. + 0j, -1]).tocsr(); out = []
    for k in range(q):
        for A in (X, Y): out.append(sp.kron(sp.kron(sp.diags(np.array([(-1.) ** bin(i).count("1") for i in range(1 << k)])), A), sp.identity(1 << (q - k - 1)), format="csr"))
    return out[:m]


def Qof(n, E, J=None):
    g = maj(n + len(E)); return sum((1 if J is None else J[k]) * 1j * g[i] @ g[j] @ g[n + k] for k, (i, j) in enumerate(E))


if __name__ == "__main__":
    out = dict(ring=[], brick=[], repair=[])
    for L in range(3, 13):
        Q = Qof(L, [(j, (j + 1) % L) for j in range(L)]); H = (Q @ Q).tocsr(); H = (H + H.getH()) / 2
        e = np.sort(np.linalg.eigvalsh(H.toarray()) if H.shape[0] <= 512 else eigsh(H, k=12, which="SA", return_eigenvectors=False)); out["ring"].append(dict(L=L, per_place=float(e[0] / L), lowest=float(e[0]))); print(out["ring"][-1])
    r = np.random.default_rng(0)
    for n in (3, 4, 5):
        E = list(combinations(range(n), 2)); v = [np.linalg.eigvalsh((lambda Q: (Q @ Q).toarray())(Qof(n, E, J)))[0] / (J ** 2).sum() for J in [np.ones(len(E))] + list(r.normal(size=(20, len(E))))]; out["brick"].append(dict(places=n, equal=float(v[0]), random_mean=float(np.mean(v[1:])), random_min=float(min(v[1:])))); print(out["brick"][-1])
    for n in (2, 3, 4):
        st = Qof(n + 1, [(0, j) for j in range(1, n + 1)]); fa = Qof(2 * n, [(2 * j, 2 * j + 1) for j in range(n)]); m = lambda Q: float(np.linalg.eigvalsh((Q @ Q).toarray())[-1]); lo = lambda Q: float(np.linalg.eigvalsh((Q @ Q).toarray())[0]); out["repair"].append(dict(n=n, meeting=m(st), far=m(fa), meeting_lowest=lo(st), far_lowest=lo(fa))); print(out["repair"][-1])
    json.dump(out, open("../data/toe_pass13172_partners.json", "w"), indent=1)
