"""Pass 12740 (Claude track): back to the quartic-zero programme.
 (1) B' second dark-matter component coupled to quintessence: radiative naturalness.  A field chi with m_chi(phi) = m0 exp(-beta phi/M_Pl)
     induces delta V ~ m_chi^4/(64 pi^2) ln, so d^2V/dphi^2 ~ beta^2 m_chi^4/(16 pi^2 M_Pl^2) must stay below H0^2:
     m_chi < (16 pi^2 M_Pl^2 H0^2/beta^2)^(1/4).  Window between that and the Lyman-alpha bound for a fraction f of wave dark matter.
 (3) Hybrid with KSVZ axino dark matter (f_a = mu0) instead of bino freeze-in: Omega_axino h^2 = 5.5 g^6 ln(1.211/g)(1e11/f_a)^2 (m/0.1 GeV)(T_R/1e4 GeV)
     (Brandenburg-Steffen): linear in T_R, so the dark-matter tuning factor improves from 1/(6 ln10 x 24 Omega) to 1/(6 ln10 Omega).
 (5) Axion of completion A: m_a = 230 ueV (55.6 GHz), KSVZ/DFSZ couplings, effective coupling at a 19% dark-matter fraction, haloscope coverage.
 (4) Top-mass status (no 2026 ATLAS+CMS combination found): inputs unchanged.
 (2) Ternary multiplier: carry-free signed-digit addition exists in radix 2 as well (Avizienis), so ternary's carry advantage vanishes in the
     carry-free regime; native-cell literature (Etiemble, 32 nm CNTFET) finds ternary carry-propagate adders less efficient than binary.
usage: py -3 analysis/explore_pass12740_round.py"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
MPl = 2.435e27  # reduced Planck mass, eV
H0 = 1.44e-33   # eV (h ~ 0.68)

# (1)
rows = []
for beta in (0.05, 0.1, 0.3):
    mmax = (16 * math.pi ** 2 * MPl ** 2 * H0 ** 2 / beta ** 2) ** 0.25
    rows.append(dict(beta=beta, m_max_eV=mmax))
gev = 1e9
over = 0.1 ** 2 * gev ** 4 / (16 * math.pi ** 2 * MPl ** 2) / H0 ** 2
lya = {1.0: 2e-20, 0.5: 5e-21, 0.2: 1e-21}  # approximate Lyman-alpha lower bounds on wave-DM mass vs fraction (literature-level)
res["Bprime_second_component"] = dict(naturalness=rows, GeV_fermion_overshoot=over, lyman_alpha_min_eV=lya,
                                      window_eV=[lya[0.5], rows[1]["m_max_eV"]],
                                      verdict="a GeV-scale coupled particle destabilises the quintessence potential by ~5e42; the coupled component must "
                                              "be a light boson, 5e-21 eV < m < ~0.02 eV (beta = 0.1), produced non-thermally (misalignment); "
                                              "fifth force acts only within the dark sector, so lunar laser ranging does not apply; stream and CMB "
                                              "limits (beta_eff = sqrt(f) beta ~ 0.07) are borderline")
print(f"(1) GeV coupled DM overshoots H0^2 by {over:.0e}; natural mass ceiling: " + ", ".join(f"beta={r['beta']}: {r['m_max_eV']:.1e} eV" for r in rows) +
      f"; window {lya[0.5]:.0e}-{rows[1]['m_max_eV']:.0e} eV for f = 0.5, beta = 0.1")

# (3) axino
fa = 2.48e19 / 1e9  # GeV  (2.48e10)
g = 0.95
coef = 5.5 * g ** 6 * math.log(1.211 / g) * (1e11 / fa) ** 2
ax = []
for TR in (1e4, 1e6, 1e8):
    m = 0.12 / (coef * (TR / 1e4)) * 0.1  # GeV
    ax.append(dict(T_R=TR, m_axino_GeV=m))
dm_bino = 1 / (6 * math.log(10) * 24 * 0.12) / (1 / 0.3)
dm_axino = 1 / (6 * math.log(10) * 1 * 0.12) / (1 / 0.3)
W = 15.0
hyb_bino = W * 0.05 * dm_bino; hyb_ax = W * 0.05 * dm_axino * 0.25  # x1/4 for the added PQ sector and a free axino mass
res["hybrid_axino"] = dict(coef=coef, rows=ax, dm_factor_bino=dm_bino, dm_factor_axino=dm_axino, evidence_bino_W15=hyb_bino,
                           evidence_axino_W15=hyb_ax, A_escape_W15=0.0565, Bprime_W15=0.0545,
                           verdict="axino freeze-in is linear in T_R: tuning factor x24 better; with a 1/4 penalty for the extra PQ sector the hybrid rises "
                                   "from 0.006 to ~0.032 (still below A and B'); the hybrid then shares f_a = mu0 with completion A")
print(f"(3) axino (f_a = {fa:.2e} GeV): Omega h^2 = 0.12 needs m_axino = " + ", ".join(f"{r['m_axino_GeV']*1e3:.3g} MeV at T_R = {r['T_R']:.0e}" for r in ax) +
      f"; hybrid evidence (W = 15) {hyb_bino:.4f} -> {hyb_ax:.4f} (A 0.057, B' 0.055)")

# (5) axion targets
alpha = 1 / 137.036
ma = 230e-6  # eV
freq = ma / 4.135667e-15 / 1e9  # GHz
gK = alpha / (2 * math.pi * fa) * abs(0 - 1.92)
gD = alpha / (2 * math.pi * fa) * abs(8 / 3 - 1.92)
f_dm = 0.19
res["axion_targets"] = dict(m_a_ueV=230, freq_GHz=freq, g_KSVZ=gK, g_DFSZ=gD, dm_fraction=f_dm, g_eff_KSVZ=gK * math.sqrt(f_dm), g_eff_DFSZ=gD * math.sqrt(f_dm),
                            coverage={"ALPHA": "Phase I 40-80 ueV (axion search 2027-28); later 80-200 ueV -- stops below 230 ueV",
                                      "MADMAX": "40-400 ueV goal; prototype booster during LHC LS3 (mid-2026 to 2029); full search 2030s",
                                      "BREAD": "broadband; pilot results only", "CADEx": "not confirmed in 2026 sources"},
                            kill_line="MADMAX full run excluding g_eff = sqrt(0.19) g_KSVZ at 230 ueV (2030s); post-inflation A predicts a signal there")
print(f"(5) axion 230 ueV = {freq:.1f} GHz; g_KSVZ = {gK:.2e}, g_DFSZ = {gD:.2e} GeV^-1; at 19% DM the effective couplings are {gK*math.sqrt(f_dm):.2e}, "
      f"{gD*math.sqrt(f_dm):.2e} (signal power x0.19)")

res["top_mass"] = dict(latest_combination="ATLAS+CMS Run 1: 172.52 +- 0.33 GeV (2024)", new_2026="ATLAS J/psi 172.17 +- 1.56 GeV (JHEP Apr 2026)",
                       input_used="172.80 +- 0.26 GeV (toponium-corrected, 2603.28865)", changed=False)
res["ternary_multiplier"] = dict(verdict="carry-free addition is available in radix 2 (signed digits), so the carry-chain advantage of ternary disappears in "
                                         "carry-free multipliers; native 32 nm CNTFET ternary adders are less efficient than binary for carry-propagate adders "
                                         "(Etiemble); remaining ternary advantage: wire/storage density (log2 3 bits per line) and PAM3-style links")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12740_round.json"), "w"), indent=1)
