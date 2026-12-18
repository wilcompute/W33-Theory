"""Pass 12977, parts 3-5.
 (3) full local audit of the colour-centre SO(10) orbifold with von Gersdorff's formulas (hep-th/0612212, eqs 3.18, 3.33): F0/2pi = (1/3, 0, -1/3) for local phase
     (0,1,2); gauge anomaly ~ Tr F0 F^3 (and TrR^2 Tr F0 F); internal-Lorentz anomaly ~ Tr[(3 (F0/2pi)^2 - 2/9) (F^2, R^2)].  One family = three 16 (phase 0 at the SO(10)
     point) + three 10 (phase p at that point, p scanned).
 (4) strong CP: size of the parity-allowed operator (|H_R|^2 - |H_L|^2) G Gtilde, and which symmetry forbids it.
 (5) how well M_t and alpha_s must be known to separate the 54 and 45 cases."""
import itertools, json, math, os
from collections import Counter
from fractions import Fraction as F
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}; H = F(1, 2)
W16 = [w for w in itertools.product((H, -H), repeat=5) if sum(x < 0 for x in w) % 2 == 0]; W10 = [tuple(F(s) if i == j else F(0) for j in range(5)) for i in range(5) for s in (1, -1)]
BL = lambda w: -F(2, 3) * sum(w[:3]); L3 = lambda w: (w[3] + w[4]) / 2; R3 = lambda w: (w[3] - w[4]) / 2; P = lambda w: int(3 * BL(w)) % 3
f0 = {0: F(1, 3), 1: F(0), 2: F(-1, 3)}; lor = lambda p: 3 * f0[p] ** 2 - F(2, 9)
col = lambda w: (w[0] - sum(w[:3]) / 3)                                             # an SU(3) Cartan weight component: 2 * (index) ~ sum col^2, cubic ~ sum col^3
def local(i, fam):
    a, l = Counter(), Counter()
    for Ws, (p0, p1, p2) in fam:
        for w in Ws:
            p = ((p0, p1, p2)[i] + i * P(w)) % 3; c = {"BL": BL(w), "3": col(w), "L": L3(w), "R": R3(w)}
            for x in itertools.combinations_with_replacement(c, 3): a["".join(x) if len(set(x)) > 1 else x[0] + "^3"] += f0[p] * c[x[0]] * c[x[1]] * c[x[2]]
            a["R2 BL"] += f0[p] * c["BL"]
            for x in itertools.combinations_with_replacement(c, 2): l[x] += lor(p) * c[x[0]] * c[x[1]]
            l["R2"] += lor(p)
    return {k: str(v) for k, v in a.items() if v}, {str(k): str(v) for k, v in l.items() if v}
tr16 = [(0, 0, 0), (0, 1, 2), (0, 2, 1)]; res["audit"] = {}
def zero10(p): return [BL(w) for w in W10 for d in (0, 1) if all((p[i] + i * P(w) + d) % 3 == 0 for i in range(3))]
for p in (None, 0, 1, 2):
    t10 = [] if p is None else [t for t in itertools.product(range(3), repeat=3) if t[0] == p and sum(t) % 3 == 0]
    fam = [(W16, t) for t in tr16] + [(W10, t) for t in t10]; r = [local(i, fam) for i in range(3)]; zm = sum(len(zero10(t)) for t in t10)
    res["audit"][f"10s at phase {p}"] = dict(zero_modes_of_10s=zm, gauge=[x[0] for x in r], lorentz=[x[1] for x in r]); print(f"(3) 10s at phase {p}: extra zero modes {zm}; gauge anomalies {[x[0] for x in r]}; Lorentz {[x[1] for x in r]}")
g = res["audit"]["10s at phase 1"]; assert g["zero_modes_of_10s"] == 0 and all(not x for x in g["gauge"]) and all(set(x) <= {"R2"} for x in g["lorentz"])
assert any(set(x) - {"R2"} for x in res["audit"]["10s at phase None"]["lorentz"])        # control: without the 10s the mixed Lorentz-gauge anomaly is there
res["gravity"] = dict(net_dimension_three_families=3 * (3 * 16 + 3 * 10), need="234 neutral 6D Weyl fermions of opposite chirality (or fewer with mixed family chiralities) for Tr R^4")
# (4)
vp = 8.8e10; res["theta"] = {}
for lab, Lam in (("Lambda = 3.8e16 (Lambda R = 2)", 3.8e16), ("Lambda = 5.9e16 (Lambda R = 8)", 5.9e16), ("M_Pl", 2.435e18)):
    for s_ in (1, .1, .01): th = 8 * math.pi ** 2 * (vp / Lam) ** 2 * s_; res["theta"][f"{lab}, S/Lambda = {s_}"] = dict(theta=th, d_n_e_cm=1.2e-16 * th)
for k, v in res["theta"].items(): print(f"(4) {k}: theta {v['theta']:.1e}  d_n {v['d_n_e_cm']:.1e} e cm (limit 1.8e-26)")
# (5)
t = json.load(open(os.path.join(ROOT, "data", "toe_pass12976_threshold.json"))); a, b = t["cases"]["54 r=1.50"]["Mt"], t["cases"]["45+ r=1.01"]["Mt"]; sl = t["budget"]["alpha_s_0009"] / .0009; gu = t["budget"]["gut_rms_for_unit_Delta"]
res["top_test"] = dict(split=b - a, dMt_dalpha_s=sl, scenarios={})
for lab, sm, sa, th, D in (("today", .27, .0009, .15, 1), ("HL-LHC + lattice alpha_s", .20, .0005, .15, 1), ("FCC-ee threshold + lattice", .045, .0003, .05, 1), ("FCC-ee, Tera-Z alpha_s", .035, .0001, .03, 1), ("same, GUT thresholds known to 1/3", .035, .0001, .03, 1 / 3)):
    s = math.sqrt(sm ** 2 + (sl * sa) ** 2 + th ** 2 + (gu * D) ** 2); res["top_test"]["scenarios"][lab] = dict(sigma=s, separation_sigma=(b - a) / s, model_prior_free_test_sigma=s); print(f"(5) {lab}: sigma {s:.3f} GeV -> {(b - a) / s:.1f} sigma between 54 and 45")
# independent check: eq (2) of 2506.20708, alpha_s = 0.1175 + 0.0008 (M_t - 172.6)/0.29
m = 172.6 + .29 * (.1180 - .1175) / .0008; res["external_check"] = dict(their_Mt_at_0p1180=m, ours=[a, b], their_slope=.29 / .0008, our_slope=sl); print("    published relation at alpha_s = 0.1180: M_t =", round(m, 2), " ours", round(a, 2), "-", round(b, 2), "; slopes GeV per unit alpha_s:", round(.29 / .0008), round(sl)); assert a < m < b
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12977_audit.json"), "w"), indent=1)
