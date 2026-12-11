r"""Pass 12865a -- cross-links with the parallel D4 / condensation work (commits 202bc04e0, af98669bd, 9825a17fc, 6598f9179).
(X1) D4 triality inside W(E6): the stabiliser of a tritangent plane (45 of them = the 45 remaining points of PG(4,3)) has order
     1152 = |W(F4)|, acts on the plane's 3 lines as S3 (triality) with kernel of order 192 = |W(D4)|.
(X2) The parallel E6 + A2 -> E8 Z12 condensation has glue Z3 (162 = 2 x 27 x 3 roots); from the tetracode (pass 12859b): the
     words vanishing at the A2' coordinate form the E6 sub-glue, and tetracode / shortened = Z3 = the E6 x A2 glue.
(X3) The parallel branching 27 = 16_1 + 10_-2 + 1_4 (E6 > D5 x U(1)) is the line incidence of the cubic surface: a line, the
     10 lines meeting it, the 16 skew to it.
(X4) Their homological image of order 48 (D4/2D4, passive 96) maps onto S3 (triality) WITHOUT a splitting S3.  Our order-48 group
     at a W(3,3) point is GL(2,3) acting on the tetracode p^perp/p; compare element-order statistics and test whether GL(2,3)
     -> S3 (via PGL(2,3) = S4 -> S3) splits, i.e. whether the mod-3 structure realises triality as a subgroup."""
import json, os, io, contextlib, itertools, sys
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
res = {}
Ainv_ = np.linalg.inv(A.astype(float))
ip = lambda i, j: float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j]))
meet = lambda i, j: i != j and abs(ip(i, j) + 2 / 3) < 1e-6
planes = [frozenset(t) for t in itertools.combinations(range(27), 3) if meet(t[0], t[1]) and meet(t[0], t[2]) and meet(t[1], t[2])]
res['tritangent_planes'] = len(planes)
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
pl = sorted(planes[0])
stab = [(M, N) for M, N in W if frozenset(img(N, i) for i in pl) == planes[0]]
res['plane_stabiliser_order'] = len(stab)
acts = Counter(tuple(pl.index(img(N, i)) for i in pl) for M, N in stab)
res['action_on_3_lines'] = len(acts)
kern = [(M, N) for M, N in stab if all(img(N, i) == i for i in pl)]
res['kernel_order'] = len(kern)
I6m = np.eye(6, dtype=np.int64)
isrefl = lambda M: np.linalg.matrix_rank(M - I6m) == 1 and np.array_equal(M @ M, I6m)
res['reflections_in_kernel'] = sum(1 for M, _ in kern if isrefl(M))
res['reflections_in_stabiliser'] = sum(1 for M, _ in stab if isrefl(M))
# (X3) 27 = 1 + 10 + 16
res['line_meets'] = Counter(sum(1 for j in range(27) if meet(i, j)) for i in range(27)).most_common()
res['27 = 1 + 10 + 16'] = res['line_meets'] == [(10, 27)]
# (X2) tetracode -> E6 x A2 glue
G = np.array([[1, 1, 1, 0], [0, 1, 2, 1]])
C = sorted({tuple((a * G[0] + b * G[1]) % 3) for a in range(3) for b in range(3)})
short = [c for c in C if c[3] == 0]
cos = Counter(c[3] for c in C)
res['tetracode_words_by_A2prime_coordinate'] = {int(k): v for k, v in cos.items()}
res['E8_glue_over_E6xA2_is_Z3'] = len(C) // len(short) == 3 and len(short) == 3
res['roots_per_class_check'] = {'E6+A2': 72 + 6, '(27,3)+(27b,3b)': 2 * 27 * 3, 'total': 72 + 6 + 162}
# (X4) GL(2,3) structure and triality section
GL = [np.array(m).reshape(2, 2) for m in itertools.product(range(3), repeat=4) if round(np.linalg.det(np.array(m).reshape(2, 2))) % 3]
def order(Mx):
    k, X = 1, Mx % 3
    while not np.array_equal(X, np.eye(2, dtype=int)): X = (X @ Mx) % 3; k += 1
    return k
res['GL23_order'] = len(GL)
res['GL23_element_orders'] = dict(sorted(Counter(order(g) for g in GL).items()))
P4 = [np.array(v) for v in [(1, 0), (0, 1), (1, 1), (1, 2)]]
def nrm2(v):
    v = v % 3; i = 0 if v[0] else 1; return tuple((v * (1 if v[i] == 1 else 2)) % 3)
pidx = {nrm2(p): k for k, p in enumerate(P4)}
pairings = [frozenset([frozenset([0, 1]), frozenset([2, 3])]), frozenset([frozenset([0, 2]), frozenset([1, 3])]), frozenset([frozenset([0, 3]), frozenset([1, 2])])]
def to_S3(g):
    pi = [pidx[nrm2(g @ p)] for p in P4]
    return tuple(pairings.index(frozenset(frozenset(pi[x] for x in pr) for pr in P)) for P in pairings)
images = Counter(to_S3(g) for g in GL)
res['GL23_onto_S3'] = len(images) == 6
ident = (0, 1, 2)
sections = []
for a in GL:
    if order(a) != 2: continue
    sa = to_S3(a)
    if sa == ident or sum(sa[i] == i for i in range(3)) != 1: continue
    for b in GL:
        if order(b) != 3: continue
        sb = to_S3(b)
        if sb == ident: continue
        if np.array_equal((a @ b @ a) % 3, (b @ b) % 3): sections.append((a.tolist(), b.tolist()))
res['GL23_triality_sections'] = len(sections)
res['GL23_example_section'] = sections[0] if sections else None
# parallel group: element orders of their 48 matrices (D4/2D4 homological image)
sys.path.insert(0, HERE)
try:
    with contextlib.redirect_stdout(io.StringIO()):
        from toe_20261211_exceptional_geometry_qec import S as S_, B as B_
    Mp = [np.rint(np.linalg.solve(B_, a @ B_ / 2)).astype(int) % 2 for a in S_]
    uniq = {tuple(m.flat): m for m in Mp}
    def order2(Mx):
        k, X = 1, Mx % 2
        while not np.array_equal(X, np.eye(4, dtype=int)): X = (X @ Mx) % 2; k += 1
        return k
    res['parallel_48_group_order'] = len(uniq)
    res['parallel_48_element_orders'] = dict(sorted(Counter(order2(m) for m in uniq.values()).items()))
except Exception as ex:
    res['parallel_48_group_error'] = repr(ex)
res['same_order_statistics'] = res.get('parallel_48_element_orders') == res['GL23_element_orders']
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12865a_d4_triality_crosslinks.json'), 'w'), indent=1, default=str)
