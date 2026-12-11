r"""Pass 12857b -- is the sign of the E6 cubic a selection rule for W(3,3) points?
Matrix model: 27 entries of (A,B,C), 45 monomials of N = det A + det B + det C - Tr ABC (18 determinant terms with sign
sgn(sigma), 27 trace terms with sign -1) = the 45 tritangent planes.  Enumerate all 200 partitions of the 27 entries into 9
monomials; the product of the 9 signs is invariant under rephasing of the basis up to one global sign (every entry occurs once).
Identify the 40 W(3,3) points: map entries to E6 weights by an isomorphism of the meeting graphs and take the W(E6)-orbit of
the even determinant partition (pass 12856e).  Test: sign product = +1 exactly on the 40 points?"""
import json, os, io, contextlib, itertools
import numpy as np
import networkx as nxg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
ents = [(X, i, j) for X in range(3) for i in range(3) for j in range(3)]
eid = {e: k for k, e in enumerate(ents)}
mons = []
for X in range(3):
    for perm in itertools.permutations(range(3)):
        sg = int(round(np.linalg.det(np.eye(3)[list(perm)])))
        mons.append((frozenset(eid[(X, i, perm[i])] for i in range(3)), sg))
for i in range(3):
    for j in range(3):
        for k in range(3):
            mons.append((frozenset([eid[(0, i, j)], eid[(1, j, k)], eid[(2, k, i)]]), -1))
assert len(mons) == 45
sign = {m: s for m, s in mons}
planes = [m for m, _ in mons]
# exact covers
cover = []
def search(rem, chosen):
    if not rem: cover.append(list(chosen)); return
    x = min(rem)
    for p in planes:
        if x in p and p <= rem: search(rem - p, chosen + [p])
search(frozenset(range(27)), [])
res = {'partitions': len(cover)}
# meeting graphs and isomorphism
Gm = nxg.Graph(); Gm.add_nodes_from(range(27))
for p in planes:
    for a, b in itertools.combinations(p, 2): Gm.add_edge(a, b)
Ainv_ = np.linalg.inv(A.astype(float))
Gw = nxg.Graph(); Gw.add_nodes_from(range(27))
for i in range(27):
    for j in range(i + 1, 27):
        if abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6: Gw.add_edge(i, j)
res['degrees'] = sorted({d for _, d in Gm.degree()}) + sorted({d for _, d in Gw.degree()})
phi = next(nxg.algorithms.isomorphism.GraphMatcher(Gm, Gw).isomorphisms_iter())
# even determinant partition: cyclic (even) permutations in all three blocks
even = [frozenset(eid[(X, i, (i + s) % 3)] for i in range(3)) for X in range(3) for s in range(3)]
assert all(p in sign for p in even)
key = lambda part: frozenset(frozenset(phi[e] for e in p) for p in part)
start = key(even)
orbit = {frozenset(frozenset(widx[tuple(N @ np.array(wts[i]))] for i in p) for p in start) for _, N in W}
res['W33_point_orbit_size'] = len(orbit)
prod = lambda part: int(np.prod([sign[p] for p in part]))
tab = {}
for part in cover:
    isp = key(part) in orbit
    tab.setdefault(('point' if isp else 'other', prod(part)), 0)
    tab[('point' if isp else 'other', prod(part))] += 1
res['table(type,sign)->count'] = {f'{k[0]},{k[1]:+d}': v for k, v in sorted(tab.items())}
res['sign_rule_exact'] = set(tab) in ({('point', 1), ('other', -1)}, {('point', -1), ('other', 1)})
# composition: number of determinant vs trace monomials per partition, by type
comp = {}
for part in cover:
    nd = sum(1 for p in part if sign[p] != -1 or any(ents[e][0] == ents[next(iter(p))][0] for e in p) and len({ents[e][0] for e in p}) == 1)
    nd = sum(1 for p in part if len({ents[e][0] for e in p}) == 1)
    t = ('point' if key(part) in orbit else 'other', nd, prod(part))
    comp[t] = comp.get(t, 0) + 1
res['(type, #det monomials, sign) -> count'] = {f'{a},{b},{c:+d}': v for (a, b, c), v in sorted(comp.items())}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857b_sign_rule.json'), 'w'), indent=1)
