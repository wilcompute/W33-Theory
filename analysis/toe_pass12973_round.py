"""Pass 12973 (Claude track).
(1) Non-perturbative lifting of the fractional-charge Y=0 doublets (Pass 12972): worldsheet-instanton mass m_D ~ M_s exp(-A), A = curve
    area in string units ~ 2 pi (R M_s)^2 x (curve-class factor); scan R M_s in [1, 3] with M_s ~ 2e17 GeV.  Requirements: m_D >> TeV
    (collider bounds on fractional charges) and m_D > T_rh (no thermal relics; stable by charge conservation).
(2) Simons Observatory 1% lensing on B''s ULA branch after ACT DR6: forecast A_lens = 1.00 +- 0.01 -> extra factor on the ULA end;
    effect on the ledger midpoint ratio.
(4) Homogeneous nearly-Kahler 6-manifolds (Butruille): S^6, S^3xS^3, CP^3, F(1,2) with chi = 2, 0, 4, 6 -> standard-embedding
    generations |chi|/2 = 1, 0, 2, 3: the flag is the unique three-family one."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
Ms = 2e17
res["np_lifting"] = {f"R*Ms={r}": dict(A=2 * math.pi * r * r, m_D_GeV=Ms * math.exp(-2 * math.pi * r * r)) for r in (0.8, 1.0, 1.3, 1.6, 2.0)}
# (2)
lr_so = [math.exp(-((1.00 - x) ** 2) / (2 * 0.01 ** 2)) for x in (0.965, 0.985)]
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
A = L["A"]["evidence"]; B = L["B'"]["evidence"]
midA = sum(A) / 2; midB_now = sum(B) / 2
# B' lower end is set by the ULA branch; SO multiplies it by lr (worst case); upper end (generic axion) unchanged
B_new = [B[0] * min(lr_so), B[1]]
res["SO_forecast"] = dict(lr_range=[min(lr_so), max(lr_so)], odds_now=midA / midB_now, odds_after_SO_null=midA / (sum(B_new) / 2))
# (4)
res["homogeneous_NK"] = {"S6": dict(chi=2, gens=1), "S3xS3": dict(chi=0, gens=0), "CP3": dict(chi=4, gens=2), "F12 flag": dict(chi=6, gens=3)}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12973_round.json"), "w"), indent=1)
