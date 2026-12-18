"""Pass 12979, part 1: can a Z3 acting on (K3, V) x T^2 give three colour-split families from the nine 27s = H^1(K3, V) (V an SU(3) bundle, c2 = 15)?
Pass 12978 needs, at the E6 point, ONE common phase on all nine: |tr(s0 | H^1)| = 9 (then LH - RH = 9 = 3 families x {Q, Qc, L}); tr(s0 t) = tr(t) = 0.
R-phase p at a fixed point <-> the 2-form of K3 rotates by 2p+1 mod 3: p = 1 (no light superpartners) = symplectic; p = 0, 2 = non-symplectic (CY3, N = 1).
Holomorphic Lefschetz with H^0 = H^2 = 0:  -tr(s | H^1(V)) = sum over fixed locus.
 symplectic order 3: six points, local (w, w^2), each tr(V_p)/3.   non-symplectic: n points (w^2, w^2) and curves (1, w) (Artebani-Sarti invariants).
Calibrations: V = O must give 2 (symplectic) and 1 + conj (non-symplectic) for every case."""
import cmath, itertools, json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}; w = cmath.exp(2j * math.pi / 3); near = lambda a, b: abs(a - b) < 1e-9
# --- symplectic
pt = 1 / ((1 - w) * (1 - w.conjugate())); assert near(6 * pt, 2)
def chars(tr, total):
    """integers (a,b,c) >= 0 with a + b w + c w^2 = tr, a + b + c = total"""
    return [(a, b, total - a - b) for a in range(total + 1) for b in range(total + 1 - a) if near(a + b * w + (total - a - b) * w * w, tr)]
el0 = {"(1,1,1)w^%d" % k: 3 * w ** k for k in range(3)}; el0["(1,w,w2)"] = 0
z9 = cmath.exp(2j * math.pi / 9); el1 = {"z9 w^%d (1,1,w2)" % k: z9 * w ** k * (2 + w * w) for k in range(3)}        # projective lift: cube = centre of SU(3)
assert all(near(v ** 1, v) for v in el1.values()); sols = set()
for comb in itertools.combinations_with_replacement(el0.values(), 6):
    for c in chars(-sum(comb) * pt, 9): sols.add(c)
best = max(a - c for p in sols for a, _, c in itertools.permutations(p))
proj = max(abs(sum(c)) for c in itertools.combinations_with_replacement(el1.values(), 6)) / 3
res["symplectic"] = dict(allowed_characters=sorted(sols), max_net_27_like=best, max_abs_trace=6, needed=9, max_abs_trace_projective_lift=proj, max_complete_families=best // 3)
print("symplectic s0: allowed (a,b,c) on the nine 27s:", sorted(sols)); print("  largest LH - RH =", best, "of the 9 needed; |tr| <= 6, projective lift <=", round(proj, 3)); assert (9, 0, 0) not in sols and best < 9
# the translation twist t: characters (3,3,3), from (1,w,w2) at all six points
assert (3, 3, 3) in sols
# --- non-symplectic
def locus():
    for r in range(2, 21, 2):
        m = (22 - r) // 2
        for a in range(0, min(r, m) + 1):
            g4, k4 = 22 - r - 2 * a, 6 + r - 2 * a
            if g4 % 4 or k4 % 4 or g4 < 0 or k4 < 4: continue
            yield dict(n=r // 2 - 1, g=g4 // 4, k=k4 // 4, r=r, a=a, m=m)
def contrib(o, V_pts, V_curves):
    """o: eigenvalue of the 2-form; cotangent action: points (o^2,o^2), curve normal (o).  V_pts: traces; V_curves: list of (g, [(eigenvalue, rank, degree)])"""
    p = 1 / ((1 - o ** 2) ** 2); t = sum(x * p for x in V_pts)
    for g, parts in V_curves:
        for e, rk, d in parts: t += e * ((d + rk * (1 - g)) / (1 - o) - rk * o * (2 * g - 2) / (1 - o) ** 2)   # int ch(V) Td(C) / (1 - o exp(-N))
    return t
L = list(locus()); cal = []
for c in L:
    assert 2 + c["r"] - c["m"] == c["n"] + (2 - 2 * c["g"]) + 2 * (c["k"] - 1)                           # topological Lefschetz
    got = contrib(w, [1] * c["n"], [(c["g"], [(1, 1, 0)])] + [(0, [(1, 1, 0)])] * (c["k"] - 1)); cal.append(near(got, 1 + w) or near(got, 1 + w.conjugate()))
assert all(cal) and len(L) >= 20; print("non-symplectic loci:", len(L), "all calibrated on V = O")
found = []
for c in L:
    if c["k"] > 3: continue
    hit = None
    for D in range(0, 19):                                                                                  # total split |d| on the main curve
        for d1 in range(-D, D + 1):
            d2 = D - abs(d1)
            for s in {d2, -d2}:
                ds = (d1, s, -d1 - s)
                for es in ((1, w, w * w), (1, 1, 1)):
                    for pts in itertools.combinations_with_replacement(list(el0.values()), min(c["n"], 3)):
                        pts = list(pts) + [0] * (c["n"] - len(pts))
                        v = contrib(w, pts, [(c["g"], list(zip(es, (1, 1, 1), ds)))] + [(0, [(1, 1, 0), (w, 1, 0), (w * w, 1, 0)])] * (c["k"] - 1))
                        if abs(abs(v) - 9) < 1e-9 and any(near(v, -9 * w ** j) for j in range(3)): hit = dict(c, degrees=ds, eigen="regular" if es[1] != 1 else "scalar")
                        if hit: break
                    if hit: break
                if hit: break
            if hit: break
        if hit: break
    if hit: found.append(hit)
res["non_symplectic"] = dict(loci=len(L), loci_with_numerical_solution=found); print("non-symplectic s0: loci admitting |tr| = 9 numerically:", len(found)); [print("   ", f) for f in found[:8]]
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12979_lefschetz.json"), "w"), indent=1, default=str)
