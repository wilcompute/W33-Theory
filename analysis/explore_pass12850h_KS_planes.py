r"""Pass 12850h -- are ALL minimal (8-basis) Kochen-Specker sets in the family torus 'affine plane minus a point'?
Enumerate every 8-subset of the 27 torus bases containing the origin (1,562,275), test colourability exactly, and compare
with the 39 affine planes of AG(3,3) x 9 removed points = 351 candidate sets (and their translates)."""
import json, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850d_minimal_KS_torus.py')).read().split('res = {}\n# (i) deletion cores')[0]
exec(src)
planes = set()
dirsl = [d for d in itertools.product(range(3), repeat=3) if d != (0, 0, 0)]
for u, v in itertools.combinations(dirsl, 2):
    for p0 in T:
        P = frozenset(tuple((p0[k] + a * u[k] + b * v[k]) % 3 for k in range(3)) for a in range(3) for b in range(3))
        if len(P) == 9: planes.add(P)
cands = {P - {x} for P in planes for x in P}
res = {'affine_planes': len(planes), 'plane_minus_point_sets': len(cands)}
res['all_plane_minus_point_uncolourable'] = all(not colourable(sorted(c)) for c in cands)
res['full_planes_uncolourable'] = all(not colourable(sorted(P)) for P in planes)
others = [t for t in T if t != (0, 0, 0)]
unc = []
for comb in itertools.combinations(others, 7):
    s = ((0, 0, 0),) + comb
    if not colourable(s): unc.append(frozenset(s))
res['uncolourable_8sets_containing_origin'] = len(unc)
res['all_are_plane_minus_point'] = all(s in cands for s in unc)
res['plane_minus_point_containing_origin'] = sum(1 for c in cands if (0, 0, 0) in c)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850h_KS_planes.json'), 'w'), indent=1)
# which planes carry minimal KS sets?  normal direction of a plane = the (projective) dual vector n with n.(u)=n.(v)=0
good = [P for P in planes if any(not colourable(sorted(P - {x})) for x in P)]
res['planes_carrying_KS'] = len(good)
res['KS_points_per_good_plane'] = sorted({sum(1 for x in P if not colourable(sorted(P - {x}))) for P in good})
def normal(P):
    pts = sorted(P); b = pts[0]; diffs = [tuple((p[k] - b[k]) % 3 for k in range(3)) for p in pts[1:]]
    for n in itertools.product(range(3), repeat=3):
        if n != (0, 0, 0) and all(sum(n[k] * d[k] for k in range(3)) % 3 == 0 for d in diffs):
            m = tuple((2 * x) % 3 for x in n); return min(n, m)
res['normals_of_KS_planes'] = sorted({str(normal(P)) for P in good})
res['total_minimal_KS_sets'] = sum(1 for c in cands if not colourable(sorted(c)))
print(json.dumps({k: res[k] for k in ['planes_carrying_KS', 'KS_points_per_good_plane', 'normals_of_KS_planes', 'total_minimal_KS_sets']}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850h_KS_planes.json'), 'w'), indent=1)
