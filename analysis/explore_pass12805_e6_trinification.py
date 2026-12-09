r"""Pass 12805: is W(3,3) the geometry of the trinification subalgebras of E6?
Build the 72 roots of E6 (root coordinates, Cartan inner product), enumerate all A2 subsystems and all A2 x A2 x A2 subsystems
(three mutually orthogonal A2's), and test which natural relation between A2^3 subsystems gives a strongly regular graph with the
parameters of the W(3,3) collinearity graph, SRG(40, 12, 2, 4).  Also: the stabiliser structure (A2's per subsystem, roots outside).
usage: py -3 analysis/explore_pass12805_e6_trinification.py"""
import itertools, json, os
import numpy as np
import networkx as nx
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# E6 Cartan matrix (Bourbaki: 1-3-4-5-6 chain, 2 attached to 4)
Cm = np.array([[2, 0, -1, 0, 0, 0], [0, 2, 0, -1, 0, 0], [-1, 0, 2, -1, 0, 0], [0, -1, -1, 2, -1, 0], [0, 0, 0, -1, 2, -1], [0, 0, 0, 0, -1, 2]])
G = Cm.astype(float)                                   # simply laced: Gram = Cartan
def ip(a, b): return a @ G @ b
roots = {tuple(np.eye(6, dtype=int)[i]) for i in range(6)}
frontier = list(roots)
while frontier:
    new = []
    for r in frontier:
        r = np.array(r)
        for i in range(6):
            s = r - int(round(ip(r, np.eye(6)[i]))) * np.eye(6, dtype=int)[i]
            t = tuple(s)
            if t not in roots: roots.add(t); new.append(t)
    frontier = new
roots = [np.array(r) for r in roots]; R = len(roots)
assert R == 72, R
key = {tuple(r): i for i, r in enumerate(roots)}
# A2 subsystems: {±a, ±b, ±(a+b)} with ip(a,b) = -1
A2s = set()
for i, j in itertools.combinations(range(R), 2):
    a, b = roots[i], roots[j]
    if round(ip(a, b)) == -1:
        c = a + b; sset = frozenset(key[tuple(x)] for x in (a, -a, b, -b, c, -c)); A2s.add(sset)
A2s = list(A2s)
def orth(S, T): return all(round(ip(roots[i], roots[j])) == 0 for i in S for j in T)
O = np.array([[orth(A2s[i], A2s[j]) for j in range(len(A2s))] for i in range(len(A2s))])
triples = set()
for i in range(len(A2s)):
    for j in range(i + 1, len(A2s)):
        if not O[i, j]: continue
        for k in range(j + 1, len(A2s)):
            if O[i, k] and O[j, k]: triples.add((i, j, k))
triples = list(triples)
print("roots", R, " A2 subsystems", len(A2s), " A2^3 subsystems", len(triples))
def srg_params(Gr):
    n = Gr.number_of_nodes(); degs = {d for _, d in Gr.degree()}
    if len(degs) != 1: return None
    k = degs.pop(); lam = set(); mu = set()
    for u, v in itertools.combinations(Gr.nodes, 2):
        c = len(set(Gr[u]) & set(Gr[v]))
        (lam if Gr.has_edge(u, v) else mu).add(c)
    return (n, k, tuple(sorted(lam)), tuple(sorted(mu)))
rootsets = [set().union(*[A2s[x] for x in t]) for t in triples]
relations = {}
for name, rel in {
    "share_an_A2": lambda a, b: len(set(triples[a]) & set(triples[b])) == 1,
    "root_overlap_6": lambda a, b: len(rootsets[a] & rootsets[b]) == 6,
    "root_overlap_0": lambda a, b: len(rootsets[a] & rootsets[b]) == 0,
}.items():
    Gr = nx.Graph(); Gr.add_nodes_from(range(len(triples)))
    for a, b in itertools.combinations(range(len(triples)), 2):
        if rel(a, b): Gr.add_edge(a, b)
    relations[name] = srg_params(Gr)
overlap_hist = {}
for a, b in itertools.combinations(range(len(triples)), 2):
    o = len(rootsets[a] & rootsets[b]); overlap_hist[o] = overlap_hist.get(o, 0) + 1
print("root-overlap histogram between distinct A2^3 subsystems:", dict(sorted(overlap_hist.items())))
print("SRG parameters by relation:", relations)
# how many A2^3 contain a given A2
contain = [sum(1 for t in triples if i in t) for i in range(len(A2s))]
out = dict(n_roots=R, n_A2=len(A2s), n_A2cubed=len(triples), A2_in_how_many_triples=sorted(set(contain)), overlap_histogram={str(k): v for k, v in overlap_hist.items()},
           srg_by_relation={k: (list(v) if v else None) for k, v in relations.items()}, w33_target=[40, 12, [2], [4]])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12805_e6_trinification.json"), "w"), indent=1, default=list)
print("each A2 lies in", sorted(set(contain)), "A2^3 subsystems")
# ---- structure relative to a base trinification p
Gdis = nx.Graph(); Gdis.add_nodes_from(range(len(triples)))
for a, b in itertools.combinations(range(len(triples)), 2):
    if len(rootsets[a] & rootsets[b]) == 0: Gdis.add_edge(a, b)
cliques4 = [c for c in nx.find_cliques(Gdis) if len(c) == 4]
cover_all = all(len(set().union(*[rootsets[x] for x in c])) == 72 for c in cliques4)
max_clique = max(len(c) for c in nx.find_cliques(Gdis))
p = 0; comp = [A2s[x] for x in triples[p]]
nonnb = [b for b in range(len(triples)) if b != p and not Gdis.has_edge(p, b)]
pattern = set(); coords = []
for b in nonnb:
    sh = rootsets[p] & rootsets[b]
    per = tuple(sorted(len(sh & c) for c in comp)); pattern.add(per)
    # which A1 (pair +-alpha) inside each component is shared -> coordinate in {0,1,2}^3
    co = []
    for c in comp:
        pos = sorted({min(i, key[tuple(-roots[i])]) for i in c})       # 3 positive-root representatives (pairs)
        shared = {min(i, key[tuple(-roots[i])]) for i in (sh & c)}
        co.append(pos.index(next(iter(shared))) if len(shared) == 1 else -1)
    coords.append(tuple(co))
nb = [b for b in range(len(triples)) if Gdis.has_edge(p, b)]
coset = set(range(72)) - rootsets[p]
nb_in_coset = all(rootsets[b] <= coset for b in nb)
lines_thru_p = [c for c in cliques4 if p in c]
out.update(dict(disjointness_graph_srg=list(srg_params(Gdis)), n_lines_4cliques=len(cliques4), max_clique=max_clique, every_line_partitions_72_roots=cover_all,
                nonneighbour_shared_root_pattern=[list(x) for x in pattern], nonneighbour_coordinates_distinct=len(set(coords)), coordinates_cover_3cubed=sorted(set(coords)) == sorted(itertools.product(range(3), repeat=3)),
                neighbours_lie_in_coset_54=nb_in_coset, lines_through_p=len(lines_thru_p)))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12805_e6_trinification.json"), "w"), indent=1, default=list)
print("4-cliques (W33 lines):", len(cliques4), " max clique:", max_clique, " every line partitions all 72 roots:", cover_all)
print("non-collinear points share roots with p in pattern (per A2 component):", pattern)
print("their (A1 choice per component) coordinates: distinct =", len(set(coords)), " = all of {0,1,2}^3:", out["coordinates_cover_3cubed"])
print("the 12 collinear points lie entirely in p's 54 coset roots:", nb_in_coset, "; lines through p:", len(lines_thru_p))
# ---- orbits of the vacuum's Weyl group W(A2^3) (reflections in p's 18 roots) on the 40 trinifications
def reflect(v, a): return v - int(round(ip(v, a))) * a
def act(t_idx, a):
    # image of trinification t under reflection s_a, as an index into triples
    imgs = []
    for comp_idx in triples[t_idx]:
        S = frozenset(key[tuple(reflect(roots[i], a))] for i in A2s[comp_idx]); imgs.append(A2s.index(S))
    return triples.index(tuple(sorted(imgs)))
gens = [roots[i] for i in rootsets[p]]
orbit_of = {}
for start in range(len(triples)):
    if start in orbit_of: continue
    orb = {start}; fr = [start]
    while fr:
        nf = []
        for t in fr:
            for a in gens:
                u = act(t, a)
                if u not in orb: orb.add(u); nf.append(u)
        fr = nf
    for t in orb: orbit_of[t] = min(orb)
orbits = {}
for t, o in orbit_of.items(): orbits.setdefault(o, []).append(t)
sizes = sorted(len(v) for v in orbits.values())
nb_set, nn_set = set(nb), set(nonnb)
orbit_types = sorted((len(v), "p" if v == [p] else "collinear" if set(v) <= nb_set else "non-collinear" if set(v) <= nn_set else "mixed") for v in orbits.values())
out["vacuum_weyl_orbits"] = orbit_types
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12805_e6_trinification.json"), "w"), indent=1, default=list)
print("orbits of W(A2^3) of the vacuum on the 40 trinifications:", orbit_types)
# ---- (a) lines through p split the affine 27 into three nonets; relation to the GF(3)^3 (A1-choice) coordinates
coord_of = {b: c for b, c in zip(nonnb, coords)}
line_splits = []
for L in lines_thru_p:
    others = [y for y in L if y != p]
    classes = [[x for x in nonnb if Gdis.has_edge(x, y)] for y in others]
    sizes_ = [len(c) for c in classes]
    # is each class a coordinate hyperplane {coord_k = const} for a common k?
    fixed = []
    for cl in classes:
        cs = [coord_of[x] for x in cl]
        fixed.append([k for k in range(3) if len({c[k] for c in cs}) == 1])
    common = set(fixed[0]).intersection(*map(set, fixed[1:])) if fixed else set()
    # otherwise test affine planes a.c = const (mod 3) for a in GF(3)^3
    normal = None
    for a in itertools.product(range(3), repeat=3):
        if not any(a): continue
        vals = [{sum(ai * ci for ai, ci in zip(a, coord_of[x])) % 3 for x in cl} for cl in classes]
        if all(len(v) == 1 for v in vals) and len({next(iter(v)) for v in vals}) == 3: normal = a; break
    line_splits.append(dict(class_sizes=sizes_, coordinate_fixed=sorted(common), affine_plane_normal=normal))
# ---- (b) the colour block: 13 plane points (p + 12 collinear), two Lambda^3 carriers per point, coupled along W33 edges inside p^perp + on-site
perp13 = [p] + nb
E13 = [(perp13.index(a), perp13.index(b)) for a, b in itertools.combinations(perp13, 2) if Gdis.has_edge(a, b)]
def lap_gap(nv, E):
    Lm = np.zeros((nv, nv))
    for i, j in E: Lm[i, i] += 1; Lm[j, j] += 1; Lm[i, j] -= 1; Lm[j, i] -= 1
    ev = np.sort(np.linalg.eigvalsh(Lm)); return float(ev[1]), int(np.sum(ev < 1e-9))
E26 = [(2 * i + a, 2 * j + b) for i, j in E13 for a in (0, 1) for b in (0, 1)] + [(2 * i, 2 * i + 1) for i in range(13)]
out.update(dict(lines_through_p_split_affine=line_splits, perp13_edges=len(E13), perp13_gap=lap_gap(13, E13), doubled26_gap=lap_gap(26, E26)))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12805_e6_trinification.json"), "w"), indent=1, default=list)
for s_ in line_splits: print("line through p: nonets", s_["class_sizes"], " fixed coordinate", s_["coordinate_fixed"], " affine-plane normal", s_["affine_plane_normal"])
print("p^perp induced graph: edges", len(E13), " Laplacian gap/components", lap_gap(13, E13), " doubled 26-carrier graph", lap_gap(26, E26))
