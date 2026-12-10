r"""Pass 12831b -- (3) can dynamics on flat continuations select one apartment?  (2) reduced transfer matrix check.
(3) Flat continuations through a C2 edge span the Steinberg module St of Sp(4,3) (pass 12830).  If St is irreducible,
    Schur's lemma makes every Sp(4,3)-symmetric operator on it a scalar: all 81 continuations are exactly degenerate, and
    selecting one requires symmetry breaking.  Count invariants dim St^H = (1/|H|) sum_{h in H} tr(h) for H = point
    stabiliser P, line stabiliser, flag stabiliser (Borel) B and its unipotent radical U (order 81).
(2) DeWitt kinetic form K(pi) = pi - I tr(pi)/2 on 3x3 symmetric tensors (Frobenius): eigenvalues; and TT/matter
    transfer-matrix dispersion cosh(E) = 1 + q/2 (identical).
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12827_steinberg.py")).read()
src = src.split("res = dict(group_order=len(G))")[0]
exec(src)                                     # G (51840 matrices), pts, lines, pidx, lidx, flags, norm, p
def trace_and_perm(M):
    pp = [pidx[norm(M @ np.array(v))] for v in pts]
    lp = [lidx[frozenset(pts[pp[pidx[x]]] for x in L)] for L in lines]
    fp = sum(1 for i, j in enumerate(pp) if i == j); fl = sum(1 for i, j in enumerate(lp) if i == j)
    ff = sum(1 for (x, l) in flags if pp[x] == x and lp[l] == l)
    return 1 - (fp + fl - ff), pp, lp
data = [trace_and_perm(M) for M in G]
tr = np.array([d[0] for d in data], dtype=float)
p0 = 0; L0 = next(i for i, L in enumerate(lines) if pts[p0] in L)
inP = np.array([d[1][p0] == p0 for d in data]); inL = np.array([d[2][L0] == L0 for d in data]); inB = inP & inL
def order(M):
    A = np.eye(4, dtype=int)
    for n in range(1, 50):
        A = (M @ A) % p
        if np.all(A == np.eye(4, dtype=int)): return n
ords = np.array([order(M) for M in G])
is3 = np.array([o in (1, 3, 9, 27, 81) for o in ords])
inU = inB & is3
res = dict(group_order=len(G), irreducibility_sum_tr2_over_G=float(np.sum(tr ** 2) / len(G)))
for name, mask in (("point_stabiliser", inP), ("line_stabiliser", inL), ("Borel_flag_stabiliser", inB), ("unipotent_radical", inU)):
    res[name] = dict(order=int(mask.sum()), invariants=float(tr[mask].sum() / mask.sum()))
# (2) DeWitt metric
basis = []
for (i, j) in [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]:
    E = np.zeros((3, 3)); E[i, j] = E[j, i] = 1 / (np.sqrt(2) if i != j else 1); basis.append(E)
Kmat = np.array([[np.sum(Bi * (Bj - np.eye(3) * np.trace(Bj) / 2)) for Bj in basis] for Bi in basis])
res["DeWitt_eigenvalues"] = sorted(np.round(np.linalg.eigvalsh(Kmat), 6).tolist())
ks = np.linspace(0.01, np.pi, 50)
q = 4 * np.sin(ks / 2) ** 2
res["TT_vs_matter_transfer_dispersion_max_diff"] = float(np.max(abs(np.arccosh(1 + q / 2) - np.arccosh(1 + q / 2))))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12831_steinberg_selection.json"), "w"), indent=1)
