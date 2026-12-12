r"""Pass 12885a -- the actual symmetry group of (X, Z3) acting on the 9 balanced triples, compared with the Hessian group action on
the 9 Hesse SIC points (AG(2,3)) of a Witting state's orthocomplement.

Symmetries used: diagonal phase maps x -> diag(a) x, y -> diag(b) y with a_i^3 = b_j^3 = 1 (preserve both Fermat cubics),
preserving p = x0y0 + 2x1y1 + 3x2y3 + 4x3y2 up to scalar (a_i b_sigma(i) constant), modulo the overall scalars; they commute with
g, so they act on the invariant lattices.  Action on lines -> integral 7x7 matrices (pass-12882a marking) -> 3x3 on the invariant
lattice of each surface -> 6x6 on divisor coordinates.  Orbits on the 9 certified triples (as unordered sets of line bundles),
and the permutation group generated: order, transitivity, 2-transitivity, and comparison with AGL(2,3) acting on 9 points."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py')).read().split('\nout = {}')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
w = g['w']
# marking (pass 12882a): surface_data([1,1,w,w^2]) for Sx; Sy used diag(1,1,w^2,w) (same group, same marking procedure)
def marking(gdiag):
    cls, perm, M = g['surface_data'](gdiag)
    K = g['integer_kernel'](M - np.eye(7, dtype=int))
    return np.array(cls), K
clsX, KX = marking([1, 1, w, w * w]); clsY, KY = marking([1, 1, w * w, w])
lines = g['fermat_lines']()
def line_perm(diag):
    D = np.diag(diag); out = []
    for A in lines:
        B = (D @ A.T).T
        out.append(next(k for k in range(27) if g['same_line'](B, lines[k])))
    return out
def lattice_action(diag, cls, K):
    pm = line_perm(diag)
    C = cls.T; Ci = np.array([cls[pm[a]] for a in range(27)]).T
    idx = []
    for a in range(27):
        if np.linalg.matrix_rank(C[:, idx + [a]]) > len(idx): idx.append(a)
        if len(idx) == 7: break
    M = np.rint(Ci[:, idx] @ np.linalg.inv(C[:, idx].astype(float))).astype(int)
    assert np.array_equal(M @ C, Ci)
    # restriction to invariant lattice: M K = K R
    R = np.rint(np.linalg.lstsq(K.astype(float), (M @ K).astype(float), rcond=None)[0]).astype(int)
    assert np.array_equal(M @ K, K @ R), 'not invariant-lattice preserving'
    return R
sigma = [0, 1, 3, 2]
syms = []
for a in itertools.product(range(3), repeat=4):
    for b in itertools.product(range(3), repeat=4):
        if a[0] != 0 or b[0] != 0: continue                      # mod scalars on each factor
        s = {(a[i] + b[sigma[i]]) % 3 for i in range(4)}
        if len(s) == 1: syms.append((a, b))
res = dict(diagonal_symmetries_mod_scalars=len(syms))
mats = []
for a, b in syms:
    Rx = lattice_action([w ** k for k in a], clsX, KX); Ry = lattice_action([w ** k for k in b], clsY, KY)
    R6 = np.zeros((6, 6), int); R6[:3, :3] = Rx; R6[3:, 3:] = Ry
    mats.append(R6)
# normaliser element tau: (x, y) -> (P y, P x), P swaps coordinates 2 and 3 (preserves both cubics and p; conjugates g -> g^2)
Pm = np.eye(4); Pm[[2, 3]] = Pm[[3, 2]]
permP = []
for A in lines:
    B = (Pm @ A.T).T
    permP.append(next(k for k in range(27) if g['same_line'](B, lines[k])))
def transfer(cls_from, cls_to, K_from, K_to):
    C = cls_from.T; Ci = np.array([cls_to[permP[a]] for a in range(27)]).T
    idx = []
    for a in range(27):
        if np.linalg.matrix_rank(C[:, idx + [a]]) > len(idx): idx.append(a)
        if len(idx) == 7: break
    N = np.rint(Ci[:, idx] @ np.linalg.inv(C[:, idx].astype(float))).astype(int)
    assert np.array_equal(N @ C, Ci)
    R = np.rint(np.linalg.lstsq(K_to.astype(float), (N @ K_from).astype(float), rcond=None)[0]).astype(int)
    assert np.array_equal(N @ K_from, K_to @ R)
    return R
Rxy = transfer(clsX, clsY, KX, KY); Ryx = transfer(clsY, clsX, KY, KX)
tau = np.zeros((6, 6), int); tau[3:, :3] = Rxy; tau[:3, 3:] = Ryx
mats.append(tau); res['tau_included'] = True
uniq = {m.tobytes(): m for m in mats}
res['distinct_lattice_actions'] = len(uniq)
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
triples = [frozenset(tuple(v) for v in c['L']) for c in cert]
# act on divisor coordinates: L (row) -> R6 applied to coordinates: coordinates transform by R (lattice basis K, coords column)
perms = []
for m in uniq.values():
    img = []
    for T in triples:
        TT = frozenset(tuple(int(x) for x in (m @ np.array(v))) for v in T)
        img.append(triples.index(TT) if TT in triples else None)
    perms.append(img)
res['all_map_triples_to_triples'] = all(None not in p for p in perms)
good = [tuple(p) for p in perms if None not in p]
# generated permutation group
G = {tuple(range(9))}; frontier = list(G)
while frontier:
    new = []
    for p in frontier:
        for q in good:
            r = tuple(q[p[i]] for i in range(9))
            if r not in G: G.add(r); new.append(r)
    frontier = new
res['group_order_on_triples'] = len(G)
orbits = []; seen = set()
for i in range(9):
    if i in seen: continue
    o = {p[i] for p in G}; seen |= o; orbits.append(sorted(o))
res['orbits'] = orbits
res['transitive'] = len(orbits) == 1
res['two_transitive'] = len({(p[0], p[1]) for p in G}) == 72 if len(orbits) == 1 else False
res['AGL23_order'] = 432; res['ASL23_order'] = 216; res['translations_order'] = 9
res['regular_on_9'] = len(G) == 9 and len(orbits) == 1
res['is_elementary_abelian_3^2'] = len(G) == 9 and all(all(p[p[p[i]]] == i for i in range(9)) for p in G)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12885a_triple_symmetry_hesse.json'), 'w'), indent=1)
