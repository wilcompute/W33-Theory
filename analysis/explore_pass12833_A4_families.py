r"""Pass 12833 -- does the A4 of the vacuum stabiliser act on the three families?
p = vacuum point.  Opposite points: the 27 points not collinear with p (the affine 27 of family positions).  Lines missing
p: 36; each meets p-perp in one point x != p, lying on exactly one line through p.  Group the 36 lines by that line
through p: 4 classes x 9 lines.  Check each class partitions the 27 opposite points into 9 triples (a parallel class).
For the flag (p, l0): flag stabiliser B acts on the 9 triples of class l0; find the kernel K (elements fixing every
triple setwise) and its action inside the triples (is it a simultaneous cyclic Z3 family permutation?).
Also: the point stabiliser's action on the 4 classes (should be the A4 found on the lines through p).
"""
import json, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12827_steinberg.py")).read().split("res = dict(group_order=len(G))")[0]
exec(src)
p0 = 0; P = pts[p0]
coll = lambda a, b: om(pts[a], pts[b]) == 0
opp = [i for i in range(40) if i != p0 and not coll(i, p0)]
assert len(opp) == 27
through = [i for i, L in enumerate(lines) if P in L]
miss = [i for i, L in enumerate(lines) if P not in L]
cls = {}
for li in miss:
    L = lines[li]
    x = [pidx[v] for v in L if coll(pidx[v], p0)]
    assert len(x) == 1
    host = next(t for t in through if pts[x[0]] in lines[t])
    cls.setdefault(host, []).append(li)
res = dict(opposite_points=len(opp), lines_missing_p=len(miss), class_sizes=sorted(len(v) for v in cls.values()))
part_ok = True
triples = {}
for host, ls in cls.items():
    trip = [frozenset(pidx[v] for v in lines[li] if not coll(pidx[v], p0)) for li in ls]
    cover = Counter(x for t in trip for x in t)
    part_ok &= all(len(t) == 3 for t in trip) and set(cover) == set(opp) and set(cover.values()) == {1}
    triples[host] = trip
res["each_class_partitions_27_into_9_triples"] = bool(part_ok)
l0 = through[0]
T0 = triples[l0]
# group actions
classes_img = set(); K_actions = []; Bsize = 0; Ksize = 0
cyc_types = Counter()
for M in G:
    pp = [pidx[norm(M @ np.array(v))] for v in pts]
    if pp[p0] != p0: continue
    lmap = {t: lidx[frozenset(pts[pp[pidx[v]]] for v in lines[t])] for t in through}
    classes_img.add(tuple(through.index(lmap[t]) for t in through))
    if lmap[l0] != l0: continue
    Bsize += 1
    img = [frozenset(pp[x] for x in t) for t in T0]
    if all(i == t for i, t in zip(img, T0)):
        Ksize += 1
        # action inside each triple: identity or 3-cycle
        kinds = []
        for t in T0:
            moved = sum(1 for x in t if pp[x] != x)
            kinds.append(moved)
        cyc_types[tuple(sorted(Counter(kinds).items()))] += 1
res["point_stabiliser_on_4_classes_order"] = len(classes_img)
res["flag_stabiliser_order"] = Bsize
res["kernel_fixing_every_family_triple_order"] = Ksize
res["kernel_inside_triple_action_types"] = {str(k): v for k, v in cyc_types.items()}
res["simultaneous_cyclic_Z3_present"] = any(k == ((3, 9),) for k in cyc_types)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12833_A4_families.json"), "w"), indent=1)
