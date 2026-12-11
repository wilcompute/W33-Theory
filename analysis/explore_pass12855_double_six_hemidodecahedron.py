r"""Pass 12855 -- an E6 root (double-six) carries a hemi-dodecahedron of trinifications.
For a root point r (double-six {a_i}, {b_i}, i = 1..6) the 10 perpendicular isotropic points (the spread of pass 12846) are
Steiner triads whose grids contain the 12 double-six lines as 6+6+0.  Test: (i) each such triad induces a 3+3 split I|J of the
six indices (which a_i share a grid with which b_j); (ii) the 10 triads <-> the 10 splits of {1..6} into two triples;
(iii) the concurrency graph of the spread (W(3,3) lines meeting) and the orbital Petersen graph in split language;
(iv) the hemi-dodecahedron = Petersen 1-skeleton (pass 12846) -> the facet of the 57-cell on each root."""
import json, os, itertools, io, contextlib
from collections import Counter
import networkx as nxg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    _src = open(os.path.join(HERE, 'explore_pass12854c_full_dictionary.py')).read().split("# W(3,3) point = the 9 planes")[0]
    _src = _src.replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854c_full_dictionary.json'), 'w'), indent=1)", "")
    exec(_src)
r = next(q for q in pts if cls[q] == 'root'); D = obj[r]
# split the double-six into its two sixes: lines in D pairwise skew within a six
Dl = sorted(D)
Gs = nxg.Graph(); Gs.add_nodes_from(Dl)
for x, y in itertools.combinations(Dl, 2):
    if not adj27[x][y]: Gs.add_edge(x, y)          # skew
# the two sixes are the two 6-cliques of the skew graph restricted to D
cliques = [frozenset(c) for c in nxg.find_cliques(Gs) if len(c) == 6]
A6, B6 = sorted(cliques[0]), sorted(cliques[1])
# label: a_i meets b_j iff i != j ; so b partner of a_i = the unique b skew to a_i
partner = {a: next(b for b in B6 if not adj27[a][b]) for a in A6}
idx = {a: k for k, a in enumerate(A6)}; idx.update({partner[a]: k for k, a in enumerate(A6)})
spread = [q for q in iso if Bf(q, r) == 0]
res = {'spread_size': len(spread)}
def grids_of(q):
    G = nxg.Graph()
    for t in obj[q]:
        a, b, c = sorted(t); G.add_edges_from([(a, b), (b, c), (a, c)])
    return [frozenset(cc) for cc in nxg.connected_components(G)]
splits = {}
for q in spread:
    gr = [g for g in grids_of(q) if len(g & D) == 6]
    assert len(gr) == 2
    g1 = gr[0] & D
    I = frozenset(idx[x] for x in g1 if x in A6); Jb = frozenset(idx[x] for x in g1 if x in B6)
    splits[q] = (I, Jb)
res['grid_content_types'] = sorted(Counter((len(I), len(J)) for I, J in splits.values()).items())
# interpret: grid 1 holds a_i (i in I) and b_j (j in J); is J the complement of I?
res['J_is_complement_of_I'] = all(J == frozenset(range(6)) - I for I, J in splits.values())
canon = {q: frozenset([I, frozenset(range(6)) - I]) for q, (I, J) in splits.items()}
res['distinct_3+3_splits'] = len(set(canon.values()))
# concurrency (meeting W33 lines = perpendicular iso points) on the spread, in split language
Gc = nxg.Graph(); Gc.add_nodes_from(spread)
for a, b in itertools.combinations(spread, 2):
    if Bf(a, b) == 0: Gc.add_edge(a, b)
res['spread_concurrency_edges'] = Gc.number_of_edges()
def inter(a, b):
    I1 = next(iter(canon[a])); I2 = next(iter(canon[b])); k = len(I1 & I2); return min(k, 3 - k)
Gp = nxg.Graph(); Gp.add_nodes_from(spread)
for a, b in itertools.combinations(spread, 2):
    if inter(a, b) == 1: Gp.add_edge(a, b)        # splits sharing a 2+1 pattern
res['split_graph_|I cap I\'| in {1,2}_is_K10_or'] = Gp.number_of_edges()
# orbital Petersen graph via shared planes between triads of the spread
sh = Counter(len(obj[a] & obj[b]) for a, b in itertools.combinations(spread, 2))
res['shared_planes_between_spread_triads'] = dict(sh)
for k in sh:
    H = nxg.Graph(); H.add_nodes_from(spread)
    for a, b in itertools.combinations(spread, 2):
        if len(obj[a] & obj[b]) == k: H.add_edge(a, b)
    res['graph_shared_%d_is_petersen' % k] = nxg.is_isomorphic(H, nxg.petersen_graph())
# Petersen as split graph: splits adjacent iff they are 'disjoint' in the Kneser sense on the 6 points?  test all
for rule in ('share_pair', ):
    pass
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855_double_six_hemidodecahedron.json'), 'w'), indent=1, default=str)
# relation between I (a-indices) and J (b-indices) in a grid
res['J_equals_I'] = all(J == I for I, J in splits.values())
# choose one triple per split so that the 10 triples form a hemi-icosahedron (every edge of K6 in exactly two triples)
sp_list = list(canon.values())
valid = []
for mask in range(1 << 10):
    trip_ = [sorted(s, key=lambda x: sorted(x))[(mask >> k) & 1] for k, s in enumerate(sp_list)]
    ec = Counter(frozenset(e) for t in trip_ for e in itertools.combinations(sorted(t), 2))
    if len(ec) == 15 and set(ec.values()) == {2}: valid.append(trip_)
res['hemi_icosahedral_choices'] = len(valid)
if valid:
    tr = valid[0]
    H = nxg.Graph(); H.add_nodes_from(range(10))
    for i, j in itertools.combinations(range(10), 2):
        if len(tr[i] & tr[j]) == 2: H.add_edge(i, j)
    res['face_adjacency_is_petersen'] = nxg.is_isomorphic(H, nxg.petersen_graph())
    Hc = nxg.complement(H)
    res['complement_is_triangle_free_K'] = sorted(set(d for _, d in Hc.degree()))
print({k: res[k] for k in ['J_equals_I', 'hemi_icosahedral_choices', 'face_adjacency_is_petersen']})
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855_double_six_hemidodecahedron.json'), 'w'), indent=1, default=str)
