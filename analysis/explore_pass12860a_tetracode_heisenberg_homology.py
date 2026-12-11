r"""Pass 12860a.
(1) Tetracode = symplectic evaluation code: for a point p of W(3,3) (F_3^4, symplectic J), the quotient p^perp/p is a symplectic
    plane; its 4 projective points are the 4 lines of W(3,3) through p (the 4 trinifications of p).  C = {(<v, r_i>)_i : v in
    p^perp/p} is a [4,2,3]_3 code = the tetracode (the glue of E8/A2^4, pass 12859b).  The stabiliser of p in GSp(4,3) acts on
    p^perp/p through GL(2,3) (order 48 = |Aut tetracode|) with kernel of order 54 containing the Heisenberg group.
(2) Heisenberg centre as a measurable phase: lift two non-commuting Heisenberg elements to unitaries on the Witting states (C^4)
    and compute the eigenvalues of their group commutator (lift phases cancel): expected 1 on the ray of p, omega^{+-1} on p^perp.
(3) First homology of the triangle (clique) complex of the non-orthogonality graph over Q, F_2, F_3: b1 = 0 means every cycle
    phase is a product of triangle phases (explains the cone points of pass 12859a).
(4) Space-group selection for Z3 twisted couplings: fixed points f1,f2,f3 couple iff f1+f2+f3 = 0, i.e. they are equal or form
    a line of AG(3,3); the 117 lines split by direction support 1/2/3 (worldsheet-instanton suppression ~ eps^support); the 4
    support-3 (diagonal) parallel classes are the 4 W(3,3) points on the trinification line (pass 12856a3)."""
import json, os, io, contextlib, itertools
import numpy as np
import networkx as nxg
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
J = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
Bs = lambda u, v: int(u @ J @ v) % 3
pts = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
def norm(v):
    v = np.array(v) % 3; i = next(k for k in range(4) if v[k]); return tuple((v * (1 if v[i] == 1 else 2)) % 3)
pidx = {tuple(p): i for i, p in enumerate(pts)}
# GSp(4,3): transvections + similitude
gens = [(np.eye(4, dtype=int) + np.outer(v, v @ J.T) * 1) % 3 for v in pts]   # x -> x + B(x,v) v  : matrix I + v (J^T v)^T ... check below
def tv(v):
    M = np.zeros((4, 4), dtype=int)
    for i in range(4):
        e = np.eye(4, dtype=int)[i]; M[:, i] = (e + Bs(e, v) * v) % 3
    return M
gens = [tv(v) for v in pts] + [np.diag([1, 2, 1, 2])]
assert all(all(Bs(g @ a, g @ b) in (Bs(a, b), (2 * Bs(a, b)) % 3) for a in pts[:6] for b in pts[:6]) for g in gens)
G = {np.eye(4, dtype=int).tobytes(): np.eye(4, dtype=int)}; fr = [np.eye(4, dtype=int)]
while fr:
    nx_ = []
    for X in fr:
        for g in gens:
            Y = (g @ X) % 3; k = Y.tobytes()
            if k not in G: G[k] = Y; nx_.append(Y)
    fr = nx_
G = list(G.values()); res['GSp43_order'] = len(G)
p = pts[0]
stab = [g for g in G if norm(g @ p) == tuple(p)]
res['point_stabiliser_order'] = len(stab)
pperp = [np.array(v) for v in itertools.product(range(3), repeat=4) if Bs(np.array(v), p) == 0]
# basis u1,u2 of a complement of p inside p^perp
u1 = next(v for v in pperp if v.any() and norm(v) != tuple(p))
u2 = next(v for v in pperp if all(((v - a * u1 - b * p) % 3).any() for a in range(3) for b in range(3)))
def coords(w):          # w in p^perp -> (a,b) with w = a u1 + b u2 mod p
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if not ((w - a * u1 - b * u2 - c * p) % 3).any(): return (a, b)
def induced(g):
    c1, c2 = coords((g @ u1) % 3), coords((g @ u2) % 3)
    return np.array([[c1[0], c2[0]], [c1[1], c2[1]]]) % 3
imgs = {induced(g).tobytes() for g in stab}
res['image_in_GL23'] = len(imgs)
res['kernel_order'] = len(stab) // len(imgs)
# tetracode from the quotient: 4 points of the plane, reps r_i; form on quotient Bq(x,y) = B(x u1 + .. , y ...)
plane = [np.array(v) for v in itertools.product(range(3), repeat=2)]
reps = [np.array(v) for v in [(1, 0), (0, 1), (1, 1), (1, 2)]]
lift = lambda v: (v[0] * u1 + v[1] * u2) % 3
code = sorted({tuple(Bs(lift(v), lift(r)) for r in reps) for v in plane})
wt = Counter(sum(1 for x in w if x) for w in code)
res['quotient_code'] = dict(words=len(code), weight_enumerator={int(k): v for k, v in sorted(wt.items())})
res['is_tetracode'] = len(code) == 9 and dict(wt) == {0: 1, 3: 8}
# the 4 points of the quotient plane = the 4 lines through p
lines_through_p = {frozenset(norm((a * p + b * lift(r)) % 3) for a in range(3) for b in range(3) if (a, b) != (0, 0)) for r in reps}
res['lines_through_p_from_quotient_points'] = len(lines_through_p)
res['lines_totally_isotropic'] = all(Bs(np.array(x), np.array(y)) == 0 for L in lines_through_p for x in L for y in L)
# (2) Heisenberg commutator on the Witting states
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
keep = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = keep
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
G1 = nxg.Graph(); G2 = nxg.Graph(); G1.add_nodes_from(range(40)); G2.add_nodes_from(range(40))
for a in range(40):
    for b in range(a + 1, 40):
        if orth[a, b]: G1.add_edge(a, b)
        if Bs(pts[a], pts[b]) == 0: G2.add_edge(a, b)
phi = next(nxg.algorithms.isomorphism.GraphMatcher(G1, G2).isomorphisms_iter()); inv = {v: k for k, v in phi.items()}
def ray_perm(g): return [inv[pidx[norm((g @ pts[phi[a]]) % 3)]] for a in range(40)]
basis = next(b for b in itertools.combinations(range(40), 4) if all(orth[x, y] for x, y in itertools.combinations(b, 2)))
def lift_unitary(g):
    """solve U v_a = c_a w_a (a = 0..39) for U (16 unknowns) and c (40 unknowns): null space of a 160 x 56 complex system."""
    pi = ray_perm(g)
    M = np.zeros((160, 56), complex)
    for a in range(40):
        for i in range(4):
            for j in range(4): M[4 * a + i, 4 * i + j] = Vr[a][j]
            M[4 * a + i, 16 + a] = -Vr[pi[a]][i]
    u, sv, vh = np.linalg.svd(M)
    nulldim = int((sv < 1e-9).sum()) + (56 - 160 if 56 > 160 else 0)
    U = vh[-1].conj()[:16].reshape(4, 4); U = U / abs(np.linalg.det(U)) ** 0.25
    ok = nulldim == 1 and np.allclose(U.conj().T @ U, np.eye(4), atol=1e-8)
    return U, ok
kern = [g for g in stab if induced(g).tobytes() == np.eye(2, dtype=int).tobytes()]
def order(g):
    k, X = 1, g.copy()
    while not (np.array_equal(X, np.eye(4, dtype=int)) or np.array_equal(X, 2 * np.eye(4, dtype=int) % 3)): X = (X @ g) % 3; k += 1
    return k
H = [g for g in kern if order(g) == 3]
comm = lambda a, b: np.array_equal((a @ b) % 3, (b @ a) % 3) or np.array_equal((a @ b) % 3, (2 * b @ a) % 3)
res['heisenberg_elements_order3_in_kernel'] = len(H)
x, y = next((a, b) for a in H for b in H if not comm(a, b))
Ux, okx = lift_unitary(x); Uy, oky = lift_unitary(y)
C = Ux @ Uy @ np.linalg.inv(Ux) @ np.linalg.inv(Uy)
ev = np.linalg.eigvals(C)
res['heisenberg_lifts_unitary'] = bool(okx and oky)
res['commutator_eigenphases_deg'] = sorted(int(round(np.degrees(np.angle(e)))) for e in ev)
rp = inv[pidx[tuple(p)]]
res['ray_of_p_eigenvalue'] = complex(np.round(np.vdot(Vr[rp], C @ Vr[rp]), 6)).__repr__()
# (3) homology of the clique complex
edges = [(a, b) for a in range(40) for b in range(a + 1, 40) if not orth[a, b]]
eid = {e: i for i, e in enumerate(edges)}
tris = [(a, b, c) for a, b, c in itertools.combinations(range(40), 3) if not (orth[a, b] or orth[b, c] or orth[a, c])]
D2 = np.zeros((len(edges), len(tris)), dtype=np.int64)
for j, (a, b, c) in enumerate(tris):
    D2[eid[(b, c)], j] = 1; D2[eid[(a, c)], j] = -1; D2[eid[(a, b)], j] = 1
def rank_mod(M, q):
    M = M.copy() % q; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; inv_ = pow(int(M[r, c]), -1, q); M[r] = (M[r] * inv_) % q
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % q
        r += 1
        if r == rows: break
    return r
rQ = int(np.linalg.matrix_rank(D2.astype(float)))
res['clique_complex'] = dict(V=40, E=len(edges), T=len(tris), rank_d2_Q=rQ, rank_d2_F2=rank_mod(D2, 2), rank_d2_F3=rank_mod(D2, 3))
res['b1'] = {k: len(edges) - 39 - v for k, v in (('Q', rQ), ('F2', res['clique_complex']['rank_d2_F2']), ('F3', res['clique_complex']['rank_d2_F3']))}
# (4) AG(3,3) lines by support
pts3 = list(itertools.product(range(3), repeat=3))
lines = {frozenset(tuple((np.array(a) + k * np.array(d)) % 3) for k in range(3))
         for a in pts3 for d in pts3 if any(d)}
dirs = Counter()
for L in lines:
    a, b, c = [np.array(x) for x in sorted(L)]
    d = (b - a) % 3
    dirs[int(sum(1 for x in d if x))] += 1
res['AG33_lines_by_support'] = dict(sorted(dirs.items()))
res['parallel_classes_by_support'] = {1: 3, 2: 6, 3: 4}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12860a_tetracode_heisenberg_homology.json'), 'w'), indent=1)
