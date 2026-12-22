"""Pass 13055.
(1) Axiogenesis consistency.  The required source (Pass 13019): theta_dot = phidot/f ~ 900 GeV at T ~ 3e5 GeV, f <= 8e8 GeV.
    (i) energy fraction of the rotation relative to radiation;  (ii) conserved PQ charge yield Y = f^2 theta_dot / s; with kinetic
    misalignment the axion relic is rho/s = m_a Y; compare with dark matter rho_DM/s0 = 4.4e-10 GeV.  For a QCD axion m_a = 5.7 meV (1e9/f):
    the f that avoids overproduction, and its m_a against the supernova bound.  For an axion-like particle of independent mass: the bound
    on m.
(2) Can alpha_F track alpha_s?  For the radiative lead (Passes 13053-54) a family SU(3)_F coupling must equal alpha_s at both partner scales
    to keep the steps within 1 sigma (0.025).  Running from 1.75e17 to 7.5e11 GeV: the steps shift by alpha Delta(1/alpha) with
    Delta(1/alpha) = (b_F - 7) ln(mu1/mu2) / 2pi.  Allowed |b_F - 7|; b_F for the model's content (families as 3_F Weyl, partners as 3_F
    Dirac).
(3) Neutrino CP: the model's delta_CP in {0, 180 deg} against NuFIT 6.0 (normal ordering).
(4) De Sitter decision: if the heaviest up partner is a contact term at M_11 (Horava-Witten at the GUT scale), its coefficient
    c = M_11 / S0."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
T, th, gstar = 3e5, 900.0, 106.75
s = 2 * math.pi ** 2 / 45 * gstar * T ** 3; rho_rad = math.pi ** 2 / 30 * gstar * T ** 4
DM = 4.4e-10
res = {}
for f in (1e8, 2e8, 4e8, 8e8):
    frac = (f * th) ** 2 / 2 / rho_rad; Y = f * f * th / s; ma = 5.7e-12 * (1e9 / f)      # GeV
    res[f"{f:.0e}"] = dict(rotation_fraction=frac, Y=Y, ma_meV=ma * 1e12, relic_over_DM=ma * Y / DM)
O["axiogenesis"] = res
for k, v in res.items(): print(f"(1) f = {k}: rotation/radiation {v['rotation_fraction']:.3f}, Y = {v['Y']:.1f}, QCD m_a = {v['ma_meV']:.1f} meV, relic/DM = {v['relic_over_DM']:.2f}")
# QCD axion: relic/DM = 5.7e-12*(1e9/f) * f^2 th/s / DM  proportional to f; solve relic = DM
k_ = 5.7e-12 * 1e9 * th / s / DM; f_max = 1 / k_; ma_min = 5.7 * (1e9 / f_max)
O["qcd_axion"] = dict(f_max_no_overproduction=f_max, ma_min_meV=ma_min, sn_bound_meV="about 15-20")
print(f"(1) QCD axion: no overproduction needs f <= {f_max:.2e} GeV, i.e. m_a >= {ma_min:.0f} meV: above the supernova bound -> excluded")
alp = {f"{f:.0e}": DM / (f * f * th / s) * 1e12 for f in (1e8, 8e8)}
O["alp_mass_max_meV"] = alp
print("(1) axion-like particle: m <=", {k: f"{v:.2e} meV" for k, v in alp.items()})
# (2) b_F tolerance
L = math.log(3.3e14 / 7.5e11)   # distance between the two evaluation scales of the radiative steps
alpha = 1 / 37.0
tol = 0.025 / (alpha * L / (2 * math.pi))
# b_F for SU(3)_F: families 16 Weyl per family in 3_F -> (2/3)(1/2)(16) = 16/3; partners per family 10 + 45 Dirac in 3_F -> (4/3)(1/2)(55) = 110/3
b_light = 11 - 16 / 3; b_with = b_light - 110 / 3
O["bF"] = dict(tolerance=tol, b_light_only=b_light, b_with_partners=b_with, needed=7.0)
print(f"(2) |b_F - 7| must be <= {tol:.2f}; b_F (families only) = {b_light:.2f}, with partners = {b_with:.2f} -> fails")
# (3) NuFIT 6.0
O["nufit6_NO"] = dict(delta_best_IC24=212, one_sigma=[171, 238], three_sigma=[124, 364], delta_best_IC19=177,
                      CPC_dchi2=[0.02, 0.55], verdict_180="inside 1 sigma", verdict_0="at the edge of 3 sigma")
print("(3) NuFIT 6.0 NO: delta = 212 (+26/-41) deg [177 (+19/-20) without SK-atm]; CP conservation dchi2 0.02-0.55 -> 180 deg inside 1 sigma, 0 deg at the 3-sigma edge")
# (4) contact term coefficient
for M11 in (1.2e16, 4.3e16):
    O[f"contact_c_M11_{M11:.1e}"] = M11 / 1.75e17
print("(4) contact-term coefficient c = M_11/S0:", {k: round(v, 3) for k, v in O.items() if k.startswith("contact")})
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13055.json"), "w"), indent=1, default=str)
