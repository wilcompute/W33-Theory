r"""Pass 12812: the E6 trinification geometry is Q(4,3) (dual of W(3,3)); from a vacuum p its 27 opposite points are AG(3,3) in su(2)^3 coordinates, the 36 lines missing p are the full parallel classes of the 4 null directions of a conic, and the colour plane is the plane at infinity PG(2,3)."""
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
# ======================= Pass 12812: Q(4,3) reading of the E6 trinification geometry =======================
rootsets = [set().union(*[A2s[x] for x in t]) for t in triples]
Gdis = nx.Graph(); Gdis.add_nodes_from(range(len(triples)))
for a, b in itertools.combinations(range(len(triples)), 2):
    if len(rootsets[a] & rootsets[b]) == 0: Gdis.add_edge(a, b)
lines = [frozenset(c) for c in nx.find_cliques(Gdis) if len(c) == 4]
res = dict(points=len(triples), lines=len(lines))
# (0) isomorphism invariant separating Q(4,3) from W(3,3): non-collinear triples by number of common neighbours
hist = {}
nbr = {v: set(Gdis[v]) for v in Gdis}
for a, b, c in itertools.combinations(range(40), 3):
    if Gdis.has_edge(a, b) or Gdis.has_edge(a, c) or Gdis.has_edge(b, c): continue
    k = len(nbr[a] & nbr[b] & nbr[c]); hist[k] = hist.get(k, 0) + 1
res["anticlique_triple_common_neighbours"] = {str(k): v for k, v in sorted(hist.items())}
res["is_Q43_not_W33"] = hist == {0: 1080, 2: 2160}
# (1) affine 27 with su(2)^3 coordinates
p = 0; comp = [A2s[x] for x in triples[p]]
nonnb = [b for b in range(40) if b != p and not Gdis.has_edge(p, b)]
nb = sorted(Gdis[p])
coord = {}
for b in nonnb:
    sh = rootsets[p] & rootsets[b]; co = []
    for c in comp:
        pos = sorted({min(i, key[tuple(-roots[i])]) for i in c})
        shared = {min(i, key[tuple(-roots[i])]) for i in (sh & c)}
        co.append(pos.index(next(iter(shared))))
    coord[b] = np.array(co)
assert len({tuple(v) for v in coord.values()}) == 27
def pnorm(d):
    d = [int(x) % 3 for x in d]; i = next(k for k in range(3) if d[k]); inv = pow(d[i], -1, 3); return tuple(x * inv % 3 for x in d)
dir_lines = {}; sumzero = 0; perp_dir = {}
for L in lines:
    if p in L: continue
    aff = [x for x in L if x in coord]; at = [x for x in L if x not in coord]
    assert len(aff) == 3 and len(at) == 1
    sumzero += not np.any(sum(coord[x] for x in aff) % 3)
    d = pnorm(coord[aff[1]] - coord[aff[0]]); dir_lines.setdefault(d, set()).add(frozenset(aff))
    perp_dir.setdefault(at[0], set()).add(d)
res["lines_missing_p"] = sum(len(v) for v in dir_lines.values()); res["sum_zero"] = sumzero
res["directions"] = {str(k): len(v) for k, v in dir_lines.items()}
res["each_direction_full_parallel_class"] = all(len(v) == 9 for v in dir_lines.values())
res["each_collinear_point_has_one_direction"] = all(len(v) == 1 for v in perp_dir.values()) and len(perp_dir) == 12
# lines through p <-> directions
thru = [L for L in lines if p in L]
res["lines_through_p"] = len(thru)
res["line_through_p_to_direction_bijective"] = len({frozenset(next(iter(perp_dir[y])) for y in L if y != p) for L in thru}) == 4 and \
    all(len({next(iter(perp_dir[y])) for y in L if y != p}) == 1 for L in thru)
# the four used directions are the null points of a conic in PG(2,3): find a ternary quadratic form vanishing exactly on them
D = list(dir_lines)
allp = sorted({pnorm(v) for v in itertools.product(range(3), repeat=3) if any(v)})
conics = []
for c in itertools.product(range(3), repeat=6):
    if not any(c): continue
    Qf = lambda v: (c[0]*v[0]*v[0] + c[1]*v[1]*v[1] + c[2]*v[2]*v[2] + c[3]*v[0]*v[1] + c[4]*v[0]*v[2] + c[5]*v[1]*v[2]) % 3
    zeros = {v for v in allp if Qf(v) == 0}
    if zeros == set(D):
        M = np.array([[2*c[0], c[3], c[4]], [c[3], 2*c[1], c[5]], [c[4], c[5], 2*c[2]]])
        if round(np.linalg.det(M)) % 3: conics.append(c)
res["directions_form_nondegenerate_conic"] = len(conics) > 0
# (2) colour plane = plane at infinity PG(2,3) of the affine 27; incidence graph spectrum
plines = sorted({frozenset(v for v in allp if sum(a * b for a, b in zip(n, v)) % 3 == 0) for n in allp}, key=sorted)
A = np.zeros((26, 26))
for i, P in enumerate(allp):
    for j, L in enumerate(plines):
        if P in L: A[i, 13 + j] = A[13 + j, i] = 1
ev = np.round(np.linalg.eigvalsh(A), 6)
res["plane_at_infinity_incidence_spectrum"] = {str(k): int(v) for k, v in zip(*np.unique(ev, return_counts=True))}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12812_q43.json"), "w"), indent=1)
