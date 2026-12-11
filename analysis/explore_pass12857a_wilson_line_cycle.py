r"""Pass 12857a -- does the factor-cycling element survive the orbifold Wilson line that breaks E6 -> SU(3)^3?
E8 root lattice (Bourbaki 1-3-4-5-6-7-8, 2 on 4), E6 = nodes 1..6, its centraliser A2' = <alpha_8, -theta>.  Wilson line
W = exp(2 pi i V.H) with V.alpha_4 = 1/3, V.alpha_i = 0 (i = 1,2,3,5,6) [E6 -> A2^3] and V.(alpha_8, -theta) = q (the SU(3)'
part).  g in W(E6) x W(A2') commutes with W iff gV - V lies in the (self-dual) E8 lattice.  For each q: unbroken roots, and
whether some g that cycles the three A2 factors of the unbroken E6 roots commutes with W -- with trivial or nontrivial
W(A2') component (the compensating SU(3)' element)."""
import json, os, itertools
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
edges = [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)]
C = 2 * np.eye(8, dtype=np.int64)
for a, b in edges: C[a, b] = C[b, a] = -1
theta = np.array([2, 3, 4, 6, 5, 4, 3, 2])
assert theta @ C @ theta == 2 and all((theta @ C)[i] == 0 for i in range(7)) and (theta @ C)[7] == 1
# all 240 roots by reflection closure
def refl(r):
    r = np.array(r); return np.eye(8, dtype=np.int64) - np.outer(r, C @ r)      # s_r(v) = v - (r.v) r, column vectors
roots = {tuple(np.eye(8, dtype=np.int64)[i]) for i in range(8)}
fr = list(roots)
S = [refl(np.eye(8, dtype=np.int64)[i]) for i in range(8)]
while fr:
    nx_ = []
    for r in fr:
        for s in S:
            t = tuple(s @ np.array(r))
            if t not in roots: roots.add(t); nx_.append(t)
    fr = nx_
roots = [np.array(r) for r in roots]; assert len(roots) == 240
E6roots = [r for r in roots if r[6] == 0 and r[7] == 0]; assert len(E6roots) == 72
A2p = [r for r in roots if all((r @ C)[i] == 0 for i in range(6))]; assert len(A2p) == 6
# W(E6) and W(A2') as 8x8 integer matrices
def closure(gens):
    I = np.eye(8, dtype=np.int64); G = {I.tobytes(): I}; fr = [I]
    while fr:
        nx_ = []
        for X in fr:
            for g in gens:
                Y = g @ X; k = Y.tobytes()
                if k not in G: G[k] = Y; nx_.append(Y)
        fr = nx_
    return list(G.values())
WE6 = closure([refl(np.eye(8, dtype=np.int64)[i]) for i in range(6)]); assert len(WE6) == 51840
WA2 = closure([refl(np.eye(8, dtype=np.int64)[7]), refl(theta)]); assert len(WA2) == 6
Cf = C.astype(float)
def solveV(q):
    rowsM = [np.eye(8)[i] @ Cf for i in range(6)] + [np.eye(8)[7] @ Cf, -theta @ Cf]
    rhs = [0, 0, 0, 1 / 3, 0, 0, q[0], q[1]]
    return np.linalg.solve(np.array(rowsM), np.array(rhs, float))
# the three A2 factors of the unbroken E6 roots (alpha_4 coefficient = 0 mod 3)
A2cube = [r for r in E6roots if r[3] % 3 == 0]; assert len(A2cube) == 18
comps = []
for r in A2cube:
    for c in comps:
        if any(int(r @ C @ s) != 0 for s in c): c.append(r); break
    else: comps.append([r])
assert sorted(len(c) for c in comps) == [6, 6, 6]
cid = {tuple(r): k for k, c in enumerate(comps) for r in c}
def factor_perm(g):
    im = []
    for c in comps:
        t = {cid.get(tuple(g @ r)) for r in c}
        if len(t) != 1 or None in t: return None
        im.append(t.pop())
    return tuple(im)
cyc_E6 = [g for g in WE6 if factor_perm(g) in ((1, 2, 0), (2, 0, 1))]
res = {'E8_roots': 240, 'cycling_elements_in_W(E6)': len(cyc_E6)}
out = {}
for q in [(0, 0), (Fr(1, 3), 0), (0, Fr(1, 3)), (Fr(1, 3), Fr(1, 3)), (Fr(2, 3), Fr(2, 3))]:
    V = solveV((float(q[0]), float(q[1])))
    pair = lambda r: float(r @ Cf @ V)
    unb = [r for r in roots if abs(pair(r) - round(pair(r))) < 1e-9]
    inlat = lambda x: np.allclose(x, np.round(x), atol=1e-9)
    found_triv = any(inlat(g @ V - V) for g in cyc_E6)
    found_comp = [int(np.trace(u)) for u in WA2 if any(inlat(u @ g @ V - V) for g in cyc_E6)]
    out[f'q=({q[0]},{q[1]})'] = {'unbroken_roots': len(unb), 'unbroken_in_E6': sum(1 for r in unb if r[6] == 0 and r[7] == 0),
                                 'unbroken_in_A2prime': sum(1 for r in unb if any(np.array_equal(r, a) for a in A2p)),
                                 '3V_in_lattice': inlat(3 * V), 'V^2': round(float(V @ Cf @ V), 6),
                                 'cycling_commutes_without_SU3prime': bool(found_triv),
                                 'cycling_commutes_with_W(A2prime)_element_traces': sorted(set(found_comp))}
res['wilson_lines'] = out
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857a_wilson_line_cycle.json'), 'w'), indent=1)
