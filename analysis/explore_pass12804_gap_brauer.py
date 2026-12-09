r"""Pass 12804 (3): the exact gap theorem for the SO(m)-vector link ferromagnet, reduced to the trace sectors.
H' = H + J|E| = J sum_e (1 - P_e + K_e) lies in the Brauer algebra B_n(m).  Let T = totally traceless tensors (kernel of every K_ij).
 * T and T^perp are invariant (K_e T = 0, P_e T = T).  On T, H' = J sum (1 - P_e) is the interchange process, so by Caputo-Liggett-Richthammer
   its spectrum above the ground multiplet (the harmonic irrep, which lies in T) starts exactly at J lambda2.
 * Hence: gap = J lambda2  iff  min spec(H'|T^perp) >= J lambda2.  We compute that margin on many small graphs (m = 5, n = 2..5).
 * Complete graph, all n, m: H' = J[C(n,2) - (C2_tot - n(m-1))/2]; gaps 2n/2 = n (sector (n-1,1)) and 2n+m-4 (sector (n-2)); so gap = J n = J lambda2.
usage: py -3 analysis/explore_pass12804_gap_brauer.py"""
import itertools, json, os
import numpy as np
from scipy.sparse import csr_matrix, kron, identity
from scipy.linalg import null_space
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
m = 5
def two_site_ops():
    d = m * m; P = np.zeros((d, d)); K = np.zeros((d, d))
    for a in range(m):
        for b in range(m): P[b * m + a, a * m + b] = 1
    v = np.zeros(d)
    for a in range(m): v[a * m + a] = 1
    K = np.outer(v, v); return P, K
P2, K2 = two_site_ops()
def pair_op(O, i, j, n):
    # embed a two-site operator O on sites (i, j) of n sites (i < j)
    perm = [i, j] + [k for k in range(n) if k not in (i, j)]
    full = np.kron(O, np.eye(m ** (n - 2))).reshape([m] * (2 * n))
    inv = np.argsort(perm)
    full = full.transpose(list(inv) + [n + x for x in inv])
    return full.reshape(m ** n, m ** n)
graphs = {"path": lambda n: [(i, i + 1) for i in range(n - 1)], "cycle": lambda n: [(i, (i + 1) % n) for i in range(n)],
          "star": lambda n: [(0, i) for i in range(1, n)], "complete": lambda n: [(i, j) for i in range(n) for j in range(i + 1, n)],
          "paw": lambda n: [(0, 1), (1, 2), (2, 0), (2, 3)] + [(3 + k, 4 + k) for k in range(n - 4)]}
rows = []
for n in (2, 3, 4, 5):
    Ks = {(i, j): pair_op(K2, i, j, n) for i in range(n) for j in range(i + 1, n)}
    Ps = {(i, j): pair_op(P2, i, j, n) for i in range(n) for j in range(i + 1, n)}
    stack = np.vstack([Ks[e] for e in Ks]) if n >= 2 else None
    Tbasis = null_space(stack, rcond=1e-10)                       # totally traceless subspace
    Q = Tbasis @ Tbasis.T; Qp = np.eye(m ** n) - Q
    for gname, gf in graphs.items():
        if gname == "paw" and n < 4: continue
        if gname == "cycle" and n < 3: continue
        E = gf(n); Hp = sum(np.eye(m ** n) - Ps[tuple(sorted(e))] + Ks[tuple(sorted(e))] for e in E)
        ev_all = np.sort(np.linalg.eigvalsh(Hp)); deg = int(np.sum(ev_all < 1e-8)); gap = ev_all[deg]
        # spectrum on T^perp: eigenvalues of Qp Hp Qp on range(Qp)
        U = null_space(Q, rcond=1e-10)                              # orthonormal basis of T^perp
        evp = np.linalg.eigvalsh(U.T @ Hp @ U); trace_min = float(evp.min())
        Lap = np.zeros((n, n))
        for (i, j) in E: Lap[i, i] += 1; Lap[j, j] += 1; Lap[i, j] -= 1; Lap[j, i] -= 1
        lam2 = float(np.sort(np.linalg.eigvalsh(Lap))[1])
        rows.append(dict(n=n, graph=gname, gap=float(gap), lambda2=lam2, trace_sector_min=trace_min, margin=trace_min / lam2, dim_T=int(Tbasis.shape[1])))
        print("n=%d %-8s gap %.4f  lambda2 %.4f  min on trace sectors %.4f  margin x%.3f" % (n, gname, gap, lam2, trace_min, trace_min / lam2))
cg = [dict(n=n, m=mm, gap_formula=n, trace_sector_gap=2 * n + mm - 4) for n in range(2, 41) for mm in (3, 5, 6)]
json.dump(dict(rows=rows, complete_graph_all_n=cg), open(os.path.join(ROOT, "data", "explore_pass12804_gap_brauer.json"), "w"), indent=1)
print("min margin over all graphs:", round(min(r["margin"] for r in rows), 4))
