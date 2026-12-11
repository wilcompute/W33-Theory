r"""Pass 12882a -- balanced three-family split bundles on the Tian-Yau quotient: attacking the Yukawa obstruction.

Parallel result (commits 8816b29, f2d73db): the explicit mirror-free three-family bundle V = (L1+L2+L3)^* has all three families
from one line bundle L1, so the E6 Yukawa 27^3 (which needs one 27 from each SU(3) weight, i.e. one from each L_i) vanishes by
U(1)^2 charge.  A 'balanced' split bundle with index -1 from EACH L_i was shown impossible only at hyperplane Kaehler classes
J = t Hx + s Hy.  Here: the full invariant Kaehler cone.

Construction (independent of the parallel code).  X = (Sx x Sy) cap {x0y0+2x1y1+3x2y3+4x3y2 = 0}, Sx, Sy Fermat cubic surfaces;
free Z3: x -> diag(1,1,w,w^2) x, y -> diag(1,1,w,w^2) y  [corrected in pass 12883: the generator diag(1,1,w^2,w) used below on Sy
spans the same Z3 on Sy, so the invariant lattice and all cover-level results are unchanged].  H^2(X) = H^2(Sx) + H^2(Sy) (Lefschetz).  On each surface the 27 lines
are built explicitly, their meeting graph is identified with the standard model in Z^{1,6} (h, e_1..e_6; lines e_i, h-e_i-e_j,
2h - sum e + e_i), the Z3 action is read off as an integral matrix, and the invariant lattice is computed exactly (rank 3).
Intersections on X for D = a + b (a in H^2(Sx), b in H^2(Sy)), [X] = Hx + Hy:
   D1 D2 D3 = sum_sym (a_i.a_j)(b_k.Hy) + (a_i.Hx)(b_j.b_k);   c2(X) = c2(Sx) + c2(Sy) + Hx Hy;  c2.D = 12(a.Hx) + 12(b.Hy).
chi(O(D)) = D^3/6 + c2.D/12 on the cover, divided by 3 on the free quotient.  Validation: the parallel L1 = (-H, U) gives
quotient index 3.
Search: L1, L2 integral invariant, L3 = -L1-L2; all three quotient indices equal -1 (one net 27 from each); existence of an ample
J = ja + jb (ja, jb ample on the surfaces: positive on all 27 lines) with L1.J^2 = L2.J^2 = 0 (slope zero); necessary Bianchi
condition (c2(X) - c2(V)).J >= 0 with c2(V) = -(1/2) sum c1(L_i)^2."""
import json, os, itertools
import numpy as np
import networkx as nxg
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
w = np.exp(2j * np.pi / 3)
def fermat_lines():
    L = []
    for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        (i, j), (k, l) = pairing
        for a in range(3):
            for b in range(3):
                p1 = np.zeros(4, complex); p1[j] = 1; p1[i] = -w ** a
                p2 = np.zeros(4, complex); p2[l] = 1; p2[k] = -w ** b
                L.append(np.array([p1, p2]))
    return L
def same_line(A, B): return np.linalg.matrix_rank(np.vstack([A, B]), tol=1e-8) == 2
def meet(A, B): return np.linalg.matrix_rank(np.vstack([A, B]), tol=1e-8) == 3
# standard model
std = []
for i in range(6):
    v = np.zeros(7, int); v[1 + i] = 1; std.append(v)
for i, j in itertools.combinations(range(6), 2):
    v = np.zeros(7, int); v[0] = 1; v[1 + i] = -1; v[1 + j] = -1; std.append(v)
for i in range(6):
    v = -np.ones(7, int); v[0] = 2; v[1 + i] = 0; std.append(v)
Q = np.diag([1, -1, -1, -1, -1, -1, -1])
std_meet = lambda u, v: int(u @ Q @ v) == 1
Hcls = np.array([3, -1, -1, -1, -1, -1, -1])
def surface_data(gdiag):
    lines = fermat_lines()
    Gf = nxg.Graph(); Gf.add_nodes_from(range(27))
    Gs = nxg.Graph(); Gs.add_nodes_from(range(27))
    for a, b in itertools.combinations(range(27), 2):
        if meet(lines[a], lines[b]): Gf.add_edge(a, b)
        if std_meet(std[a], std[b]): Gs.add_edge(a, b)
    phi = next(nxg.algorithms.isomorphism.GraphMatcher(Gf, Gs).isomorphisms_iter())
    cls = [std[phi[a]] for a in range(27)]
    g = np.diag(gdiag)
    perm = []
    for A in lines:
        B = (g @ A.T).T
        perm.append(next(k for k in range(27) if same_line(B, lines[k])))
    # integral 7x7 action: solve M cls[a] = cls[perm[a]] using 7 independent lines
    C = np.array(cls).T; Ci = np.array([cls[perm[a]] for a in range(27)]).T
    idx = []
    for a in range(27):
        if np.linalg.matrix_rank(C[:, idx + [a]]) > len(idx): idx.append(a)
        if len(idx) == 7: break
    M = np.rint(Ci[:, idx] @ np.linalg.inv(C[:, idx].astype(float))).astype(int)
    assert np.array_equal(M @ C, Ci)
    return cls, perm, M
def integer_kernel(A):
    """integer basis of {v in Z^n : A v = 0} via column operations (extended Euclid)."""
    A = A.copy().astype(object); m, n = A.shape
    U = np.eye(n, dtype=object)
    r = 0
    for i in range(m):
        # bring a gcd into column r for row i using columns r..n-1
        while True:
            nz = [j for j in range(r, n) if A[i, j] != 0]
            if len(nz) <= 1: break
            jmin = min(nz, key=lambda j: abs(A[i, j]))
            for j in nz:
                if j == jmin: continue
                q = A[i, j] // A[i, jmin]
                A[:, j] -= q * A[:, jmin]; U[:, j] -= q * U[:, jmin]
        nz = [j for j in range(r, n) if A[i, j] != 0]
        if nz:
            j = nz[0]
            A[:, [r, j]] = A[:, [j, r]]; U[:, [r, j]] = U[:, [j, r]]; r += 1
    return np.array(U[:, r:], dtype=int)
out = {}
for name, gd in (('x', [1, 1, w, w * w]), ('y', [1, 1, w * w, w])):
    cls, perm, M = surface_data(gd)
    K = integer_kernel(M - np.eye(7, dtype=int))
    Gram = K.T @ Q @ K
    orbits = []
    seen = set()
    for a in range(27):
        if a in seen: continue
        o = {a}; b = a
        for _ in range(2): b = perm[b]; o.add(b)
        seen |= o; orbits.append(sorted(o))
    # H in the invariant basis
    Hc = np.linalg.lstsq(K.astype(float), Hcls.astype(float), rcond=None)[0]
    out[name] = dict(K=K, Gram=Gram, H=Hc, line_cls=np.array(cls), orbits=orbits, M=M)
    res[f'{name}_invariant_lattice_rank'] = int(K.shape[1])
    res[f'{name}_invariant_gram'] = Gram.tolist()
    res[f'{name}_H_coords'] = [round(float(v), 6) for v in Hc]
    res[f'{name}_line_orbit_sizes'] = sorted(len(o) for o in orbits)
    res[f'{name}_Z3_order_check'] = bool(np.array_equal(np.linalg.matrix_power(M, 3), np.eye(7, dtype=int)))
X, Y = out['x'], out['y']
dot_s = lambda S, u, v: float(u @ S['Gram'] @ v)          # coordinates in the invariant basis
def tri(D1, D2, D3):
    (a1, b1), (a2, b2), (a3, b3) = D1, D2, D3
    s = 0.0
    for (ai, aj, bk) in ((a1, a2, b3), (a1, a3, b2), (a2, a3, b1)):
        s += dot_s(X, ai, aj) * dot_s(Y, bk, Y['H'])
    for (ai, bj, bk) in ((a1, b2, b3), (a2, b1, b3), (a3, b1, b2)):
        s += dot_s(X, ai, X['H']) * dot_s(Y, bj, bk)
    return s
def c2dot(D): a, b = D; return 12 * dot_s(X, a, X['H']) + 12 * dot_s(Y, b, Y['H'])
def chi_cover(D): return tri(D, D, D) / 6 + c2dot(D) / 12
res['check_Hx2Hy'] = tri((X['H'], np.zeros(3)), (X['H'], np.zeros(3)), (np.zeros(3), Y['H']))
res['check_c2_Hx'] = c2dot((X['H'], np.zeros(3)))
# validation: parallel bundle L1 = (-H, U) with U an orbit sum of three disjoint lines (U^2 = -3, H.U = 3)
def orbit_sum_coords(S, o):
    v = sum(S['line_cls'][a] for a in o)
    return np.linalg.lstsq(S['K'].astype(float), v.astype(float), rcond=None)[0]
U_candidates = [orbit_sum_coords(Y, o) for o in Y['orbits'] if abs(dot_s(Y, orbit_sum_coords(Y, o), orbit_sum_coords(Y, o)) + 3) < 1e-9]
res['disjoint_orbit_sums_y'] = len(U_candidates)
Uy = U_candidates[0]
L1par = (-X['H'], Uy)
res['parallel_L1_quotient_index'] = round(chi_cover(L1par) / 3, 6)
# ampleness on a surface: positive on all 27 lines (invariant classes pair equally with lines in an orbit), and self-square > 0
def line_pairings(S, j):
    v = S['K'] @ j
    return [float(v @ Q @ S['line_cls'][a]) for a in range(27)]
def ample(S, j, margin=1e-6):
    return min(line_pairings(S, j)) > margin and dot_s(S, j, j) > margin
# search balanced triples
rng = np.random.default_rng(128821)
coef = list(itertools.product(range(-2, 3), repeat=3))
def isint(x): return abs(x - round(x)) < 1e-9
cands = []
for a1 in coef:
    for b1 in coef:
        L1 = (np.array(a1, float), np.array(b1, float))
        q1 = chi_cover(L1) / 3
        if not isint(q1) or round(q1) != -1: continue
        cands.append(L1)
res['line_bundles_with_quotient_index_-1'] = len(cands)
triples = []
for i, L1 in enumerate(cands):
    for L2 in cands[i + 1:]:
        L3 = (-L1[0] - L2[0], -L1[1] - L2[1])
        q3 = chi_cover(L3) / 3
        if isint(q3) and round(q3) == -1: triples.append((L1, L2, L3))
res['balanced_index_triples'] = len(triples)
# slope zero at an ample J: minimise (L1 J^2)^2 + (L2 J^2)^2 over ample J (parametrise ja, jb freely, penalise non-ampleness)
def slope(L, J): return tri(L, J, J)
def find_J(L1, L2, tries=12):
    best = None
    for _ in range(tries):
        x0 = np.concatenate([X['H'] + rng.normal(scale=0.5, size=3), Y['H'] + rng.normal(scale=0.5, size=3)])
        def f(x):
            J = (x[:3], x[3:])
            pen = sum(max(0, 0.05 - v) ** 2 for v in line_pairings(X, x[:3])) + sum(max(0, 0.05 - v) ** 2 for v in line_pairings(Y, x[3:]))
            nrm = dot_s(X, x[:3], X['H']) + dot_s(Y, x[3:], Y['H'])
            return (slope(L1, J) ** 2 + slope(L2, J) ** 2) / nrm ** 4 + 100 * pen
        r = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-10, fatol=1e-14))
        if best is None or r.fun < best.fun: best = r
    return best
good = []
for (L1, L2, L3) in triples[:400]:
    r = find_J(L1, L2)
    J = (r.x[:3], r.x[3:])
    if r.fun < 1e-12 and ample(X, J[0]) and ample(Y, J[1]):
        # Bianchi necessary condition
        c2V = -0.5 * sum(tri(L, L, J) for L in (L1, L2, L3))          # c2(V).J = -(1/2) sum L^2 J
        c2X = c2dot(J)
        good.append(dict(L1=[list(map(int, L1[0])), list(map(int, L1[1]))], L2=[list(map(int, L2[0])), list(map(int, L2[1]))],
                         L3=[list(map(int, L3[0])), list(map(int, L3[1]))], J=[[round(v, 4) for v in J[0]], [round(v, 4) for v in J[1]]],
                         c2X_dot_J=round(c2X, 4), c2V_dot_J=round(c2V, 4), bianchi_necessary=bool(c2X - c2V >= -1e-9),
                         slopes=[round(slope(L, J), 9) for L in (L1, L2, L3)]))
res['triples_tested'] = min(len(triples), 400)
res['balanced_slope_zero_ample'] = len(good)
res['balanced_slope_zero_ample_bianchi_ok'] = sum(1 for g in good if g['bianchi_necessary'])
res['examples'] = [g for g in good if g['bianchi_necessary']][:5]
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12882a_balanced_tianyau_bundles.json'), 'w'), indent=1, default=str)
