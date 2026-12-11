r"""Pass 12856e -- (a) the Heisenberg centre's 9 orbits on the 27 lines are tritangent planes (the point's partition);
(b) matrix model: for the 4 body-diagonal translation subgroups of Z3^3 (= the 4 W33 points on the trinification line,
pass 12856a3) the orbits on the 27 entries of (A, B, C) are determinant monomials of det A, det B, det C, with a definite
permutation parity per block; the parity pattern (e_A, e_B, e_C) has product +1, i.e. the 9 monomials enter the E6 cubic
N = det A + det B + det C - Tr ABC with sign product +1.  The 4 odd patterns are not translation orbits.
(c) cross-link to the parallel E6 index (commit 8f38b0f7f: 27 = 6 doublets + 15 singlets of a root SU(2)): the doublets of the
root SU(2) of r are the 6 pairs {w, s_r w} of the double-six of r (lines with <w, r> != 0), the singlets the 15 c_ij."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
key = lambda M: M.tobytes()
res = {}
Ainv_ = np.linalg.inv(A.astype(float))
ipw = lambda i, j: float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j]))
meet = lambda i, j: i != j and abs(ipw(i, j) + 2 / 3) < 1e-6
# (a) Heisenberg centre of a W33 point: kernel on its 4 trinifications, order-3 central elements
perp = lambda a, b: B(a, b) == 0
quad = None
for a in iso:
    for b in iso:
        if a < b and perp(a, b):
            S = [c for c in iso if c not in (a, b) and perp(a, c) and perp(b, c)]
            for c in S:
                d = [x for x in S if x != c and perp(c, x)]
                if len(d) == 1: quad = sorted([a, b, c, d[0]]); break
            if quad: break
    if quad: break
act = lambda M, q: ptkey(M @ np.array(q))
kern = [(M, N) for M, N in W if all(act(M, q) == q for q in quad)]
def morder(M):
    k, C = 1, M.copy()
    while not np.array_equal(C, I6): C = C @ M; k += 1
    return k
Hh = [(M, N) for M, N in kern if morder(M) in (1, 3)]
Z = [(M, N) for M, N in Hh if all(np.array_equal(M @ X, X @ M) for X, _ in Hh) and morder(M) == 3]
N0 = Z[0][1]
orbs = {frozenset(widx[tuple(np.linalg.matrix_power(N0, k) @ np.array(wts[i]))] for k in range(3)) for i in range(27)}
res['heisenberg_order'] = len(Hh)
res['centre_orbits'] = len(orbs)
res['centre_orbits_are_tritangent_planes'] = all(all(meet(i, j) for i, j in itertools.combinations(o, 2)) for o in orbs)
# (b) matrix model
ents = [(X, i, j) for X in range(3) for i in range(3) for j in range(3)]
def tr_act(t, e):
    a, b, c = t; X, i, j = e
    sh = [(a, b), (b, c), (c, a)][X]
    return (X, (i + sh[0]) % 3, (j + sh[1]) % 3)
diag = [(1, 1, 1), (1, 1, 2), (1, 2, 1), (2, 1, 1)]
def parity(perm):
    return int(round(np.linalg.det(np.eye(3)[list(perm)])))
out = []
for t in diag:
    orbs_m = {frozenset([e, tr_act(t, e), tr_act(t, tr_act(t, e))]) for e in ents}
    pats = {}
    ok = True
    for o in orbs_m:
        Xs = {e[0] for e in o}
        if len(Xs) != 1: ok = False; continue
        X = Xs.pop(); rows = sorted(o, key=lambda e: e[1])
        if [e[1] for e in rows] != [0, 1, 2] or len({e[2] for e in rows}) != 3: ok = False; continue
        pats.setdefault(X, set()).add(parity([e[2] for e in rows]))
    pattern = [sorted(pats[X]) for X in range(3)]
    out.append({'translation': t, 'orbits_are_det_monomials': ok, 'parity_per_block': pattern,
                'sign_product': int(np.prod([p[0] for p in pattern])) if all(len(p) == 1 for p in pattern) else None})
res['diagonal_subgroups'] = out
res['all_patterns_even_product'] = all(o['sign_product'] == 1 for o in out)
res['distinct_patterns'] = len({tuple(map(tuple, o['parity_per_block'])) for o in out})
# (c) root SU(2) doublets = double-six pairs
r = np.array(roots[-1])
rw = lambda i: int(round(float(np.array(wts[i]) @ r)))       # <w, r> in weight/root pairing (integer)
nonzero = [i for i in range(27) if rw(i) != 0]
sr = lambda w: tuple(np.array(w) - (np.array(w) @ r) * (A @ r))   # s_r on weights: w - <w,r> r (r in weight coords = A r)
pairs = {frozenset([i, widx[sr(wts[i])]]) for i in nonzero}
res['root_pairing_values'] = sorted({rw(i) for i in range(27)})
res['doublets'] = len(pairs); res['singlets'] = 27 - len(nonzero)
res['doublet_pairs_are_skew'] = all(not meet(*tuple(p)) for p in pairs)
# double-six check: the 6 'a' lines (<w,r> = 1) mutually skew, likewise the 6 'b' lines
a6 = [i for i in nonzero if rw(i) == 1]; b6 = [i for i in nonzero if rw(i) == -1]
res['a_sixer_mutually_skew'] = all(not meet(i, j) for i, j in itertools.combinations(a6, 2))
res['b_sixer_mutually_skew'] = all(not meet(i, j) for i, j in itertools.combinations(b6, 2))
res['a_i_meets_b_j_iff_i_ne_j'] = all((widx[sr(wts[i])] == j) == (not meet(i, j)) for i in a6 for j in b6)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12856e_point_partitions_signs.json'), 'w'), indent=1)
