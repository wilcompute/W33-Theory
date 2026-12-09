r"""Pass 12802: a constructive mechanism for the rank-n SU(2) link -- the SO(5)-vector ferromagnet -- and the 27-point W33 subgraph.
(a) n carriers in the 5-dim vector rep of SO(5) (~ Sp(4)/Z2) with ferromagnetic exchange H = -J sum_<ij> (L_i . L_j) on a connected graph.
    Claim tested: the ground multiplet is the rank-n symmetric harmonic irrep of SO(5) (dimension (n+1)(n+2)(2n+3)/6, Casimir n(n+3)), exactly as
    n spin-one (SO(3)-vector) carriers give spin n.  Exact diagonalisation on small graphs (paths, cycles, complete graphs, n = 2..5).
(b) W(3,3) from the symplectic form on GF(3)^4: the 27 points non-collinear with a base point; their induced graph (valency, connectivity, spectrum).
usage: py -3 analysis/explore_pass12802_so5_rotor.py"""
import itertools, json, os
import numpy as np
from scipy.sparse import csr_matrix, kron, identity
from scipy.sparse.linalg import eigsh
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# SO(5) vector generators (L_ab)_{cd} = -i (delta_ac delta_bd - delta_ad delta_bc); L_i . L_j = sum_{a<b} L_ab^i L_ab^j
gens = []
for a in range(5):
    for b in range(a + 1, 5):
        M = np.zeros((5, 5), complex); M[a, b] = -1j; M[b, a] = 1j; gens.append(M)
def op(M, site, n):
    out = None
    for s in range(n):
        f = csr_matrix(M) if s == site else identity(5, format="csr")
        out = f if out is None else kron(out, f, format="csr")
    return out
def ferro(edges, n):
    H = None
    for (i, j) in edges:
        for G in gens:
            t = -(op(G, i, n) @ op(G, j, n))
            H = t if H is None else H + t
    return H
def harmonic_dim(n): return (n + 1) * (n + 2) * (2 * n + 3) // 6
rows = []
graphs = {"path": lambda n: [(i, i + 1) for i in range(n - 1)], "cycle": lambda n: [(i, (i + 1) % n) for i in range(n)] if n > 2 else [(0, 1)],
          "complete": lambda n: [(i, j) for i in range(n) for j in range(i + 1, n)]}
for n in (2, 3, 4, 5):
    for gname, gf in graphs.items():
        if n == 5 and gname == "complete": continue
        E = gf(n); H = ferro(E, n)
        ev = np.sort(np.linalg.eigvalsh(H.toarray()).real)          # dense: exact degeneracies
        e0 = ev[0]; deg = int(np.sum(np.abs(ev - e0) < 1e-7)); gap = float(ev[deg] - e0) if deg < len(ev) else None
        # casimir of total SO(5) on a ground vector
        Lap = np.zeros((n, n))
        for (i, j) in E: Lap[i, i] += 1; Lap[j, j] += 1; Lap[i, j] -= 1; Lap[j, i] -= 1
        lam2 = float(np.sort(np.linalg.eigvalsh(Lap))[1])
        rows.append(dict(n=n, graph=gname, ground_degeneracy=deg, harmonic_dim=harmonic_dim(n), ground_is_harmonic=bool(deg == harmonic_dim(n)), gap=gap, laplacian_gap=lam2,
                         gap_over_lambda2=(gap / lam2 if gap else None)))
        print("n=%d %-8s ground deg %4d (harmonic %4d)  gap %.4f  lambda2 %.4f  ratio %.3f" % (n, gname, deg, harmonic_dim(n), gap, lam2, gap / lam2))
# (b) W(3,3)
pts = []
for v in itertools.product(range(3), repeat=4):
    if any(v):
        f = next(x for x in v if x); v = tuple((x * (1 if f == 1 else 2)) % 3 for x in v)
        if v not in pts: pts.append(v)
def sym(u, v): return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % 3
A = np.array([[1 if (i != j and sym(pts[i], pts[j]) == 0) else 0 for j in range(40)] for i in range(40)])
ev40 = np.round(np.linalg.eigvalsh(A), 6); vals, cnt = np.unique(ev40, return_counts=True)
base = 0; non = [j for j in range(40) if j != base and A[base, j] == 0]
A27 = A[np.ix_(non, non)]; val27 = A27.sum(1)
ev27 = np.round(np.linalg.eigvalsh(A27), 6); v27, c27 = np.unique(ev27, return_counts=True)
L27 = np.diag(val27) - A27; lam27 = float(np.sort(np.linalg.eigvalsh(L27))[1])
w = dict(n_points=len(pts), valency=int(A.sum(1)[0]), spectrum={str(v): int(c) for v, c in zip(vals, cnt)}, n_noncollinear=len(non),
         subgraph27_valency=sorted(set(val27.tolist())), subgraph27_spectrum={str(v): int(c) for v, c in zip(v27, c27)}, subgraph27_laplacian_gap=lam27)
print("W33:", w)
json.dump(dict(so5_ferromagnet=rows, w33=w), open(os.path.join(ROOT, "data", "explore_pass12802_so5_rotor.json"), "w"), indent=1)
