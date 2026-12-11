r"""Pass 12853g -- the E6 Yukawa coupling written on the family torus, and the Gray graph.
(1) The E6 cubic invariant on the 27 is a sum over the triples of minuscule weights with w_i + w_j + w_k = 0; check these are
    exactly the 45 tritangent planes (triangles of the meeting graph), and split them via the Gray correspondence into the 27
    family points (three axis lines through a torus point) and 18 parallel triples.
(2) The incidence graph of the correspondence (27 E6 lines + 27 family points, 81 edges) is the Gray graph (cubic,
    semisymmetric, 54 vertices).  Its full automorphism group (counted with networkx VF2) vs the line stabiliser (1296)."""
import json, os, itertools
import numpy as np
import networkx as nxg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12853c_27_bridge.py')).read().split("print(json.dumps(res, indent=1))")[0]
exec(src)
src2 = open(os.path.join(HERE, 'explore_pass12853c_27_bridge.py')).read()
# reuse trip/trip_dirs/adjE by executing the full script quietly
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(src2)
# minuscule weights: rebuild the E6 weights in the same order as the export (pass 12848e ordering = sorted orbit of omega_1)
edges6 = [(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)]
A6 = 2 * np.eye(6, dtype=np.int64)
for a, b in edges6: A6[a, b] = A6[b, a] = -1
gens = [np.eye(6, dtype=np.int64) - np.outer(A6[i], np.eye(6, dtype=np.int64)[i]) for i in range(6)]
orb = {(1, 0, 0, 0, 0, 0)}; fr = [np.array([1, 0, 0, 0, 0, 0])]
while fr:
    nx_ = []
    for w in fr:
        for g in gens:
            u = tuple(g @ w)
            if u not in orb: orb.add(u); nx_.append(np.array(u))
    fr = nx_
wts = sorted(orb); assert len(wts) == 27
zero_triples = [t for t in itertools.combinations(range(27), 3) if not any(np.array(wts[t[0]]) + np.array(wts[t[1]]) + np.array(wts[t[2]]))]
tri = [t for t in itertools.combinations(range(27), 3) if adjE[t[0]][t[1]] and adjE[t[0]][t[2]] and adjE[t[1]][t[2]]]
out = {'zero_sum_triples': len(zero_triples), 'equal_to_tritangent_planes': set(zero_triples) == set(tri)}
point_tri = {tuple(sorted(x for x in range(27) if y in trip[x])) for y in range(27)}
out['cubic_terms_from_family_points'] = sum(1 for t in zero_triples if t in point_tri)
out['cubic_terms_parallel'] = sum(1 for t in zero_triples if len({trip_dirs[x] for x in t}) == 1)
# (2) Gray graph
G = nxg.Graph()
for a, b in o81: G.add_edge(('L', a), ('P', b))
out['incidence_graph'] = dict(vertices=G.number_of_nodes(), edges=G.number_of_edges(), degrees=sorted(set(d for _, d in G.degree())),
                              girth=min(len(c) for c in nxg.minimum_cycle_basis(G)))
gm = nxg.algorithms.isomorphism.GraphMatcher(G, G)
n_aut = sum(1 for _ in gm.isomorphisms_iter())
out['automorphisms'] = n_aut
out['swaps_sides_possible'] = any(m[('L', 0)][0] == 'P' for m in itertools.islice(nxg.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter(), n_aut))
out['line_stabiliser_order'] = 1296
out['line_stabiliser_is_full_automorphism_group'] = n_aut == 1296 and len(set(zip(GX, GY))) == 1296
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12853g_e6_yukawa_on_torus.json'), 'w'), indent=1)
