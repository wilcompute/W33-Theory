"""Pass 13026, parts 2-4.
(2) Szilassi analogue of the nine-point map: the dual {6,3}_(3,0) has nine hexagons (vertices of {3,6}_(3,0) = Z[zeta]/3 = AG(2,3)).
    Which hexagon pairs share an edge?  Expectation: all pairs except those inside the three cosets of the rotation-fixed direction
    (the fourth parallel class of AG(2,3), along sqrt(-3)), i.e. adjacency graph K_{3,3,3}.
(3) Csaszar faces as two Fano planes: in Z[zeta]/(2+zeta) = F7, zeta = -2, up triangles z+{0,1,zeta}, down z+{1,1+zeta,zeta}; check that
    each set of seven is a cyclic (7,3,1) difference-set design, i.e. a Fano plane, and that the two are distinct.
(4) Neutral partners at the three rotation fixed points: the 45 is neutral under the family flux (7b214cb3c), so give it three copies
    at the three fixed points of z -> omega z instead.  Coupling psi_a(z_c) phi: is C C^+ proportional to 1 (the universal-coupling
    condition of the strong-CP argument, gauge invariant)?  Families = three-flux modes with (1/2,1/2) (Pass 13024)."""
import itertools, json, math, os
import numpy as np
from toe_pass13026_cover import theta_modes
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); O = {}
# (2)
pts = [(x, y) for x in range(3) for y in range(3)]           # z = x + y zeta mod 3
add = lambda a, b: ((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)
tri = set()
for z in pts:
    tri.add(frozenset((z, add(z, (1, 0)), add(z, (0, 1))))); tri.add(frozenset((add(z, (1, 0)), add(z, (1, 1)), add(z, (0, 1)))))
edges = {frozenset(e) for t in tri for e in itertools.combinations(t, 2)}
nonadj = [frozenset(e) for e in itertools.combinations(pts, 2) if frozenset(e) not in edges]
# fixed direction of multiplication by zeta mod 3: zeta (x + y z) = -y + (x + y) z
rot = lambda a: ((-a[1]) % 3, (a[0] + a[1]) % 3)
dirs = [(1, 0), (0, 1), (1, 1), (1, 2)]
fixed = [d for d in dirs if rot(d) in (d, ((2 * d[0]) % 3, (2 * d[1]) % 3))]
cosets = {frozenset(add(z, ((k * fixed[0][0]) % 3, (k * fixed[0][1]) % 3)) for k in range(3)) for z in pts}
O["nine_hexagons"] = dict(triangles=len(tri), adjacent_pairs=len(edges), nonadjacent_pairs=len(nonadj), rotation_fixed_direction=fixed,
                          nonadjacent_are_fixed_direction_cosets=set(nonadj) == {frozenset(e) for c in cosets for e in itertools.combinations(c, 2)})
print("(2)", O["nine_hexagons"])
# (3)
z7 = (-2) % 7
up = [frozenset(((z) % 7, (z + 1) % 7, (z + z7) % 7)) for z in range(7)]; dn = [frozenset(((z + 1) % 7, (z + 1 + z7) % 7, (z + z7) % 7)) for z in range(7)]
def fano(B): return len(set(B)) == 7 and all(sum(1 for b in B if {p, q} <= b) == 1 for p, q in itertools.combinations(range(7), 2))
O["csaszar_fano"] = dict(up_is_fano=fano(up), down_is_fano=fano(dn), distinct=set(up) != set(dn), up_base=sorted(up[0]), down_base=sorted(dn[0]))
print("(3)", O["csaszar_fano"])
# (4)
tau = np.exp(2j * np.pi / 3)
fp = [np.array([0., 0.]), np.array([1 / 3, 2 / 3]), np.array([2 / 3, 1 / 3])]   # z(1 - omega) in L: z = (1+omega... ) check below
def is_fixed(p):   # omega z = z mod L, z = x + tau y -> omega z = -y + tau (x - y)
    q = np.array([-p[1], p[0] - p[1]]); d = (q - p) % 1; return bool(np.all(np.minimum(d, 1 - d) < 1e-12))
assert all(is_fixed(p) for p in fp)
rows = {}
for a1, at in ((.5, .5), (0, 0)):
    C = np.array([theta_modes(p, tau, a1, at, 3) for p in fp]).T      # C[a, c]
    G = C @ C.conj().T; G = G / np.trace(G).real * 3
    rows[f"({a1},{at})"] = dict(gram=np.round(np.abs(G), 6).tolist(), deviation_from_identity=float(np.abs(G - np.eye(3)).max()), rank=int(np.linalg.matrix_rank(C, 1e-9)))
O["fixed_point_partners"] = rows; print("(4)", {k: (v["deviation_from_identity"], v["rank"]) for k, v in rows.items()})
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13026_maps.json"), "w"), indent=1, default=str)
