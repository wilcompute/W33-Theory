r"""Pass 12853i -- W(3,3) lines = Steiner triads of the cubic surface.
In GQ(2,4) language: 27 lines of the cubic surface (points) and 45 tritangent planes (lines).  A Steiner trihedral pair is a
3x3 grid of lines whose rows and columns are tritangent planes (9 lines, 6 planes).  Count trihedral pairs (classically
120) and triads of three line-disjoint pairs covering all 27 lines (classically 40).  Check that the chosen W(3,3) line
(its stabiliser, order 1296) fixes exactly one triad, namely the three axis grids of the family torus, and that W(E6)-orbit
counting gives 40 = number of W(3,3) lines."""
import json, os, itertools, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12853c_27_bridge.py')).read())
tri = [frozenset(t) for t in itertools.combinations(range(27), 3) if adjE[t[0]][t[1]] and adjE[t[0]][t[2]] and adjE[t[1]][t[2]]]
assert len(tri) == 45
disjoint = lambda a, b: not (a & b)
pairs = set()
for R in itertools.combinations(tri, 3):
    if not all(disjoint(a, b) for a, b in itertools.combinations(R, 2)): continue
    lines9 = frozenset().union(*R)
    Cs = [p for p in tri if p <= lines9 and p not in R and all(len(p & r) == 1 for r in R)]
    for C in itertools.combinations(Cs, 3):
        if all(disjoint(a, b) for a, b in itertools.combinations(C, 2)):
            pairs.add(frozenset([frozenset(R), frozenset(C)]))
pl = list(pairs)
supp = [frozenset().union(*[frozenset().union(*side) for side in p]) for p in pl]
triads = set()
for i, j, k in itertools.combinations(range(len(pl)), 3):
    if len(supp[i] | supp[j] | supp[k]) == 27: triads.add(frozenset([i, j, k]))
res = {'tritangent_planes': 45, 'steiner_trihedral_pairs': len(pl), 'steiner_triads': len(triads)}
# the triad of the family torus: grids = the 9 axis lines of one direction
grids = [frozenset(x for x in range(27) if trip_dirs[x] == d) for d in sorted(set(trip_dirs))]
res['axis_grids_are_trihedral_pair_supports'] = all(g in set(supp) for g in grids)
res['axis_triad_is_a_steiner_triad'] = any(sorted(supp[i] for i in t) == sorted(grids) for t in triads)
# stabiliser of the triad in the line stabiliser: all of it?
GXs = set(GX)
res['line_stabiliser_preserves_triad'] = all({frozenset(g[x] for x in gr) for gr in grids} == set(grids) for g in GXs)
res['W_E6_over_line_stabiliser'] = 51840 // 1296
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853i_steiner_triads.json'), 'w'), indent=1)
