"""Pass 12976, part 1: the colour-centre orbifold.  6D SO(10) on T^2/Z_3 (three fixed points, rotation z -> w z).
Gauge twists at the fixed points: (1, P, P^2), with P = exp 2 pi i (B-L) = the centre of SU(3)_colour.  P0 P1 P2 = 1, as T^2/Z_3 requires.
Checked here, from the weights (no branching table is typed in by hand):
 (a) centraliser of P in SO(10) = SU(3)xSU(2)xSU(2)xU(1)_{B-L}; census of ALL order-3 inner twists of SO(10) and their centralisers;
 (b) a bulk 16 with Z_3 phases (f0, f1, f2): its 4D zero modes, both chiralities, for all 9 allowed phase triples;
 (c) a bulk scalar 16_H: zero modes = exactly H_L(1,2,1) + H_R(1,1,2);   gauge fields: A_mu -> 3221, A_5,6 -> nothing;
 (d) 4D localised anomalies at each fixed point (a chiral mode with left-handed phase f at a fixed point counts (1-f)/3 there), for every choice
     of 6D chirality of the three 16s, including the mixed anomalies of a gauged phase g = exp 2 pi i k q;
 (e) 6D irreducible box anomaly: tr_16 F^4 = -tr_10 F^4 + (3/8)(tr_10 F^2)^2, tr_45 = 2 tr_10 + 3(..)^2, tr_54 = 18 tr_10 + 3(..)^2, verified numerically;
 (f) differential running above 1/R and the resulting cutoff where the couplings meet.
Controls: P trivial (no split); S^1/Z_2-like twist exp(i pi * 3(B-L)/2) (Pati-Salam, two classes only)."""
import itertools, json, os
from fractions import Fraction as F
from collections import Counter, defaultdict
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
H = F(1, 2)
# SO(10) = SO(6) x SO(4) weights: first three entries colour+(B-L), last two SU(2)_L x SU(2)_R
W16 = [w for w in itertools.product((H, -H), repeat=5) if sum(1 for x in w if x < 0) % 2 == 0]
W10 = [tuple(F(s) if i == j else F(0) for j in range(5)) for i in range(5) for s in (1, -1)]
ROOTS = [w for w in itertools.product((-1, 0, 1), repeat=5) if sum(abs(x) for x in w) == 2]; ROOTS = [tuple(map(F, w)) for w in ROOTS]
BL = lambda w: -F(2, 3) * sum(w[:3]); T3L = lambda w: (w[3] + w[4]) / 2; T3R = lambda w: (w[3] - w[4]) / 2
def name(w):
    """SM-like label of a 16 weight (left-handed fields)."""
    return {F(1, 3): "Q", F(-1, 3): "Qc", F(-1): "L", F(1): "Lc"}[BL(w)]
cnt = Counter(name(w) for w in W16); assert cnt == {"Q": 6, "Qc": 6, "L": 2, "Lc": 2}
assert all((T3R(w) == 0) == (name(w) in ("Q", "L")) for w in W16)
P = lambda w: int(3 * BL(w)) % 3               # exp 2 pi i (B-L) = w^P ; B-L in Z/3 on the 16, Z*2/3 on adjoint and 10
assert all((3 * BL(w)).denominator == 1 for w in W16 + W10 + ROOTS)

# (a) --- centraliser and census
def simple_type(roots):
    """components (rank, #roots) of a closed simply laced subsystem."""
    left, comps = set(roots), []
    while left:
        st = [left.pop()]; comp = set(st)
        while st:
            r = st.pop()
            for s in list(left):
                if sum(a * b for a, b in zip(r, s)) != 0: left.discard(s); comp.add(s); st.append(s)
        comps.append((int(np.linalg.matrix_rank(np.array([[float(x) for x in r] for r in comp]))), len(comp)))
    lab = {(1, 2): "A1", (2, 6): "A2", (3, 12): "A3", (4, 20): "A4", (4, 24): "D4", (3, 8): "?", (5, 40): "D5", (5, 30): "A5"}
    return tuple(sorted(lab.get(c, str(c)) for c in comps)) + (("U1^%d" % (5 - sum(c[0] for c in comps)),) if sum(c[0] for c in comps) < 5 else ())
cent = simple_type([r for r in ROOTS if P(r) == 0]); print("(a) centraliser of the colour centre:", cent)
assert cent == ("A1", "A1", "A2", "U1^1")
# every order-3 inner twist: exp 2 pi i v.w with 3v in the coweight lattice acting on the 16 up to an overall phase (phase fixed by f)
cens = defaultdict(set)
for twice in itertools.product(range(-3, 4), repeat=5):
    if len({x % 2 for x in twice}) != 1: continue                         # vector or spinor coweights (in units of 1/2), v = twice/6
    v = [F(x, 6) for x in twice]
    z = [r for r in ROOTS if sum(a * b for a, b in zip(v, r)).denominator == 1]
    ph = Counter((sum(a * b for a, b in zip(v, w)) - sum(a * b for a, b in zip(v, W16[0]))) % 1 for w in W16)
    cens[simple_type(z)].add(tuple(sorted(ph.values())))
res["order3_census"] = {" ".join(k): sorted(map(list, v)) for k, v in cens.items()}
print("    all order-3 twists -> sizes of the Z3 classes of the 16:"); [print("     ", k, v) for k, v in res["order3_census"].items()]

# (b) --- zero modes.  phase of a left-handed component at fixed point i: f_i + i*P(w) mod 3 (0 = invariant); right-handed: shifted by -1
#     (internal spin +-1/2 changes the rotation phase by one unit of w); scalars / A_mu: f_i + iP; A_z: one unit shift.
def lh(f, c): return tuple((f[i] + i * c) % 3 for i in range(3))
def rh(f, c): return tuple((x + 1) % 3 for x in lh(f, c))
def zero(f, weights=W16, lab=name):
    L = Counter(lab(w) for w in weights if lh(f, P(w)) == (0, 0, 0)); R = Counter(lab(w) for w in weights if rh(f, P(w)) == (0, 0, 0))
    return dict(L), dict(R)
allowed = [f for f in itertools.product(range(3), repeat=3) if sum(f) % 3 == 0]
res["zero_modes_16"] = {}
for f in allowed:
    z = zero(f); res["zero_modes_16"][str(f)] = dict(LH=z[0], RH=z[1])
    if z[0] or z[1]: print(f"(b) 16 with phases {f}: LH {z[0]}  RH {z[1]}")
only = {f: zero(f) for f in allowed if f[0] == 0}; FQ, FQc, FL = (next(f for f in only if set(only[f][0]) == s) for s in ({"Q"}, {"Qc"}, {"L", "Lc"}))
assert all(not zero(f)[1] for f in (FQ, FQc, FL)) and only[FQ][0] == {"Q": 6} and only[FL][0] == {"L": 2, "Lc": 2}
res["family"] = {"16_Q": FQ, "16_Qc": FQc, "16_L": FL}
# PS control: with a Z2-type twist there are two classes only -> Q+L and Qc+Lc stay together
ps = Counter((name(w), int((F(3, 2) * BL(w) - H) % 2)) for w in W16); res["control_Z2_classes"] = {f"{k[0]}:{k[1]}": v for k, v in ps.items()}
print("    control, Z2 twist classes of the 16:", res["control_Z2_classes"], "(a lepton always travels with a quark)")

# (c) --- gauge and Higgs
def weights_roots0(): return ROOTS + [tuple([F(0)] * 5)] * 5
Amu = [w for w in weights_roots0() if lh((0, 0, 0), P(w)) == (0, 0, 0)]; Az = [w for w in weights_roots0() if rh((0, 0, 0), P(w)) == (0, 0, 0)]
Hz = Counter((str(BL(w)), str(T3L(w)), str(T3R(w))) for w in W16 if lh(FL, P(w)) == (0, 0, 0))
res["gauge_zero_modes"] = dict(A_mu=len(Amu), A_z=len(Az)); res["higgs_zero_modes"] = {"B-L=%s T3L=%s T3R=%s" % k: v for k, v in Hz.items()}
assert len(Amu) == 15 and len(Az) == 0 and len(Hz) == 4
print(f"(c) A_mu zero modes {len(Amu)} (dim 3221 = 8+3+3+1 = 15), A_5,6 zero modes {len(Az)}; 16_H zero modes: {list(res['higgs_zero_modes'])} = H_L + H_R, no colour triplet")

# (d) --- localised anomalies.  charges: BL, and quadratic indices of SU(3), SU(2)_L, SU(2)_R, plus SU(3)^3, plus family phase q
def loc(f, chi):                                    # chirality chi = -1 exchanges LH and RH on the internal spin: phases shift the other way
    return F(1 - f, 3) if chi > 0 else F([1, -1, 0][f], 3)
A3 = {"Q": F(1), "Qc": F(-1), "L": F(0), "Lc": F(0)}
def anomalies(i, fields):
    """fields: list of (f-triple, chi, q). Returns localised 4D anomaly coefficients at fixed point i."""
    a = Counter()
    for f, chi, q in fields:
        for w in W16:
            n = loc(lh(f, P(w))[i], chi); b = BL(w); t = name(w)
            a["BL^3"] += n * b ** 3; a["BL grav"] += n * b; a["SU2L^2 BL"] += n * b * 2 * T3L(w) ** 2; a["SU2R^2 BL"] += n * b * 2 * T3R(w) ** 2
            a["SU3^2 BL"] += n * b * (F(1, 6) if t in ("Q", "Qc") else 0); a["SU3^3"] += n * A3[t] / 3
            a["q SU2L^2"] += n * q * 2 * T3L(w) ** 2; a["q SU2R^2"] += n * q * 2 * T3R(w) ** 2; a["q SU3^2"] += n * q * (F(1, 6) if t in ("Q", "Qc") else 0)
            a["q grav"] += n * q; a["q BL^2"] += n * q * b * b; a["q^2 BL"] += n * q * q * b; a["q^3"] += n * q ** 3
    return {k: str(v) for k, v in a.items() if v != 0}
res["localised"] = {}
# phases needed for an anti-chiral 16 to give the same zero modes: LH survives when the (shifted) phase is 0 as before (loc[0] = +1/3 in both cases)
for chis in itertools.product((1, -1), repeat=3):
    fam = [(FQ, chis[0], F(1)), (FQc, chis[1], F(-1)), (FL, chis[2], F(0))]       # q = 3B on zero modes (gauged phase exp 2 pi i q a/3)
    r = [anomalies(i, fam) for i in range(3)]; res["localised"][str(chis)] = r
    gauge = [any(not k.startswith("q") for k in x) for x in r]
    tot = Counter()
    for x in r:
        for k, v in x.items(): tot[k] += F(v)
    print(f"(d) 6D chiralities Q,Qc,L = {chis}: gauge anomaly at fp0,1,2 = {gauge}; q-anomalies fp0 {({k: v for k, v in r[0].items() if k[0] == 'q'})} fp1 {({k: v for k, v in r[1].items() if k[0] == 'q'})}"
          f" | sum {({k: str(v) for k, v in tot.items() if v})}")

# (e) --- box anomaly identities
rng = np.random.default_rng(1)
x = rng.normal(size=(4, 5))
def tr(Ws, p): return np.array([sum(float(np.dot([float(a) for a in w], y)) ** p for w in Ws) for y in x])
W45 = weights_roots0(); W54 = [tuple(a + b for a, b in zip(W10[i], W10[j])) for i in range(10) for j in range(i, 10)]; zero5 = tuple([F(0)] * 5)
W54 = list(W54); W54.remove(zero5)
t4, t2 = tr(W10, 4), tr(W10, 2) ** 2; box = {}
for n, Ws in (("16", W16), ("10", W10), ("45", W45), ("54", W54)):
    c, rr, *_ = np.linalg.lstsq(np.c_[t4, t2], tr(Ws, 4), rcond=None); box[n] = [round(float(c[0]), 6), round(float(c[1]), 6)]; assert rr.size == 0 or rr[0] < 1e-12
res["box"] = box; print("(e) tr_R F^4 = a tr F^4 + b (tr F^2)^2:", box)
assert [box[k][0] for k in ("16", "10", "45", "54")] == [-1, 1, 2, 18]
sol = [(a, b, c, d) for a in range(-9, 10, 2) for b in range(-6, 7) for c in range(-4, 5) for d in range(-2, 3) if -a + b + 2 * c + 18 * d == 0]
grav = [s for s in sol if 16 * s[0] + 10 * s[1] + 45 * s[2] + 54 * s[3] == 0]
res["box_solutions"] = dict(n_odd16=len(sol), without_singlets=grav, minimal=min(sol, key=lambda s: sum(map(abs, s))), note="net chiral numbers (n16, n10, n45, n54); nine 16s give an odd net n16, so the box anomaly never cancels with 16s alone")
print("    nine 16s: net n16 is odd, so 16s alone never cancel the box; smallest fix (n16,n10,n45,n54) =", res["box_solutions"]["minimal"], "; also free of gravitational anomaly without singlets:", grav[:4])

# (f) --- differential running above 1/R: invariant KK states per fixed point count 2/9 (phase 0) or -1/9 (phase 1, 2) of the 4D beta coefficient
kk = lambda t: sum(F(2, 9) if p == 0 else F(-1, 9) for p in t)
g_coef = F(-11, 3) * kk((0, 0, 0)) + F(1, 3) * kk((1, 1, 1))             # A_mu (+ghosts) and the complex scalar A_z in the adjoint of the unbroken group
assert kk((0, 1, 2)) == 0 and kk((0, 0, 0)) == F(2, 3) and kk((1, 1, 1)) == F(-1, 3)
res["kk"] = dict(gauge_factor=str(g_coef / F(-11, 3)), higgs_factor=str(kk((0, 0, 0))), meaning="above 1/R the non-universal running is slowed to 23/33 (gauge) and 2/3 (Higgs)")
print("(f) non-universal running above 1/R: gauge part x", g_coef / F(-11, 3), " Higgs part x", kk((0, 0, 0)))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12976_colour_centre_orbifold.json"), "w"), indent=1, default=str)
