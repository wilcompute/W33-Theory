"""Pass 12960 (Claude track): consistent M_t rows at PDG 2026 (172.60 +- 0.27), rule (a), and ordering crossover.
(1) A: |dlog10 mu0/dM_t| on [172.50,172.70] (was 172.70-172.90, Pass 12909).
(2) B': |dy'/dM_t| on [172.50,172.70] with the Pass 12908 recipe (ypt from Pass 12907, M5 = M5f(0.088e-6), M_VL 1740).
(3) C-DM sharpness: replace the 'direct' 172.56 +- 0.31 likelihood by PDG 2026 172.60 +- 0.27 (keep toponium 172.80 +- 0.26).
(4) Ordering crossover: A's factor K(r) -> P_A(NO)/(1/2) = 0.842 as r -> 0, so normal ordering at any significance moves A
    by at most K_now/0.842 - 1."""
import json, math, os
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
# (1)
G85 = {"__name__": "x", "__file__": os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py")}
exec(open(os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py"), encoding="utf-8").read().split("res = {}")[0], G85)
mu0 = G85["mu0"]
res["A_slope_172p60"] = abs(math.log10(mu0(172.70)) - math.log10(mu0(172.50))) / 0.2
res["A_slope_172p80_old"] = json.load(open(os.path.join(ROOT, "data", "toe_pass12909_round.json")))["A_audit"]["dlog10mu0_dMt"]
# (2)
src = open(os.path.join(HERE, "toe_pass12907_fcc.py"), encoding="utf-8").read(); src = src[:src.index("# control")]
G = {"__file__": os.path.join(HERE, "toe_pass12907_fcc.py"), "__name__": "p12907fcc"}
exec(compile(src, "toe_pass12907_fcc_head", "exec"), G)
ypt, M5f = G["ypt"], G["M5f"]
yB = lambda Mt: ypt(M5f(0.088e-6), 1740.0, withY=True, Mt=Mt)
res["Bp_dy_dMt_172p60"] = (yB(172.70) - yB(172.50)) / 0.2
res["Bp_dy_dMt_172p80_old"] = json.load(open(os.path.join(ROOT, "data", "toe_pass12908_ledger.json")))["Bprime_audit"]["dy_dMt_172p80"]
# (3)
src3 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}; exec(src3, G3); mu0b = G3["mu0"]
MP, MH, W = 2.435e18, 125.20, 15.0
M_of = lambda nf: (96 * math.pi ** 2 * MP ** 2 * MH ** 2 / nf) ** 0.25
mt_at = lambda Ms, a_s: brentq(lambda m: math.log(mu0b(m, a3=a_s)) - math.log(Ms), 170.5, 175.0, xtol=1e-4)
gauss = lambda x, m, s: math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))
fac = {}
for Nmax in (16, 64, 256):
    for a_s in (0.1180, 0.1183):
        lo, hi = mt_at(M_of(4), a_s), mt_at(M_of(Nmax), a_s)
        grid = [lo + (hi - lo) * (i + 0.5) / 200 for i in range(200)]
        for lab, (m, s) in {"toponium": (172.80, 0.26), "PDG 2026": (172.60, 0.27)}.items():
            fac[f"Nmax {Nmax}, a_s {a_s}, {lab}"] = W * sum(gauss(x, m, s) for x in grid) / len(grid)
res["CDM_mt_factor_new"] = [min(fac.values()), max(fac.values())]; res["CDM_mt_factor_detail"] = fac
res["CDM_mt_factor_old"] = [14.655127494378053, 21.609401489936154]
# (4)
r59 = json.load(open(os.path.join(ROOT, "data", "toe_pass12959_ledger_refresh.json")))
Kinf = (1 - r59["P_A_IO"]) / 0.5
res["ordering_K_limit_NO_certain"] = Kinf
res["max_further_A_shift_from_ordering"] = Kinf / r59["ordering_factor_new"][0] - 1
print(json.dumps({k: v for k, v in res.items() if k != "CDM_mt_factor_detail"}, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12960_consistent_mt.json"), "w"), indent=1)
