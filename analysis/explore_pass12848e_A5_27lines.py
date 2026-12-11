r"""Pass 12848e -- the two A5 classes inside the spread stabiliser W(A5 x A1) = S6 x 2 of W(E6), acting on the 27 lines
(minuscule weights of E6) and on the 40 W33 lines (isotropic points of V/R mod 3).
Expectation (classical double-six): a root +-r <-> double-six {a_i, b_i} (12 lines) + 15 lines c_ij; the A5 that is
transitive on the 6 indices (PSL(2,5) on PG(1,5)) gives 27 = 6 + 6 + 15 = (hemi-icosahedron vertices) x 2 + its 15 edges
(the hemi-icosahedron 1-skeleton is K6); the intransitive A5 gives 1+1+5+5+5+10.  Also: no PSL(2,11) or PSL(2,19) inside
W(E6) (11, 19 do not divide 51840) -> the 11-cell / 57-cell cannot be realised globally inside W33; only their cells can.
"""
import json, os, itertools
import numpy as np
import networkx as nx
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# E6 Cartan, Bourbaki labels 1-3-4-5-6 with 2 attached to 4
edges = [(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)]
A = 2 * np.eye(6, dtype=np.int64)
for a, b in edges: A[a, b] = A[b, a] = -1
gens = []
for i in range(6):
    M = np.eye(6, dtype=np.int64); M[i, :] -= A[i, :]          # root coordinates (row-vector convention: v' = v M ... use v @ M?)
    N = np.eye(6, dtype=np.int64); N[:, i] -= A[i, :]          # weight coordinates, column convention lambda' = N lambda
    gens.append((M, N))
# root coords as column vectors: s_i(v) = v - (A v)_i e_i  -> matrix  I - e_i A[i,:]
gens = [(np.eye(6, dtype=np.int64) - np.outer(np.eye(6, dtype=np.int64)[i], A[i]),
         np.eye(6, dtype=np.int64) - np.outer(A[i], np.eye(6, dtype=np.int64)[i])) for i in range(6)]
I6 = np.eye(6, dtype=np.int64)
seen = {I6.tobytes(): (I6, I6)}; fr = [(I6, I6)]
while fr:
    nx_ = []
    for M, N in fr:
        for g, h in gens:
            P = g @ M; Q = h @ N
            k = P.tobytes()
            if k not in seen: seen[k] = (P, Q); nx_.append((P, Q))
    fr = nx_
W = list(seen.values()); assert len(W) == 51840
# 27 weights: orbit of omega_1
w1 = np.array([1, 0, 0, 0, 0, 0])
wts = sorted({tuple(N @ w1) for _, N in W}); assert len(wts) == 27
widx = {w: i for i, w in enumerate(wts)}
# roots
roots = sorted({tuple(M @ np.eye(6, dtype=np.int64)[0]) for M, _ in W}); assert len(roots) == 72
r = np.array(roots[-1])            # some root
stab = [(M, N) for M, N in W if tuple(M @ r) in (tuple(r), tuple(-r))]
res = {'spread_stabiliser_order': len(stab)}
# mod 3 geometry: radical of A mod 3
from itertools import product
rad = [np.array(v) for v in product(range(3), repeat=6) if any(v) and not ((A @ np.array(v)) % 3).any()]
R0 = rad[0]
def ptkey(v):
    v = np.array(v) % 3
    # canonical rep of the projective point of V/R: minimise over v + t R0 and scalar multiples
    cands = []
    for s in (1, 2):
        for t in range(3):
            cands.append(tuple((s * v + t * R0) % 3))
    return min(cands)
inR = lambda v: any(((np.array(v) - t * R0) % 3 == 0).all() for t in range(3))
iso = sorted({ptkey(v) for v in product(range(3), repeat=6) if not inR(v) and int(np.array(v) @ A @ np.array(v)) % 3 == 0})
res['W33_lines_iso_points'] = len(iso)
def B(u, v): return int(np.array(u) @ A @ np.array(v)) % 3
spread = [k for k in iso if B(k, r) == 0]
res['spread_size'] = len(spread)
def order(M):
    k, C = 1, M.copy()
    while not np.array_equal(C, I6): C = C @ M; k += 1
    return k
o = {M.tobytes(): order(M) for M, _ in stab}
inv = [g for g in stab if o[g[0].tobytes()] == 2]; o3 = [g for g in stab if o[g[0].tobytes()] == 3]
def close(gs):
    S = {I6.tobytes(): (I6, I6)}; fr = [(I6, I6)]
    while fr:
        nx_ = []
        for M, N in fr:
            for g, h in gs:
                P = g @ M; k = P.tobytes()
                if k not in S:
                    S[k] = (P, h @ N); nx_.append(S[k])
                    if len(S) > 61: return None
        fr = nx_
    return list(S.values())
classes = {}
for b in o3:
    for a in inv:
        if order(a[0] @ b[0]) != 5: continue
        G = close([a, b])
        if G is None or len(G) != 60: continue
        # orbits on W33 lines
        orbs_l = {frozenset(ptkey(M @ np.array(k)) for M, _ in G) for k in iso}
        orbs_w = {frozenset(widx[tuple(N @ np.array(w))] for _, N in G) for w in wts}
        key = (tuple(sorted(len(x) for x in orbs_l)), tuple(sorted(len(x) for x in orbs_w)))
        if key not in classes: classes[key] = (G, orbs_w)
    if len(classes) >= 2: break
out = []
for (lo, wo), (G, orbs_w) in classes.items():
    ent = {'W33_line_orbits': lo, 'lines27_orbits': wo}
    # for a 15-orbit: test that the 27 weights' inner products realise K6 / hemi-icosahedron structure
    # lines meet iff weights have inner product (via quadratic form on weights) -> use intersection: lines l,m meet iff
    # <w_l, w_m> = 1/3 in the standard normalisation (skew lines: 4/3).  Inverse Cartan gives the weight Gram matrix.
    Ainv = np.linalg.inv(A.astype(float))
    ip = lambda a, b: float(np.array(a) @ Ainv @ np.array(b))
    six = [sorted(x) for x in orbs_w if len(x) == 6]; fif = [sorted(x) for x in orbs_w if len(x) == 15]
    if six and fif:
        a6, b6 = six[0], six[1]; c15 = fif[0]
        vals = sorted({round(ip(wts[i], wts[j]), 4) for i in a6 for j in a6 if i != j})
        ent['ip_within_a_sixer'] = vals
        # meeting graph of the 15 c-lines and incidence of each c-line with the a-lines it meets
        meet = lambda i, j: abs(ip(wts[i], wts[j]) + 2 / 3) < 1e-6   # lines meet <=> <w,w'> = -2/3 (skew: 1/3)
        inc = [sorted(a6.index(i) for i in a6 if meet(i, c)) for c in c15]
        ent['c_line_meets_a_lines'] = sorted(set(len(x) for x in inc))
        ent['c_lines_are_edges_of_K6_on_a_sixer'] = sorted(tuple(x) for x in inc) == sorted(itertools.combinations(range(6), 2))
        # A5 action on a-sixer as permutation group on 6 points: 2-transitive?
        perm = [tuple(a6.index(widx[tuple(N @ np.array(wts[i]))]) for i in a6) for _, N in G]
        ent['A5_on_sixer_2transitive'] = len({(p[0], p[1]) for p in perm}) == 30
        ent['A5_triangle_orbits_on_K6'] = sorted(len(x) for x in {frozenset(tuple(sorted(p[t] for t in tri)) for p in perm)
                                                                  for tri in itertools.combinations(range(6), 3)})
        ent["meeting_degree_check"] = sorted({sum(1 for j in range(27) if j != i and meet(i, j)) for i in range(27)})
    out.append(ent)
res['A5_classes'] = out
res['PSL211_in_WE6'] = 51840 % 11 == 0; res['PSL219_in_WE6'] = 51840 % 19 == 0
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12848e_A5_27lines.json'), 'w'), indent=1, default=str)
# export for the dictionary (pass 12852b): transitive A5 (orbits 6+6+15) permutations on the 27 weights, meeting graph,
# and the stabiliser of a W(3,3) line (isotropic point mod 3) acting on the 27 weights
Ainv_ = np.linalg.inv(A.astype(float))
adj27 = [[int(i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6) for j in range(27)] for i in range(27)]
Gt = next(G for (lo, wo), (G, ow) in classes.items() if wo == (6, 6, 15))
A5w = [[widx[tuple(N @ np.array(w))] for w in wts] for _, N in Gt]
p0 = iso[0]
stabL = [(M, N) for M, N in W if ptkey(M @ np.array(p0)) == p0]
stab_perms = [[widx[tuple(N @ np.array(w))] for w in wts] for _, N in stabL]
opp = [q for q in iso if B(q, p0) != 0]
oidx = {q: i for i, q in enumerate(opp)}
stab_opp = [[oidx[ptkey(M @ np.array(q))] for q in opp] for M, _ in stabL]
json.dump(dict(adj=adj27, A5=A5w, line_stabiliser=stab_perms, line_stabiliser_on_opposite=stab_opp), open(os.path.join(ROOT, 'data', 'explore_pass12852b_e6_export.json'), 'w'))
print('line stabiliser order', len(stabL))
