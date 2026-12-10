r"""Pass 12846a -- (1) Proof that the W(E6) stabiliser of a line of W(3,3) (isotropic point of Q(4,3)) is Z3^3 x| B3 with the
standard signed-permutation action: T (order 27, normal, abelian) and the vertex stabiliser H (order 48) are complements; the
conjugation action of H on T is conjugated inside GL(3,3) onto the signed-permutation matrices mod 3.  Since D3/3D3 = Z^3/3Z^3 as
B3-modules (index 2 is a unit mod 3), this is exactly affine B3 mod 3.  Translation Z3 subgroups (13) and their B3 orbit types.
(5) A5 subgroups of W(E6): conjugacy classes (by invariants) and their orbits on the 40 isotropic points (lines of W(3,3)),
the 40 totally isotropic lines (points of W(3,3)), the 36 root points and the 45 others.
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12845_e6_point_stabiliser_fcc27.py")).read()
exec(src.split("# ---------- E6 at 3")[0])   # helpers (cartan, refl, radical_quotient, closure)
res = {}
E6 = cartan(6, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)])
act, keep, _ = radical_quotient(E6, 3)
W = closure([act(M) for M in refl(E6, 3)], 3); Wl = list(W.values())
Gq = np.array(E6)[np.ix_(keep, keep)] % 3
def norm(v):
    v = np.array(v) % 3; f = next(x for x in v if x); return tuple(int(x) for x in (v * pow(int(f), -1, 3)) % 3)
pts = sorted({norm(v) for v in itertools.product(range(3), repeat=5) if any(v)})
Qf = lambda v: int(np.array(v) @ Gq @ np.array(v)) % 3
B = lambda a, b: int(np.array(a) @ Gq @ np.array(b)) % 3
iso = [v for v in pts if Qf(v) == 0]; rootpts = [v for v in pts if Qf(v) == 2]; other = [v for v in pts if Qf(v) == 1]   # vGv = 2 (mod 3) for E6 roots (a.a = 2)
lines = set()
for a, b in itertools.combinations(iso, 2):
    if B(a, b) == 0:
        L = frozenset(norm(np.array(a) * s + np.array(b) * t) for s in range(3) for t in range(3) if (s, t) != (0, 0))
        lines.add(L)
lines = sorted(lines, key=sorted)
# ---------- (1) isomorphism
x0 = iso[0]; stab = [M for M in Wl if norm(M @ np.array(x0)) == x0]
opp = [v for v in iso if B(v, x0) != 0]; oidx = {v: i for i, v in enumerate(opp)}
P = lambda M: tuple(oidx[norm(M @ np.array(v))] for v in opp)
perms = [P(M) for M in stab]
idp = tuple(range(27))
comp = lambda a, b: tuple(a[b[i]] for i in range(27))
inv = lambda a: tuple(sorted(range(27), key=lambda i: a[i]))
def porder(a):
    k, c = 1, a
    while c != idp: c = comp(a, c); k += 1
    return k
T = [p for p in perms if p == idp or (porder(p) == 3 and all(p[i] != i for i in range(27)))]
H = [p for p in perms if p[0] == 0]
assert len(T) == 27 and len(H) == 48
# coordinates on T: pick generators t1,t2,t3
def span(gs):
    S = {idp}
    for g in gs:
        S = {comp(comp(g, g), s) for s in S} | {comp(g, s) for s in S} | S
    return S
gens = []
for t in T:
    if t != idp and t not in span(gens): gens.append(t)
    if len(gens) == 3: break
coord = {}
for a, b, c in itertools.product(range(3), repeat=3):
    e = idp
    for g, k in zip(gens, (a, b, c)):
        for _ in range(k): e = comp(g, e)
    coord[e] = (a, b, c)
assert len(coord) == 27
def mat(h):   # matrix of t -> h t h^-1 in basis gens (columns)
    hi = inv(h); cols = [coord[comp(comp(h, g), hi)] for g in gens]
    return np.array(cols).T % 3
Hm = {mat(h).tobytes(): mat(h) for h in H}
res["H_action_faithful"] = len(Hm) == 48
B3m = []
for pm in itertools.permutations(range(3)):
    for sg in itertools.product((1, 2), repeat=3):
        M = np.zeros((3, 3), dtype=np.int64)
        for i in range(3): M[i, pm[i]] = sg[i]
        B3m.append(M)
B3set = {M.tobytes() for M in B3m}
found = None
for entries in itertools.product(range(3), repeat=9):
    g = np.array(entries, dtype=np.int64).reshape(3, 3)
    if round(np.linalg.det(g)) % 3 == 0: continue
    gi = np.round(np.linalg.inv(g) * np.linalg.det(g)).astype(np.int64) * pow(int(round(np.linalg.det(g))) % 3, -1, 3) % 3
    if not np.array_equal((g @ gi) % 3, np.eye(3, dtype=np.int64)): continue
    if all(((g @ M @ gi) % 3).tobytes() in B3set for M in Hm.values()): found = g; break
res["conjugated_to_signed_permutations"] = found is not None
res["conjugator"] = None if found is None else found.tolist()
res["isomorphism"] = "Stab_W(E6)(line) = T x| H with T = Z3^3 regular on the 27 opposite lines and H acting on T as B3 on F3^3 -> isomorphic to affine B3 mod 3 = (D3/3D3) x| B3" if found is not None else "not established"
# translation Z3 subgroups and B3 orbit types (in the conjugated frame: weight of the vector)
z3 = {}
for t in T:
    if t == idp: continue
    v = np.array(coord[t]); w = (found @ v) % 3 if found is not None else v
    key = frozenset({tuple(int(x) for x in w), tuple(int(x) for x in (2 * w) % 3)})
    z3[key] = int(np.count_nonzero(w))
res["translation_Z3_subgroups"] = len(z3)
res["Z3_types_by_support"] = {str(k): sum(1 for v in z3.values() if v == k) for k in (1, 2, 3)}
print(json.dumps(res, indent=1), flush=True)
# ---------- (5) A5 subgroups
def morder(M):
    k, C = 1, M.copy(); I = np.eye(5, dtype=np.int64)
    while not np.array_equal(C, I): C = (C @ M) % 3; k += 1
    return k
ords = [morder(M) for M in Wl]
inv2 = [M for M, o in zip(Wl, ords) if o == 2]; ord3 = [M for M, o in zip(Wl, ords) if o == 3]
res["involutions"] = len(inv2); res["order3"] = len(ord3)
def sub(gs):
    return closure(gs, 3, limit=200)
tr = lambda M: int(np.trace(M)) % 3
seen_inv = {}
rng = np.random.default_rng(0)
classes = {}
P40 = {v: i for i, v in enumerate(iso)}; Lidx = {L: i for i, L in enumerate(lines)}
def orbits_on(G, objs, image):
    idx = {o: i for i, o in enumerate(objs)}; seen = set(); sizes = []
    for o in objs:
        if o in seen: continue
        orb = {image(M, o) for M in G}; seen |= orb; sizes.append(len(orb))
    return sorted(sizes)
imgP = lambda M, v: norm(M @ np.array(v))
imgL = lambda M, L: frozenset(norm(M @ np.array(v)) for v in L)
tested = 0
for b in ord3[::1]:
    for a in inv2:
        if morder((a @ b) % 3) != 5: continue
        tested += 1
        G = sub([a, b])
        if G is None or len(G) != 60: continue
        Gl = list(G.values())
        key = (tuple(orbits_on(Gl, iso, imgP)), tuple(orbits_on(Gl, lines, imgL)), tuple(orbits_on(Gl, rootpts, imgP)), tuple(orbits_on(Gl, other, imgP)),
               tuple(sorted(tr(M) for M in Gl)))
        classes[key] = classes.get(key, 0) + 1
        if tested > 4000: break
    if tested > 4000: break
res["A5_classes_by_orbit_invariants"] = [dict(on_W33_lines_40=list(k[0]), on_W33_points_40=list(k[1]), on_root_points_36=list(k[2]), on_other_45=list(k[3]), count=v)
                                        for k, v in classes.items()]
print(json.dumps(res["A5_classes_by_orbit_invariants"], indent=1), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12846_e6_iso_and_A5.json"), "w"), indent=1)
print("done")
