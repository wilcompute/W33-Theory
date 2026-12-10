r"""Pass 12847c -- (4) topological sectors of the octagon ring liquid: linear Z2 invariants (edge sets X with |oct cap X| even for
all 1620 apartments) and the parity of the number of cycles under flips;  (5) hemi-polyhedra in W(3,3): A5 orbits on the 36
spreads (an orbit of 6 = hemi-icosahedron vertex set, K6), and the twelve 5-cycles of the Petersen orbital graph on a spread
(two A5 orbits of 6 = the two hemi-dodecahedral pentagon systems).
"""
import json, os, itertools, random
import numpy as np
import networkx as nx
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# ---------- (4)
src = open(os.path.join(HERE, "explore_pass12845b_flip_perron_dmc.py")).read()
exec(src.split("rnd = random.Random(1); res = {}")[0])
res = {}
# linear invariants: nullspace over F2 of the 1620 x 160 apartment-incidence matrix
Mx = np.zeros((len(octs), 160), dtype=np.uint8)
for k, c in enumerate(octs): Mx[k, c] = 1
def rank2(M):
    M = M.copy() % 2; r = 0
    for c in range(M.shape[1]):
        piv = next((i for i in range(r, M.shape[0]) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r
rk = rank2(Mx); res["apartment_span_rank_F2"] = rk; res["linear_Z2_invariants_dim"] = 160 - rk
res["note_linear"] = "invariant edge sets = orthogonal complement of the apartment span = cut space (dim 79); on 2-factors every cut has constant parity, so no nontrivial linear sector label"
rnd = random.Random(5); w = Walker(random_2factor(777)); par_changes = []
for _ in range(3000):
    c0 = len(cycles(w.F)); w.hop(rnd); c1 = len(cycles(w.F)); par_changes.append((c1 - c0) % 2)
res["cycle_number_parity_flips"] = dict(changed=int(sum(par_changes)), unchanged=int(len(par_changes) - sum(par_changes)))
print(json.dumps(res, indent=1), flush=True)
# ---------- (5)
res4 = dict(res)
src2 = open(os.path.join(HERE, "explore_pass12846_e6_iso_and_A5.py")).read()
exec(src2.split("# ---------- (1) isomorphism")[0])
def morder(M):
    k, C = 1, M.copy(); Id = np.eye(5, dtype=np.int64)
    while not np.array_equal(C, Id): C = (C @ M) % 3; k += 1
    return k
imgP = lambda M, v: norm(M @ np.array(v))
spreads = [frozenset(v for v in iso if B(v, r) == 0) for r in rootpts]
sidx = {s: i for i, s in enumerate(spreads)}
A5s = {}
inv2 = [M for M in Wl if morder(M) == 2]; ord3 = [M for M in Wl if morder(M) == 3]
for b in ord3:
    for a in inv2:
        if morder((a @ b) % 3) != 5: continue
        Gs = closure([a, b], 3, limit=200)
        if Gs is None or len(Gs) != 60: continue
        Gl = list(Gs.values())
        key = tuple(sorted(len({imgP(M, v) for M in Gl}) for v in iso))
        if key not in A5s: A5s[key] = Gl
    if len(A5s) >= 2: break
out = {}
for key, Gl in A5s.items():
    seen = set(); sp_orbits = []
    for s in spreads:
        if s in seen: continue
        orb = {frozenset(imgP(M, v) for v in s) for M in Gl}; seen |= orb; sp_orbits.append(orb)
    e = dict(orbits_on_36_spreads=sorted(len(o) for o in sp_orbits))
    six = [o for o in sp_orbits if len(o) == 6]
    if six:
        O6 = sorted(six[0], key=sorted)
        inter = sorted({len(set().union(*[set()]) | (a & b)) for a, b in itertools.combinations(O6, 2)})
        e["six_orbit_pairwise_intersection_sizes"] = sorted({len(a & b) for a, b in itertools.combinations(O6, 2)})
        trip = {}
        for t in itertools.combinations(range(6), 3):
            k = len(O6[t[0]] & O6[t[1]] & O6[t[2]]); trip[k] = trip.get(k, 0) + 1
        e["six_orbit_triple_intersections"] = trip
    # Petersen pentagons on an invariant spread
    inv_sp = [o for o in sp_orbits if len(o) == 1]
    if inv_sp:
        S = sorted(next(iter(inv_sp[0])))
        si = {v: i for i, v in enumerate(S)}
        stab0 = [M for M in Gl if imgP(M, S[0]) == S[0]]
        o3 = [o for o in ({frozenset(imgP(M, v) for M in stab0) for v in S}) if len(o) == 3][0]
        Pg = nx.Graph()
        for M in Gl:
            for v in o3: Pg.add_edge(si[imgP(M, S[0])], si[imgP(M, v)])
        cyc5 = [frozenset(c) for c in nx.simple_cycles(Pg.to_directed()) if len(c) == 5]
        cyc5 = list({c for c in cyc5})
        def img_c(M, c): return frozenset(si[imgP(M, S[j])] for j in c)
        seen = set(); porb = []
        for c in cyc5:
            if c in seen: continue
            orb = {img_c(M, c) for M in Gl}; seen |= orb; porb.append(len(orb))
        e["petersen_5cycles"] = len(cyc5); e["A5_orbits_on_5cycles"] = sorted(porb)
    out[str(key)] = e
res = res4; res["A5_hemi"] = out
print(json.dumps(out, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12847c_liquid_sectors_hemi.json"), "w"), indent=1)
