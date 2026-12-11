r"""Pass 12854c -- the complete W(3,3) <-> cubic-surface dictionary.
PG(4,3) = V/R for E6 mod 3 has 121 points: 40 isotropic (= lines of W(3,3) = points of Q(4,3)), 36 root points, 45 others.
W(E6)-stabilisers 1296, 1440, 1152 = stabilisers of a Steiner triad, a double-six, a tritangent plane.  Build the explicit
equivariant bijections (each stabiliser fixes exactly one object), identify the 40 totally isotropic lines of Q(4,3) (= points
of W(3,3)) in cubic-surface terms, and translate incidences (perpendicularity) into cubic-surface relations."""
import json, os, itertools, io, contextlib
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    src = open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0]
    exec(src)
from itertools import product
Ainv_ = np.linalg.inv(A.astype(float))
adj27 = [[int(i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6) for j in range(27)] for i in range(27)]
pts = sorted({ptkey(v) for v in product(range(3), repeat=6) if not inR(v)})
assert len(pts) == 121
Qv = lambda v: int(np.array(v) @ A @ np.array(v)) % 3
cls = {p: ('iso' if Qv(p) == 0 else ('root' if Qv(p) == 2 else 'other')) for p in pts}
res = {'class_sizes': dict(Counter(cls.values()))}
tri = [frozenset(t) for t in itertools.combinations(range(27), 3) if adj27[t[0]][t[1]] and adj27[t[0]][t[2]] and adj27[t[1]][t[2]]]
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
# transporters from a representative of each class
reps = {c: next(p for p in pts if cls[p] == c) for c in ('iso', 'root', 'other')}
trans = {c: {} for c in reps}
for M, N in W:
    for c, p0 in reps.items():
        q = ptkey(M @ np.array(p0))
        if q not in trans[c]: trans[c][q] = (M, N)
def stab(p0): return [(M, N) for M, N in W if ptkey(M @ np.array(p0)) == p0]
objects = {}
# iso: Steiner triad = three disjoint 9-sets (grids) preserved -> take orbits of the stabiliser on lines... use: stabiliser
# orbits on the 27 lines are a single 27; instead the triad = the unique partition into three 9-sets each a union of
# 'parallel' lines; compute via tritangent-plane orbits: stabiliser orbits on the 45 planes are 27 + 18, the 18 = 3 grids x 6
S_iso = stab(reps['iso']); S_root = stab(reps['root']); S_oth = stab(reps['other'])
res['stabiliser_orders'] = dict(iso=len(S_iso), root=len(S_root), other=len(S_oth))
def plane_orbits(S):
    seen = set(); out = []
    for t in tri:
        if t in seen: continue
        o = {frozenset(img(N, i) for i in t) for _, N in S}; seen |= o; out.append(o)
    return out
def line_orbits(S):
    seen = set(); out = []
    for i in range(27):
        if i in seen: continue
        o = {img(N, i) for _, N in S}; seen |= o; out.append(sorted(o))
    return out
po_iso = plane_orbits(S_iso); res['iso_stabiliser_orbits_on_planes'] = sorted(len(o) for o in po_iso)
po_root = plane_orbits(S_root); res['root_stabiliser_orbits_on_planes'] = sorted(len(o) for o in po_root)
po_oth = plane_orbits(S_oth); res['other_stabiliser_orbits_on_planes'] = sorted(len(o) for o in po_oth)
res['root_stabiliser_orbits_on_lines'] = sorted(len(o) for o in line_orbits(S_root))
res['other_stabiliser_orbits_on_lines'] = sorted(len(o) for o in line_orbits(S_oth))
# object of a representative
grid_planes = next(o for o in po_iso if len(o) == 18)              # the 18 planes of the triad
fixed_plane = next(o for o in po_oth if len(o) == 1)               # the tritangent plane fixed by an 'other' point
lo_root = line_orbits(S_root); six = [set(o) for o in lo_root if len(o) == 12] or [set(o) for o in lo_root if len(o) == 6]
dsix = frozenset().union(*[frozenset(o) for o in lo_root if len(o) in (6, 12)])
obj0 = {'iso': frozenset(grid_planes), 'root': dsix, 'other': next(iter(fixed_plane))}
def transport(c, q):
    M, N = trans[c][q]
    if c == 'iso': return frozenset(frozenset(img(N, i) for i in t) for t in obj0['iso'])
    if c == 'root': return frozenset(img(N, i) for i in obj0['root'])
    return frozenset(img(N, i) for i in obj0['other'])
obj = {q: transport(cls[q], q) for q in pts}
res['bijective'] = {c: len({obj[q] for q in pts if cls[q] == c}) for c in reps}
# 45 'other' points <-> all 45 tritangent planes?
res['other_points_are_all_tritangent_planes'] = {obj[q] for q in pts if cls[q] == 'other'} == set(tri)
res['root_points_give_double_sixes'] = all(len(obj[q]) == 12 for q in pts if cls[q] == 'root')
# W(3,3) points = totally isotropic lines of Q(4,3): sets of 4 iso points pairwise perpendicular (with the line closed)
iso = [q for q in pts if cls[q] == 'iso']
Bf = lambda u, v: int(np.array(u) @ A @ np.array(v)) % 3
tlines = set()
for a, b in itertools.combinations(iso, 2):
    if Bf(a, b) == 0:
        L = frozenset(q for q in iso if any(ptkey((s * np.array(a) + t * np.array(b)) % 3) == q for s in range(3) for t in range(3) if (s, t) != (0, 0)))
        if len(L) == 4: tlines.add(L)
res['totally_isotropic_lines'] = len(tlines)
# interpret a W(3,3) point: its 4 triads (sets of 18 planes).  Common planes / union structure
L0 = next(iter(tlines)); triads = [obj[q] for q in L0]
common = frozenset.intersection(*triads); union = frozenset.union(*triads)
res['W33_point_four_triads_common_planes'] = len(common); res['W33_point_four_triads_union_planes'] = len(union)
res['W33_point_planes_in_exactly_k_triads'] = dict(Counter(sum(1 for t in triads if p in t) for p in tri))
# perpendicular iso points (concurrent W33 lines) vs non-perpendicular: number of shared grid planes of their triads
rel = Counter()
for a, b in itertools.combinations(iso, 2):
    rel[(Bf(a, b) == 0, len(obj[a] & obj[b]))] += 1
res['iso_pairs_(perp, shared_planes)'] = {str(k): v for k, v in sorted(rel.items())}
# root point r perp iso p: double-six vs triad relation (lines of the double-six in the grids)
rel2 = Counter()
for r in [q for q in pts if cls[q] == 'root']:
    for p in iso:
        gl = frozenset().union(*obj[p]); rel2[(Bf(r, p) == 0, len(obj[r] & gl), sum(1 for t in obj[p] if t <= obj[r] or len(t & obj[r]) == 0))] += 1
res['root_iso_pairs_(perp, dsix_lines_in_grids, ...)'] = {str(k): v for k, v in sorted(rel2.items())}
# other point (plane) perp iso point (triad): is the plane one of the triad's 18 grid planes?
rel3 = Counter()
for o in [q for q in pts if cls[q] == 'other']:
    for p in iso: rel3[(Bf(o, p) == 0, obj[o] in obj[p])] += 1
res['plane_iso_pairs_(perp, plane_in_triad)'] = {str(k): v for k, v in sorted(rel3.items())}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854c_full_dictionary.json'), 'w'), indent=1)
# W(3,3) point = the 9 planes common to its 4 triads: a partition of the 27 lines into 9 tritangent planes?
parts = []
for L in tlines:
    com = frozenset.intersection(*[obj[q] for q in L]); parts.append(com)
res['W33_point_planes_partition_27_lines'] = all(len(frozenset().union(*c)) == 27 and len(c) == 9 for c in parts)
res['distinct_partitions_from_W33_points'] = len(set(parts))
# all partitions of the 27 lines into 9 tritangent planes (exact cover) -> count
tri_by_line = {i: [t for t in tri if i in t] for i in range(27)}
count = [0]; allparts = set()
def cover(remaining, chosen):
    if not remaining: allparts.add(frozenset(chosen)); return
    i = min(remaining)
    for t in tri_by_line[i]:
        if t <= remaining: cover(remaining - t, chosen + [t])
cover(frozenset(range(27)), [])
res['all_partitions_into_9_tritangent_planes'] = len(allparts)
res['W33_points_are_exactly_these_partitions'] = set(parts) == allparts
# double-six perpendicular to triad: distribution of the 12 double-six lines over the triad's 3 grids
rel4 = Counter()
for r in [q for q in pts if cls[q] == 'root']:
    for p in iso:
        grids = []
        planes = list(obj[p]); gl = {}
        # recover the three 9-line grids of the triad: lines of the 18 planes, grouped by connectivity through grid planes
        import networkx as nxg
        Gg = nxg.Graph()
        for t in planes:
            a, b, c = sorted(t); Gg.add_edges_from([(a, b), (b, c), (a, c)])
        comps = [frozenset(cc) for cc in nxg.connected_components(Gg)]
        rel4[(Bf(r, p) == 0, tuple(sorted(len(obj[r] & cc) for cc in comps)))] += 1
res['dsix_vs_triad_grids_(perp, lines per grid)'] = {str(k): v for k, v in sorted(rel4.items())}
print({k: res[k] for k in ['W33_point_planes_partition_27_lines', 'distinct_partitions_from_W33_points', 'all_partitions_into_9_tritangent_planes', 'W33_points_are_exactly_these_partitions', 'dsix_vs_triad_grids_(perp, lines per grid)']})
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854c_full_dictionary.json'), 'w'), indent=1)
