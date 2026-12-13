"""Pass 12959 (Claude track): ledger refresh under change-policy rule (a) - new data.
(1) Neutrino ordering: post-JUNO global fit Delta chi^2(IO-NO) = 4.6 (no SK/IC atm) and 9.4 (with)
    [arXiv:2601.09791, JHEP04(2026)089]; JUNO+LBL Bayes factor 10.18 for NO [arXiv:2609.37895] (consistent with 4.6).
    Replaces NuFIT 6.0 (6.1 / ~0) in A's ordering factor K = [P_A(NO) + P_A(IO) r]/(1/2 + r/2) (Pass 12903 recipe),
    r = L_IO/L_NO = KamLAND-Zen x cosmology x oscillation.
(2) PDG 2026 M_t = 172.60 +- 0.27 GeV (was 172.71 +- 0.23 combined): mu0 and the slope rows.
(3) Belle II B -> p X_inv (arXiv:2610.11335 review) restates the 2601.07104 exclusion already charged in Pass 12908: no change.
(4) Parallel 10D EYM radion comparator (c12c6b04e s6, S^6) versus B' (one micron dark dimension): an S^6 of micron size
    would need M_* = (M_P^2/R^6)^(1/8) - excluded; the comparator lives at a different scale, so B''s radion row is unaffected."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
lp = json.load(open(os.path.join(ROOT, "data", "toe_pass12902_lepto.json")))
sNO = lp["success"]["NO (m1 = 0)|Lambda = f_a"]; sIO = lp["success"]["IO (m3 = 0)|Lambda = f_a"]; pIO = sIO / (sIO + sNO)
kz = lp["L_KamLANDZen"]["IO"] / lp["L_KamLANDZen"]["NO"]
def Krange(Losc):
    Ks = {}
    for ck, cv in lp["L_cosmology"].items():
        for ok, ov in Losc.items():
            r = kz * cv * ov; Ks[f"{ck} | {ok}"] = ((1 - pIO) + pIO * r) / (0.5 + 0.5 * r)
    return Ks
old = Krange(lp["L_oscillation"])
new = Krange({"post-JUNO global, no atm (dchi2 4.6)": math.exp(-4.6 / 2), "post-JUNO global, with SK+IC atm (dchi2 9.4)": math.exp(-9.4 / 2)})
res = dict(P_A_IO=pIO, ordering_factor_old=[min(old.values()), max(old.values())], ordering_factor_new=[min(new.values()), max(new.values())],
           ordering_factor_new_detail=new, JUNO_LBL_bayes_factor_NO=10.18,
           sources=["arXiv:2601.09791 (JHEP04(2026)089)", "arXiv:2609.37895"])
print("ordering factor old", res["ordering_factor_old"], "new", res["ordering_factor_new"])
# (2) mu0 at PDG 2026
G85 = {"__name__": "x", "__file__": os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py")}
exec(open(os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py"), encoding="utf-8").read().split("res = {}")[0], G85)
mu0 = G85["mu0"]
m_old, m_new = mu0(172.71), mu0(172.60)
slope_new = (math.log10(mu0(172.70)) - math.log10(mu0(172.50))) / 0.2
res["mu0"] = dict(Mt_old=172.71, mu0_old=m_old, Mt_PDG2026=172.60, sMt_PDG2026=0.27, mu0_PDG2026=m_new,
                  mu0_band_1sigma=[mu0(172.87), mu0(172.33)], dlog10mu0_dMt_at_172p60=slope_new,
                  FUT_closure_prediction=[172.68, 0.30], FUT_pull_sigma=(172.68 - 172.60) / math.hypot(0.27, 0.30))
print("mu0", res["mu0"])
# (4) radion scale argument
MP, R_um = 2.435e18, 1e-6 / 1.973e-16  # GeV, micron in GeV^-1
res["S6_micron_Mstar_GeV"] = (MP ** 2 / R_um ** 6) ** (1 / 8)
print("M_* for a micron S^6:", res["S6_micron_Mstar_GeV"])
res["Belle_II_2610_11335"] = "restates 2601.07104 exclusion already charged (Pass 12908): no change"
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12959_ledger_refresh.json"), "w"), indent=1)
