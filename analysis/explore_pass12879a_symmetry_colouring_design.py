r"""Pass 12879a.
(1) Stabiliser of a Witting state p (648 unitary projective symmetries): order of its 3-core (normal Sylow-3 acting on the 27
    partners), kernel of the action on the 4 lines through p, and the orbit structure on the 200 tritangent-plane partitions of
    p's 27 partners (to compare with a W(3,3)-point stabiliser in the E6 model: orbits of the index-2 subgroup on 200).
(4) Explicit rank-1 quantum 4-colouring from symmetries: psi_{v,c} = U_c |v>, with U_c in the 51840 (anti)unitary symmetries.
    Orthogonality is preserved; the four vectors of each vertex are orthonormal iff g_i^-1 g_j maps every ray to an orthogonal
    ray for i != j.  Search the symmetry group for 'total orthogonal movers' and for 4-element subsets {e, g1, g2, g3} closed
    under the required differences (Klein or cyclic subgroups).
(I) Unitary t-design test of the lifted unitary symmetry group (25920 projective elements): (1/|G|) sum |tr g|^{2t} = t! for a
    unitary t-design (d >= t).
(III) Pauli covariance: which two-qubit Paulis (computational split) permute the 40 rays?"""
import json, os, io, contextlib, itertools, math
import numpy as np
import networkx as nxg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
VW = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
GW = np.array([[np.vdot(VW[a], VW[b]) for b in range(40)] for a in range(40)])
OW = np.abs(GW) < 1e-9; np.fill_diagonal(OW, False)
# GSp(4,3) model and all ray permutations (projective W(E6) = 51840)
J = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
Bs = lambda u, v: int(u @ J @ v) % 3
pts = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
def norm(v):
    v = np.array(v) % 3; i = next(k for k in range(4) if v[k]); return tuple((v * (1 if v[i] == 1 else 2)) % 3)
pidx = {tuple(x): i for i, x in enumerate(pts)}
def tv(v):
    M = np.zeros((4, 4), dtype=int)
    for i in range(4):
        e = np.eye(4, dtype=int)[i]; M[:, i] = (e + Bs(e, v) * v) % 3
    return M
gens = [tv(v) for v in pts] + [np.diag([1, 2, 1, 2])]
GS = {np.eye(4, dtype=int).tobytes(): np.eye(4, dtype=int)}; fr = [np.eye(4, dtype=int)]
while fr:
    nx_ = []
    for X in fr:
        for g in gens:
            Y = (g @ X) % 3
            if Y.tobytes() not in GS: GS[Y.tobytes()] = Y; nx_.append(Y)
    fr = nx_
G1 = nxg.Graph(); G2 = nxg.Graph(); G1.add_nodes_from(range(40)); G2.add_nodes_from(range(40))
for a in range(40):
    for b in range(a + 1, 40):
        if OW[a, b]: G1.add_edge(a, b)
        if Bs(pts[a], pts[b]) == 0: G2.add_edge(a, b)
phi = next(nxg.algorithms.isomorphism.GraphMatcher(G1, G2).isomorphisms_iter()); inv = {v: k for k, v in phi.items()}
def rperm(g): return tuple(inv[pidx[norm((g @ pts[phi[a]]) % 3)]] for a in range(40))
allperms = {}
for g in GS.values():
    q = rperm(g); mult = 'unitary' if np.array_equal((g.T @ J @ g) % 3, J % 3) else 'anti'
    allperms.setdefault(q, mult)
res['symmetry_permutations'] = len(allperms)
unit = [q for q, m in allperms.items() if m == 'unitary']
res['unitary_projective'] = len(unit)
# (4) orthogonal movers
movers = [q for q in allperms if all(OW[v, q[v]] for v in range(40))]
res['total_orthogonal_movers'] = len(movers)
comp = lambda a, b: tuple(a[b[i]] for i in range(40))
invp = lambda a: tuple(sorted(range(40), key=lambda i: a[i]))
mset = set(movers)
found = None
for g1 in movers:
    for g2 in movers:
        if g2 <= g1: continue
        if comp(invp(g1), g2) not in mset: continue
        for g3 in movers:
            if g3 <= g2: continue
            if comp(invp(g1), g3) in mset and comp(invp(g2), g3) in mset:
                found = (g1, g2, g3); break
        if found: break
    if found: break
res['four_mutually_moving_symmetries_found'] = found is not None
if found:
    # build the explicit colouring (ray level) and verify: colour c of vertex v is the ray g_c(v)
    G_ = [tuple(range(40))] + list(found)
    ok_basis = all(OW[G_[i][v], G_[j][v]] for v in range(40) for i in range(4) for j in range(i + 1, 4))
    ok_adj = all(OW[G_[c][v], G_[c][w]] for v in range(40) for w in range(40) if OW[v, w] for c in range(4))
    res['explicit_colouring_verified'] = bool(ok_basis and ok_adj)
    res['colouring_symmetry_types'] = [allperms[g] for g in found]
# (I) unitary design test via unitary lifts
def lift(q):
    M = np.zeros((160, 56), complex)
    for a in range(40):
        for i in range(4):
            for j in range(4): M[4 * a + i, 4 * i + j] = VW[a][j]
            M[4 * a + i, 16 + a] = -VW[q[a]][i]
    _, sv, vh = np.linalg.svd(M)
    U = vh[-1].conj()[:16].reshape(4, 4); return U / abs(np.linalg.det(U)) ** 0.25, sv[-1] < 1e-8
tr = []
for q in unit:
    U, ok = lift(q)
    if ok: tr.append(abs(np.trace(U)) ** 2)
tr = np.array(tr)
res['lifted_unitaries'] = len(tr)
res['unitary_frame_potentials'] = {t: round(float(np.mean(tr ** t)), 6) for t in (1, 2, 3, 4)}
res['unitary_t_design'] = {t: abs(np.mean(tr ** t) - math.factorial(t)) < 1e-6 for t in (1, 2, 3, 4)}
# (1) stabiliser of p
p = 0
stab = [q for q in unit if q[p] == p]
res['stabiliser_unitary_order'] = len(stab)
nb = [a for a in range(40) if a != p and not OW[p, a]]
lines_p = [frozenset(b) for b in [sorted(bb) for bb in bases] if p in b]
ker = [q for q in stab if all(frozenset(q[x] for x in L) == L for L in lines_p)]
res['kernel_on_4_lines'] = len(ker)
def order(q):
    k, x = 1, q
    while x != tuple(range(40)): x = comp(q, x); k += 1
    return k
res['kernel_element_orders'] = dict(sorted(__import__('collections').Counter(order(q) for q in ker).items()))
# (III) Pauli covariance
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1])
pa = {a + b: np.kron(m, n) for a, m in zip('IXYZ', (I2, X, Y, Z)) for b, n in zip('IXYZ', (I2, X, Y, Z))}
def preserves(Pm):
    return all(any(abs(abs(np.vdot(VW[b], Pm @ VW[a])) - 1) < 1e-9 for b in range(40)) for a in range(40))
res['paulis_preserving_witting'] = [k for k, Pm in pa.items() if preserves(Pm)]
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12879a_symmetry_colouring_design.json'), 'w'), indent=1, default=str)
