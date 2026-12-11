r"""Pass 12854g -- W(3,3) lines = trinification subalgebras SU(3)^3 of E6?
Count A2 subsystems and mutually orthogonal triples A2 x A2 x A2 in the E6 root system (expect 40), and for each check that
the 27 minuscule weights split into three 9-sets (weights trivial under one A2 factor = the bifundamental blocks
(3,3b,1), (1,3,3b), (3b,1,3)) which are exactly the three grids of a Steiner triad; then the 18 grid tritangent planes are
the determinant terms det L + det Q + det Q^c and the 27 family-point planes are the terms of Tr(L Q Q^c), whose index
triple (i,j,k) is the family-torus coordinate.  Also: the setwise stabiliser of an A2^3 in W(E6) has order 1296."""
import json, os, itertools, io, contextlib
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
G = A.astype(int)                                   # Cartan (root basis inner product)
R = [np.array(r) for r in roots]                    # 72 roots in root coordinates
ip = lambda a, b: int(a @ G @ b)
# A2 subsystems: {a, b, a+b} positive-ish triples with ip(a,b) = -1, as unordered sets of 6 roots
a2s = set()
for a, b in itertools.combinations(range(72), 2):
    if ip(R[a], R[b]) == -1:
        c = R[a] + R[b]
        S = frozenset(tuple(x) for x in (R[a], R[b], c, -R[a], -R[b], -c)); a2s.add(S)
a2s = list(a2s)
orth = lambda S, T: all(ip(np.array(x), np.array(y)) == 0 for x in S for y in T)
triples = [t for t in itertools.combinations(range(len(a2s)), 3) if orth(a2s[t[0]], a2s[t[1]]) and orth(a2s[t[0]], a2s[t[2]]) and orth(a2s[t[1]], a2s[t[2]])]
res = {'A2_subsystems': len(a2s), 'A2xA2xA2_subsystems': len(triples)}
# weights in weight coordinates: pairing <lambda, alpha> = lambda . alpha (weight coords dot root coords)
Ainv_ = np.linalg.inv(A.astype(float))
adj27 = [[int(i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6) for j in range(27)] for i in range(27)]
tri = [frozenset(t) for t in itertools.combinations(range(27), 3) if adj27[t[0]][t[1]] and adj27[t[0]][t[2]] and adj27[t[1]][t[2]]]
def blocks_of(t):
    out = []
    for k in range(3):
        S = a2s[t[k]]
        trivial = frozenset(i for i in range(27) if all(int(np.array(wts[i]) @ np.array(x)) == 0 for x in S))
        out.append(trivial)
    return out
ok_partition = 0; ok_grids = 0; det_terms = 0; trace_terms = 0
for t in triples:
    bl = blocks_of(t)
    if [len(b) for b in bl] == [9, 9, 9] and len(frozenset().union(*bl)) == 27: ok_partition += 1
    # a grid: 9 lines whose tritangent planes inside form 2 parallel classes of 3 (6 planes)
    inside = [[p for p in tri if p <= b] for b in bl]
    if all(len(x) == 6 for x in inside): ok_grids += 1
res['triples_with_three_9_blocks'] = ok_partition; res['triples_whose_blocks_are_grids'] = ok_grids
t0 = triples[0]; bl = blocks_of(t0)
res['planes_inside_blocks'] = sum(1 for p in tri if any(p <= b for b in bl))
res['planes_meeting_all_three_blocks'] = sum(1 for p in tri if all(len(p & b) == 1 for b in bl))
# stabiliser of the A2^3 (setwise) in W(E6)
key = lambda S: frozenset(S)
T0 = set(frozenset(a2s[k]) for k in t0)
stab = 0
for M, N in W:
    img = set(frozenset(tuple(M @ np.array(x)) for x in S) for S in T0)
    if img == T0: stab += 1
res['stabiliser_order'] = stab
res['index_in_WE6'] = 51840 // stab
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854g_trinification.json'), 'w'), indent=1)
