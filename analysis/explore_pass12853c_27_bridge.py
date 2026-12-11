r"""Pass 12853c -- bridge between the two 27-point actions of the W(3,3) line stabiliser G (order 1296):
X = the 27 lines of E6 (minuscule weights), Y = the 27 opposite W(3,3) lines (the FCC family torus).  Orbits of G on X x Y give
the G-invariant 27x27 incidence matrices (correspondences).  For each: row/column degrees, rank, singular values, and whether
it is a symmetric design / bijection.  A bijection would identify the two 27s; a design would give a canonical 'family-line'
coupling matrix."""
import json, os, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
E = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12852b_e6_export.json')))
GX = [tuple(p) for p in E['line_stabiliser']]; GY = [tuple(p) for p in E['line_stabiliser_on_opposite']]
assert len(GX) == len(GY) == 1296
seen = np.zeros((27, 27), dtype=bool); orbits = []
for x in range(27):
    for y in range(27):
        if seen[x, y]: continue
        o = {(gx[x], gy[y]) for gx, gy in zip(GX, GY)}
        for a, b in o: seen[a, b] = True
        orbits.append(sorted(o))
res = {'n_orbits_on_pairs': len(orbits), 'orbit_sizes': sorted(len(o) for o in orbits)}
mats = []
for o in orbits:
    M = np.zeros((27, 27), dtype=int)
    for a, b in o: M[a, b] = 1
    sv = np.linalg.svd(M.astype(float), compute_uv=False)
    mats.append(dict(size=len(o), row_degree=int(M.sum(1)[0]), col_degree=int(M.sum(0)[0]), rank=int(np.linalg.matrix_rank(M)),
                     singular_values=sorted({round(float(s), 4) for s in sv}, reverse=True),
                     MMt_offdiag=sorted({int(v) for v in (M @ M.T)[~np.eye(27, dtype=bool)]})))
res['correspondences'] = mats
# the permutation characters: number of orbits on pairs = <pi_X, pi_Y>; also <pi_X,pi_X>, <pi_Y,pi_Y> (ranks)
def fix(p): return sum(1 for i, j in enumerate(p) if i == j)
fx = [fix(p) for p in GX]; fy = [fix(p) for p in GY]
res['rank_X'] = round(sum(a * a for a in fx) / 1296, 6); res['rank_Y'] = round(sum(b * b for b in fy) / 1296, 6)
res['inner_XY'] = round(sum(a * b for a, b in zip(fx, fy)) / 1296, 6)
# meeting graph of E6 lines pulled through each correspondence of degree 1 (if any)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853c_27_bridge.json'), 'w'), indent=1)
# ---- interpret the 81-orbit: is each E6 line's torus triple an affine line, and of which direction class?
o81 = next(o for o in orbits if len(o) == 81)
trip = {x: sorted(b for a, b in o81 if a == x) for x in range(27)}
# translations: fixed-point-free elements of order 3 on Y forming (with identity) a group of order 27
def comp(p, q): return tuple(p[q[i]] for i in range(27))
e = tuple(range(27))
GYset = set(GY)
def order(p):
    k, r = 1, p
    while r != e: r = comp(p, r); k += 1
    return k
cands = [g for g in GYset if order(g) == 3 and all(g[i] != i for i in range(27))]
# the translation group: elements commuting with all others in a maximal abelian normal subset; test closure
Tset = None
for g in cands:
    Ccl = [h for h in cands if comp(g, h) == comp(h, g)] + [e]
    S = set(Ccl)
    if len(S) >= 27:
        # close and check abelian of order 27
        S2 = {e}; fr = [e]
        gens = [h for h in Ccl if h != e]
        while fr:
            nx = []
            for x in fr:
                for h in gens:
                    y = comp(h, x)
                    if y not in S2: S2.add(y); nx.append(y)
            fr = nx
            if len(S2) > 27: break
        if len(S2) == 27: Tset = S2; break
res['translation_group_found'] = Tset is not None
lines_by_dir = {}
if Tset:
    Tl = [t for t in Tset if t != e]
    # cyclic subgroups -> directions (13), their orbits on Y are the affine lines
    dirs = []
    for t in Tl:
        s = frozenset({t, comp(t, t)})
        if s not in dirs: dirs.append(s)
    res['n_directions'] = len(dirs)
    line_dir = {}
    for k, s in enumerate(dirs):
        t = next(iter(s))
        for y in range(27):
            L = frozenset({y, t[y], t[t[y]]}); line_dir[L] = k
    trip_dirs = [line_dir.get(frozenset(trip[x])) for x in range(27)]
    res['every_triple_is_an_affine_line'] = all(d is not None for d in trip_dirs)
    res['directions_used'] = sorted(Counter(trip_dirs).values())
    # point stabiliser of y0 acting on directions by conjugation: orbit sizes, and the orbit of the used directions
    st = [g for g in GYset if g[0] == 0]
    def conj(g, t):
        ginv = [0] * 27
        for i, j in enumerate(g): ginv[j] = i
        return comp(g, comp(t, tuple(ginv)))
    dir_index = {s: k for k, s in enumerate(dirs)}
    orb = []; seen_d = set()
    for k, s in enumerate(dirs):
        if k in seen_d: continue
        t = next(iter(s)); o = set()
        for g in st:
            c = conj(g, t); o.add(next(kk for kk, ss in enumerate(dirs) if c in ss))
        seen_d |= o; orb.append(sorted(o))
    res['point_group_orbits_on_directions'] = sorted(len(o) for o in orb)
    used = set(d for d in trip_dirs if d is not None)
    res['used_directions_form_orbit_of_size'] = [len(o) for o in orb if set(o) == used]
    # E6 meeting relation in terms of the axis lines
    adjE = E['adj']
    rel = Counter()
    for x, y in itertools.combinations(range(27), 2):
        A, B = set(trip[x]), set(trip[y]); same_dir = trip_dirs[x] == trip_dirs[y]
        rel[(adjE[x][y], len(A & B), same_dir)] += 1
    res['meeting_vs_axis_lines'] = {'meet=%d,common=%d,parallel=%s' % k: v for k, v in sorted(rel.items())}
print(json.dumps({k: res[k] for k in res if k not in ('correspondences',)}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853c_27_bridge.json'), 'w'), indent=1)
# tritangent planes = triangles of the meeting graph (45); how many are 'the three axis lines through a family point'?
tri = [t for t in itertools.combinations(range(27), 3) if adjE[t[0]][t[1]] and adjE[t[0]][t[2]] and adjE[t[1]][t[2]]]
point_tri = set()
for y in range(27):
    through = tuple(sorted(x for x in range(27) if y in trip[x])); point_tri.add(through)
res['tritangent_planes'] = len(tri)
res['tritangent_planes_from_family_points'] = sum(1 for t in tri if t in point_tri)
res['family_point_triples_are_tritangent'] = all(t in set(tri) for t in point_tri)
others = [t for t in tri if t not in point_tri]
res['other_tritangent_planes_all_parallel_triples'] = all(len({trip_dirs[x] for x in t}) == 1 for t in others)
print({k: res[k] for k in ['tritangent_planes', 'tritangent_planes_from_family_points', 'family_point_triples_are_tritangent', 'other_tritangent_planes_all_parallel_triples']})
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853c_27_bridge.json'), 'w'), indent=1)
