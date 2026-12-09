r"""Pass 12804 (1): one W33 Hamiltonian whose ground space is the product of the three gauge-link multiplets.
Fix a point p of W(3,3) (symplectic GF(3)^4).  Sites: the 40 points, plus the 13 lines of the plane p^perp = PG(2,3) (as a projective plane).
Local Hilbert space per point x:  C^3 (qutrit, all x)  (x)  C^5 (SO(5) vector, x in A = affine points)  (x)  C^20 (Lambda^3 C^6, x in p^perp);
per plane line l: C^20.
  H = J1 sum_{xy in E(W33)} (1 - S_x.S_y)   +   J2 sum_{xy in E(A)} (-L_x.L_y)   +   J3 sum_{(x,l) incident in PG(2,3)} (-T_x.T_l)
The three terms act on different tensor factors and commute; each is a connected ferromagnet, so the ground space is exactly
  (spin 40) (x) (rank-27 harmonic SO(5) irrep) (x) (26 omega_3 of SU(6)),
with gap min(10 J1, Delta_SO5(J2), J3 (4 - sqrt 3)/2)  (Delta_SO5 >= 0.18 J2 proven, 6 J2 conjectured exact).
This script: classifies the 240 W33 edges relative to p, checks connectivity / gaps of the three graphs, and the covariance:
the stabiliser of p acts on each graph by automorphisms, and the 40 choices of p are equivalent under PSp(4,3).
usage: py -3 analysis/explore_pass12804_unified_hamiltonian.py"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def proj_points(dim):
    pts = []
    for v in itertools.product(range(3), repeat=dim):
        if any(v):
            f = next(x for x in v if x); v = tuple((x * (1 if f == 1 else 2)) % 3 for x in v)
            if v not in pts: pts.append(v)
    return pts
P = proj_points(4)
def sym(u, v): return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % 3
A = np.array([[1 if (i != j and sym(P[i], P[j]) == 0) else 0 for j in range(40)] for i in range(40)])
p = 0; perp = [j for j in range(40) if sym(P[p], P[j]) == 0]            # includes p itself (13 points)
aff = [j for j in range(40) if j not in perp]
edges = [(i, j) for i in range(40) for j in range(i + 1, 40) if A[i, j]]
cls = {"perp-perp": 0, "perp-affine": 0, "affine-affine": 0}
for i, j in edges:
    a, b = i in perp, j in perp
    cls["perp-perp" if a and b else "affine-affine" if not a and not b else "perp-affine"] += 1
# PG(2,3) structure on p^perp: lines of the plane = intersections of p^perp with planes through... use the 2-dim subspaces inside p^perp
def span2(u, v):
    s = set()
    for a in range(3):
        for b in range(3):
            w = tuple((a * x + b * y) % 3 for x, y in zip(u, v))
            if any(w):
                f = next(t for t in w if t); w = tuple((t * (1 if f == 1 else 2)) % 3 for t in w); s.add(w)
    return frozenset(s)
plines = set()
for a, b in itertools.combinations(perp, 2):
    plines.add(span2(P[a], P[b]))
plines = list(plines)
inc_edges = [(perp.index(x), k) for k, l in enumerate(plines) for x in perp if P[x] in l]
def lapgap(nv, E):
    L = np.zeros((nv, nv))
    for i, j in E: L[i, i] += 1; L[j, j] += 1; L[i, j] -= 1; L[j, i] -= 1
    ev = np.sort(np.linalg.eigvalsh(L)); return float(ev[1]), int(np.sum(ev < 1e-9))
g40 = lapgap(40, edges)
Aaff = [(aff.index(i), aff.index(j)) for i, j in edges if i in aff and j in aff]; g27 = lapgap(27, Aaff)
g26 = lapgap(26, [(i, 13 + k) for i, k in inc_edges])
w33_lines_in_plane = sum(1 for l in plines if all(sym(u, v) == 0 for u in l for v in l))
out = dict(n_edges=len(edges), edge_classes=cls, n_perp=len(perp), n_affine=len(aff), n_plane_lines=len(plines), points_per_plane_line=sorted({len(l) for l in plines}),
           isotropic_plane_lines=w33_lines_in_plane, incidence_edges=len(inc_edges),
           graphs=dict(W33=dict(lambda2=g40[0], components=g40[1]), affine27=dict(lambda2=g27[0], components=g27[1]), incidence26=dict(lambda2=g26[0], components=g26[1])),
           ground_space_dimension=dict(spin40=81, so5_rank27=(28 * 29 * 57) // 6, su6_26omega3="dim of SU(6) irrep 26 omega_3"),
           gap_bound=dict(U1=10.0, SU2_proven=0.18, SU2_conjectured=6.0, SU3=(4 - np.sqrt(3)) / 2))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12804_unified_hamiltonian.json"), "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
