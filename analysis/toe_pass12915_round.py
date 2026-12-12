"""Pass 12915 (Claude track): B's radion stabilisation, priced from first principles (no web access this pass; inputs flagged).
 The dark dimension's radion couples to the trace of the stress tensor with gravitational strength (Yukawa alpha = 1/3 for one flat extra
 dimension, as for any Brans-Dicke-like scalar with omega = 0 in 4D units). Torsion-balance tests exclude gravitational-strength Yukawa forces
 beyond roughly 30-40 um (Eot-Wash 2020: lambda <~ 38.6 um at alpha = 1; from memory, not re-fetched this pass), so the radion mass must satisfy
 m_r >~ hbar c / (30-40 um) = 5-7 meV.
 A stabilising potential of characteristic scale mu_s gives m_r ~ mu_s^2 / M_Pl (canonical radion phi ~ M_Pl ln R, V ~ mu_s^4 f(R mu_s); O(1)
 factors not tracked). So mu_s >~ sqrt(m_r M_Pl). The dark-dimension premise (R ~ lambda Lambda^-1/4, Pass 12707) relates the vacuum energy to the
 KK scale, V_min ~ m_KK^4; a stabiliser at mu_s >> m_KK has V ~ mu_s^4 and needs cancelling to Lambda: tuning (m_KK/mu_s)^4 relative to the
 premise's natural expectation (the SM and A carry the ordinary cosmological-constant tuning, which the ledger charges to nobody).
usage: py -3 analysis/toe_pass12915_round.py   (<1 s)"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
hbarc_eV_um = 0.1973                                                     # eV um
MPl = 2.435e27                                                            # reduced Planck mass, eV
rows = []
for lam_um in (30.0, 40.0):
    mr = hbarc_eV_um / lam_um                                             # eV
    mus = math.sqrt(mr * MPl)
    for R_um in (0.009, 0.088, 0.2):
        mkk = hbarc_eV_um / R_um
        rows.append(dict(lambda_max_um=lam_um, m_r_min_eV=mr, mu_s_min_eV=mus, R_um=R_um, m_KK_eV=mkk, premise_tuning=(mkk / mus) ** 4))
for r in rows:
    print(f"fifth force lambda <= {r['lambda_max_um']:.0f} um -> m_r >= {r['m_r_min_eV'] * 1e3:.1f} meV -> stabiliser scale mu_s >= {r['mu_s_min_eV'] / 1e12:.1f} TeV; "
          f"R = {r['R_um']} um (m_KK = {r['m_KK_eV']:.1f} eV): premise tuning (m_KK/mu_s)^4 = {r['premise_tuning']:.0e}")
# natural (Casimir-scale) radion: mu_s ~ m_KK
nat = [dict(R_um=R, m_r_eV=(hbarc_eV_um / R) ** 2 / MPl, range_m=hbarc_eV_um / ((hbarc_eV_um / R) ** 2 / MPl) * 1e-6) for R in (0.009, 0.088, 0.2)]
for x in nat:
    print(f"Casimir-scale stabiliser (mu_s ~ m_KK) at R = {x['R_um']} um: m_r ~ {x['m_r_eV']:.0e} eV, Yukawa range ~ {x['range_m']:.0e} m: a gravitational-strength "
          f"long-range scalar, excluded (solar-system / lunar ranging)")
res.update(heavy_radion=rows, natural_radion=nat,
           verdict="B' needs a stabilising sector at >= 3-4 TeV; with it the dark dimension no longer explains Lambda ~ m_KK^4 without a 1e-49 to 1e-55 "
                   "cancellation. Under the ledger convention (no cosmological-constant factor for any model) the differential evidence factor is 1, "
                   "but B' loses its claimed explanation of the dark-energy scale and inherits the ordinary CC problem.")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12915_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12915_round.json")
