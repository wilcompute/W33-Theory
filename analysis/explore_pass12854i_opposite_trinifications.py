r"""Pass 12854i -- the paper's affine 27 (trinifications opposite a fixed trinification p, sec:e6) versus the 27 trace-term
tritangent planes of p (family points, pass 12853/12854).  For each opposite triad q, inspect how q's 18 grid planes meet p's
27 trace planes and 18 grid planes; look for a canonical bijection q <-> trace plane.  Also for the 12 collinear triads."""
import json, os, io, contextlib
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    _src = open(os.path.join(HERE, 'explore_pass12854c_full_dictionary.py')).read().split("# W(3,3) point = the 9 planes")[0]
    _src = _src.replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854c_full_dictionary.json'), 'w'), indent=1)", "")
    exec(_src)
p = iso[0]; P = obj[p]
trace_p = [t for t in tri if t not in P]
res = {'trace_planes_of_p': len(trace_p)}
opp = [q for q in iso if Bf(q, p) != 0]; col = [q for q in iso if q != p and Bf(q, p) == 0]
res['opposite'] = len(opp); res['collinear'] = len(col)
prof = Counter(); missing = {}
for q in opp:
    Q = obj[q]
    a = len(Q & P); b = sum(1 for t in trace_p if t in Q)
    # trace planes of p that are NOT grid planes of q
    out = [t for t in trace_p if t not in Q]
    prof[(a, b, len(out))] += 1; missing[q] = out
res['opposite_profile_(shared_grid, trace_planes_in_q_grids, trace_planes_not_in_q)'] = {str(k): v for k, v in prof.items()}
# candidate bijection: if each q misses exactly one trace plane of p (or contains exactly one), map q -> that plane
singles = {q: (missing[q][0] if len(missing[q]) == 1 else None) for q in opp}
res['bijection_via_unique_missing_plane'] = all(v is not None for v in singles.values()) and len(set(singles.values())) == 27
# alternative: unique trace plane of p that is a grid plane of q  (contained)
contained = {q: [t for t in trace_p if t in obj[q]] for q in opp}
res['contained_counts'] = sorted(Counter(len(v) for v in contained.values()).items())
prof2 = Counter()
for q in col:
    Q = obj[q]; prof2[(len(Q & P), sum(1 for t in trace_p if t in Q))] += 1
res['collinear_profile_(shared_grid, trace_in_q)'] = {str(k): v for k, v in prof2.items()}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854i_opposite_trinifications.json'), 'w'), indent=1)
# two-point stabiliser of (p, q) acting on p's trace planes: fixed planes give a canonical map q -> plane
S_p = [(M, N) for M, N in W if ptkey(M @ np.array(p)) == p]
fixmap = {}; orbit_types = Counter()
for q in opp[:27]:
    Spq = [(M, N) for M, N in S_p if ptkey(M @ np.array(q)) == q]
    imgp = lambda N, t: frozenset(img(N, i) for i in t)
    fixed = [t for t in trace_p if all(imgp(N, t) == t for _, N in Spq)]
    seen = set(); orbs = []
    for t in trace_p:
        if t in seen: continue
        o = {imgp(N, t) for _, N in Spq}; seen |= o; orbs.append(len(o))
    orbit_types[tuple(sorted(orbs))] += 1; fixmap[q] = fixed
res['two_point_stabiliser_order'] = len(Spq)
res['two_point_stabiliser_orbits_on_trace_planes'] = {str(k): v for k, v in orbit_types.items()}
res['fixed_trace_planes_counts'] = sorted(Counter(len(v) for v in fixmap.values()).items())
if all(len(v) == 1 for v in fixmap.values()):
    res['canonical_bijection_opposite_to_trace_planes'] = len({v[0] for v in fixmap.values()}) == 27
    res['fixed_plane_is_contained_in_q_grid'] = all(fixmap[q][0] in obj[q] for q in opp)
print({k: res[k] for k in res if k.startswith(('two_point', 'fixed', 'canonical'))})
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854i_opposite_trinifications.json'), 'w'), indent=1)
