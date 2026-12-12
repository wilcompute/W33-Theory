"""Pass 12903 (Claude track): evidence ledger update.
 Inputs (cited, not recomputed):
   * evidence vs SM at W = 15 GeV (SM top-mass prior width), Pass 12744: B' 0.055, A 0.030-0.043, hybrid 0.004-0.006 (bino 0.006, axino 0.004);
     W = 5 and 2 GeV scale by 1/3 and 2/15 as in Pass 12733's table (the m_t factor is linear in W).
   * hybrid unification factor F(sigma) from data/toe_pass12903_so10.json (pseudo-Goldstone SO(10) realisation, all Super-K limits imposed).
     Ledger convention (Passes 12710, 12733): unification was neither credited nor charged, i.e. the hybrid was assumed to unify;
     F is therefore a penalty (probability that a random vacuum of the realisation reproduces alpha3 within sigma).
   * A's neutrino-ordering factor from data/toe_pass12902_lepto.json: A predicts P_A(IO) = s_IO / (s_IO + s_NO) from the leptogenesis
     success fractions, the SM reference has P(IO) = 1/2; the data enter through L_IO / L_NO (KamLAND-Zen x cosmology x oscillations), so
     the factor is K = [P_A(NO) + P_A(IO) r] / [1/2 + r/2], r = L_IO / L_NO.
     (A's 0nubb-rate likelihood within each ordering is the same as the SM's light-nu-exchange one at m_lightest = 0, so it cancels.)
   * FCC-hh discrimination (Pass 12716, ~45:1) depends on y'(M_VL), set below M_SS; GUT thresholds do not enter: unchanged.
usage: py -3 analysis/toe_pass12903_evidence.py   (<1 s)"""
import json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
so = json.load(open(os.path.join(ROOT, "data", "toe_pass12903_so10.json")))
lp = json.load(open(os.path.join(ROOT, "data", "toe_pass12902_lepto.json")))
res = {}
EV15 = {"B'": (0.055, 0.055), "A": (0.030, 0.043), "hybrid": (0.004, 0.006)}
# (a) hybrid unification penalty
F = so["evidence_factor"]; PR = so["prior_sensitivity"]
Fs = [F["two_loop_sigma0.2"], F["two_loop_sigma0.3"], F["two_loop_sigma0.5"]] + [PR[p]["F_sigma0p3"] for p in PR]
Flo, Fhi, Fc = min(Fs), max(Fs), F["two_loop_sigma0.3"]
hyb = (EV15["hybrid"][0] * Flo, EV15["hybrid"][1] * Fhi)
print(f"(a) hybrid unification factor F: central {Fc:.3f} (sigma 0.3, 12902 prior); range over sigma 0.2-0.5 and three priors {Flo:.3f}-{Fhi:.3f}")
print(f"(a) hybrid evidence at W = 15: {EV15['hybrid'][0]}-{EV15['hybrid'][1]} -> {hyb[0]:.4f}-{hyb[1]:.4f} (central {EV15['hybrid'][0] * Fc:.4f}-{EV15['hybrid'][1] * Fc:.4f})")
res["hybrid"] = dict(F_central=Fc, F_range=[Flo, Fhi], evidence_W15=list(hyb), evidence_W15_central=[EV15["hybrid"][0] * Fc, EV15["hybrid"][1] * Fc])
# (b) A's ordering factor
sNO = lp["success"]["NO (m1 = 0)|Lambda = f_a"]; sIO = lp["success"]["IO (m3 = 0)|Lambda = f_a"]
pIO = sIO / (sIO + sNO); kz = lp["L_KamLANDZen"]["IO"] / lp["L_KamLANDZen"]["NO"]
Ks = {}
for ck, cv in lp["L_cosmology"].items():
    for ok, ov in lp["L_oscillation"].items():
        r = kz * cv * ov
        K = ((1 - pIO) + pIO * r) / (0.5 + 0.5 * r)
        Ks[f"{ck} | {ok}"] = dict(r=r, K=K)
        print(f"(b) {ck} | {ok}: L_IO/L_NO = {r:.4f} -> A/SM ordering factor K = {K:.3f}")
Kv = [v["K"] for v in Ks.values()]
Aev = (EV15["A"][0] * min(Kv), EV15["A"][1] * max(Kv))
print(f"(b) P_A(IO) = {pIO:.3f} (leptogenesis success IO {sIO:.3f}, NO {sNO:.3f}); K = {min(Kv):.3f}-{max(Kv):.3f}; "
      f"A evidence at W = 15 (axion constraints already inside, Pass 12744): {EV15['A'][0]}-{EV15['A'][1]} -> {Aev[0]:.4f}-{Aev[1]:.4f}")
res["A"] = dict(P_IO=pIO, factors=Ks, K_range=[min(Kv), max(Kv)], evidence_W15=list(Aev))
# (c) table at three W
tab = {}
for W, sc in ((15, 1.0), (5, 1 / 3), (2, 2 / 15)):
    tab[str(W)] = {"B'": [EV15["B'"][0] * sc] * 2, "A": [Aev[0] * sc, Aev[1] * sc], "hybrid": [hyb[0] * sc, hyb[1] * sc]}
    bp = EV15["B'"][0] * sc
    print(f"(c) W = {W:2d} GeV: B' {bp:.4f}; A {Aev[0] * sc:.4f}-{Aev[1] * sc:.4f}; hybrid {hyb[0] * sc:.5f}-{hyb[1] * sc:.5f}")
res["table"] = tab
res["FCC_hh"] = "unchanged (~45:1, Pass 12716): y'(M_VL) is fixed below M_SS, GUT thresholds do not enter"
res["meta"] = dict(inputs=dict(evidence="Pass 12744 (W = 15)", F="data/toe_pass12903_so10.json", ordering="data/toe_pass12902_lepto.json"),
                   caveat="unification treated as a penalty (the ledger assumed it); counting it as a successful prediction against an SM with a "
                          "flat alpha3 prior would instead multiply by F x (prior width)/(sqrt(2 pi) sigma), a gain for any width above ~1")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12903_evidence.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12903_evidence.json")
