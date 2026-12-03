r"""Pass 12781 (3): Z3-quantised curvature = 3-colourability = static caging.  On an equilateral triangulated sphere the vertex deficit is
(6 - deg) pi/3; deficits in units of 2 pi/3 (the Z3 curvature quantum) <=> all degrees even <=> (Heawood) the triangulation is 3-colourable
<=> the 3-sublattice static caging pattern (Pass 12779) exists.  Checks: (i) random sphere triangulations from edge flips of the icosahedron /
octahedron, N = 6..14: brute-force 3-colourability vs all-even-degree; (ii) Gauss-Bonnet sum of deficits = 4 pi; (iii) barycentric
subdivisions of random triangulations are always Eulerian, with colour = simplex dimension a valid proper 3-colouring.
usage: py -3 analysis/explore_pass12781_z3curvature.py"""
import json, os, random, itertools, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OCTA = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)]


def edges_of(F):
    E = {}
    for f in F:
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            E.setdefault(frozenset((a, b)), []).append(f)
    return E


def flip(F, rng):
    E = edges_of(F); e = rng.choice(list(E))
    f1, f2 = E[e]; a, b = tuple(e)
    c = next(x for x in f1 if x not in e); d = next(x for x in f2 if x not in e)
    if frozenset((c, d)) in E or c == d: return F
    G = [f for f in F if f not in (f1, f2)]
    G += [(a, c, d), (b, d, c)]
    if any(min(deg(G).values()) < 3 for _ in [0]): return F
    return G


def deg(F):
    D = {}
    for e in edges_of(F):
        for v in e: D[v] = D.get(v, 0) + 1
    return D


def split_face(F, rng):                      # 1->3 move adds a vertex
    f = rng.choice(F); n = 1 + max(v for g in F for v in g); a, b, c = f
    G = [g for g in F if g != f] + [(a, b, n), (b, c, n), (c, a, n)]
    return G


def three_colourable(F):
    D = deg(F); V = sorted(D); adj = {v: set() for v in V}
    for e in edges_of(F):
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    col = {}
    order = sorted(V, key=lambda v: -len(adj[v]))
    def bt(i):
        if i == len(order): return True
        v = order[i]
        for cc in range(3):
            if all(col.get(u) != cc for u in adj[v]):
                col[v] = cc
                if bt(i + 1): return True
                del col[v]
        return False
    return bt(0)


def barycentric(F):
    E = edges_of(F); vid = {}
    def node(key):
        if key not in vid: vid[key] = len(vid)
        return vid[key]
    G = []; colour = {}
    for f in F:
        cf = node(("f", frozenset(f))); colour[cf] = 2
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            ce = node(("e", frozenset((a, b)))); colour[ce] = 1
            for v in (a, b):
                cv = node(("v", v)); colour[cv] = 0
                G.append((cv, ce, cf))
    return G, colour


rng = random.Random(12781); rows = []; mismatches = 0; tested = 0; eulerian = 0
for trial in range(400):
    F = list(OCTA)
    for _ in range(rng.randint(0, 6)): F = split_face(F, rng)
    for _ in range(rng.randint(0, 30)): F = flip(F, rng)
    D = deg(F); even = all(d % 2 == 0 for d in D.values()); col3 = three_colourable(F)
    tested += 1; mismatches += int(even != col3); eulerian += int(even)
    gb = sum((6 - d) * math.pi / 3 for d in D.values())
    rows.append(dict(n=len(D), even=even, three_colourable=col3, gauss_bonnet_over_pi=gb / math.pi))
bary_ok = 0
for trial in range(60):
    F = list(OCTA)
    for _ in range(rng.randint(0, 6)): F = split_face(F, rng)
    for _ in range(rng.randint(0, 20)): F = flip(F, rng)
    G, colour = barycentric(F); D = deg(G)
    proper = all(colour[a] != colour[b] for e in edges_of(G) for a, b in [tuple(e)])
    bary_ok += int(all(d % 2 == 0 for d in D.values()) and proper)
out = dict(tested=tested, heawood_mismatches=mismatches, eulerian_fraction=eulerian / tested,
           gauss_bonnet_all_4pi=all(abs(r["gauss_bonnet_over_pi"] - 4) < 1e-9 for r in rows),
           barycentric_trials=60, barycentric_eulerian_and_dimension_colouring_proper=bary_ok,
           octahedron=dict(degrees=sorted(deg(OCTA).values()), deficits_over_2pi3=[(6 - d) / 2 for d in sorted(deg(OCTA).values())]))
print(json.dumps(out, indent=1))
json.dump(dict(summary=out, samples=rows[:50]), open(os.path.join(ROOT, "data", "explore_pass12781_z3curvature.json"), "w"), indent=1)
