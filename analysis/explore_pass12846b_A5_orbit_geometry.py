r"""Pass 12846b -- geometry of the A5 orbits in W(E6) on W(3,3): the 10-orbit of lines (class with line orbits 10+30) and the
5-orbits (class 5+5+10+20).  Concurrency graph of the 10 lines (Petersen = hemi-dodecahedron 1-skeleton?), points covered,
and the 20+20 point orbits."""
import json, os, itertools
import numpy as np
import networkx as nx
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12846_e6_iso_and_A5.py")).read()
exec(src.split("# ---------- (1) isomorphism")[0])
res = {}
def morder(M):
    k, C = 1, M.copy(); I = np.eye(5, dtype=np.int64)
    while not np.array_equal(C, I): C = (C @ M) % 3; k += 1
    return k
ords = {M.tobytes(): morder(M) for M in Wl}
inv2 = [M for M in Wl if ords[M.tobytes()] == 2]; ord3 = [M for M in Wl if ords[M.tobytes()] == 3]
imgP = lambda M, v: norm(M @ np.array(v))
def orbits(G, objs, image):
    seen = set(); out = []
    for o in objs:
        if o in seen: continue
        orb = frozenset(image(M, o) for M in G); seen |= orb; out.append(orb)
    return out
found = {}
for b in ord3:
    for a in inv2:
        if morder((a @ b) % 3) != 5: continue
        G = closure([a, b], 3, limit=200)
        if G is None or len(G) != 60: continue
        Gl = list(G.values())
        lo = sorted(len(o) for o in orbits(Gl, iso, imgP))
        key = tuple(lo)
        if key not in found: found[key] = Gl
    if len(found) >= 2: break
out = {}
for key, Gl in found.items():
    orbs = orbits(Gl, iso, imgP)        # W33 lines (isotropic points of Q(4,3))
    info = {}
    for orb in orbs:
        O = sorted(orb)
        # two W33 lines are concurrent iff the corresponding isotropic points are perpendicular (collinear in Q(4,3))
        Gc = nx.Graph(); Gc.add_nodes_from(range(len(O)))
        for i, j in itertools.combinations(range(len(O)), 2):
            if B(O[i], O[j]) == 0: Gc.add_edge(i, j)
        degs = sorted({d for _, d in Gc.degree()})
        entry = dict(size=len(O), concurrency_degrees=degs, edges=Gc.number_of_edges())
        if len(O) == 10: entry["is_petersen"] = nx.is_isomorphic(Gc, nx.petersen_graph()); entry["complement_is_petersen"] = nx.is_isomorphic(nx.complement(Gc), nx.petersen_graph())
        if len(O) == 5: entry["pairwise_disjoint"] = Gc.number_of_edges() == 0
        info[str(len(O)) + "_" + str(len(info))] = entry
    out[str(key)] = info
res["A5_line_orbit_geometry"] = out
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12846b_A5_orbit_geometry.json"), "w"), indent=1)
# ---------- the 10-line spread: A5 suborbits, orbital Petersen graph, spread stabiliser in W(E6)
sp_out = {}
for key, Gl in found.items():
    orbs = orbits(Gl, iso, imgP); spread = sorted(next(o for o in orbs if len(o) == 10))
    sidx = {v: i for i, v in enumerate(spread)}
    stab0 = [M for M in Gl if imgP(M, spread[0]) == spread[0]]
    subs = sorted(len(o) for o in orbits(stab0, spread, imgP))
    o3 = next(o for o in orbits(stab0, spread, imgP) if len(o) == 3)
    Gp = nx.Graph()
    for M in Gl:
        a = sidx[imgP(M, spread[0])]
        for v in o3: Gp.add_edge(a, sidx[imgP(M, v)])
    sset = set(spread)
    stabS = [M for M in Wl if {imgP(M, v) for v in spread} == sset]
    ords_s = {}
    for M in stabS: o = ords[M.tobytes()]; ords_s[o] = ords_s.get(o, 0) + 1
    sp_out[str(key)] = dict(A5_suborbits_on_spread=subs, orbital_graph_is_petersen=nx.is_isomorphic(Gp, nx.petersen_graph()),
                            spread_stabiliser_order=len(stabS), spread_stabiliser_element_orders=dict(sorted(ords_s.items())))
res["spreads"] = sp_out
print(json.dumps(sp_out, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12846b_A5_orbit_geometry.json"), "w"), indent=1)
# ---------- spread = r^perp cap Q(4,3) for a root point r ?
chk = {}
for key, Gl in found.items():
    spread = set(next(o for o in orbits(Gl, iso, imgP) if len(o) == 10))
    match = [r for r in rootpts if {v for v in iso if B(v, r) == 0} == spread]
    chk[str(key)] = dict(root_points_with_perp_section_equal_spread=len(match))
sections = {}
for r in rootpts + other:
    sec = [v for v in iso if B(v, r) == 0]
    typ = "root" if r in rootpts else "other"
    sections.setdefault(typ, set()).add(len(sec))
# are root sections ovoids (pairwise non-collinear)?
r0 = rootpts[0]; sec0 = [v for v in iso if B(v, r0) == 0]
chk["root_section_sizes"] = sorted(sections["root"]); chk["other_section_sizes"] = sorted(sections["other"])
chk["root_section_is_ovoid"] = all(B(a, b) != 0 for a, b in itertools.combinations(sec0, 2))
res["spread_root_correspondence"] = chk
print(json.dumps(chk, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12846b_A5_orbit_geometry.json"), "w"), indent=1)
for key, Gl in found.items():
    spread = set(next(o for o in orbits(Gl, iso, imgP) if len(o) == 10))
    chk[str(key)]["other_points_with_perp_section_equal_spread"] = len([r for r in other if {v for v in iso if B(v, r) == 0} == spread])
    chk[str(key)]["spread_spans_dim"] = int(np.linalg.matrix_rank(np.array(sorted(spread)) % 3))  # over R as proxy
# count all ovoids (10 pairwise non-collinear isotropic points) via orbit of spread under W(E6)
sp = frozenset(next(o for o in orbits(list(found.values())[0], iso, imgP) if len(o) == 10))
orb = {frozenset(imgP(M, v) for v in sp) for M in Wl}
chk["spread_orbit_size_under_W(E6)"] = len(orb)
sec_ovoids = {frozenset(v for v in iso if B(v, r) == 0) for r in rootpts}
chk["elliptic_section_ovoids"] = len(sec_ovoids); chk["spread_orbit_meets_sections"] = len(orb & sec_ovoids)
print(json.dumps(chk, indent=1))
res["spread_root_correspondence"] = chk
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12846b_A5_orbit_geometry.json"), "w"), indent=1)
