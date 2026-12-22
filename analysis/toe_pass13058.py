"""Pass 13058 (analytic parts).
(2) Protecting the ALP (Pass 13057 needs Z_N with N >= 8).  Torsion: H1 of the twist-4 base-fibre quotient is (Z/4)^2 (arXiv:2612.30255 eq.
    A.17); torsion classes give discrete gauge symmetries.  With the Z3 centre of E6 (the wall's diagonal Z3), Z4 x Z3 = Z12 acts on Phi with
    charge (1, 1): the lowest Phi^n allowed is n = 12.  ALP mass from Phi^12 / M_P^8.  Discrete anomaly (Ibanez-Ross): Z_N-SU(2)_L^2 needs
    sum_q q T(R) = 0 mod N/2 over Weyl doublets; for Delta_L charge 1, Delta_R charge 0 this is 1/2: state the extra content needed.
(3) Rotation history.  Y = n_theta / s conserved; needed Y = f^2 theta_dot / s at 3e5 GeV with theta_dot = 900 GeV.  Affleck-Dine-type start:
    n_theta ~ eps m_S S_i^2 at H = m_S; T_osc from H(T) = m_S.  Solve S_i for m_S = 1e3 ... 1e9 GeV, eps = 1, 0.1; compare with M_P.
(4) Single-scalar family cascade: S = y v, M_X = g_F v -> M_X/S = g_F / y; the unit loop coefficient needs M_X/S = 0.534 (Pass 13054), so
    y = g_F / 0.534 with g_F from 1/alpha_F = 42.0 (Pass 13057).  One-loop b_F with family-breaking scalars added.
(5) Two-field static gravity: psi = 1 + a/r, chi = N psi = 1 - a/r (both harmonic).  Series of g_tt and g_rr; PPN beta, gamma; ADM mass
    (from psi) and Komar mass (from N)."""
import json, math, os
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
Mp = 2.435e18
# (2)
f = 1.87e8
for n in (8, 12):
    m = math.sqrt(f ** (n - 2) / Mp ** (n - 4)); O[f"ALP_mass_Phi^{n}_eV"] = m * 1e9
print("(2) ALP mass from Phi^n/M_P^(n-4) at f = 1.87e8:", {k: f"{v:.1e} eV" for k, v in O.items() if k.startswith("ALP")})
O["Z12"] = dict(group="Z4 (torsion of H1, discrete gauge) x Z3 (E6 centre)", lowest_operator=12, su2_anomaly_one_delta=0.5, needed_mod=6,
                note="Z12-SU(2)^2 anomaly 1/2 per chiral Delta pair must vanish mod 6: needs further charged doublets or a Green-Schwarz axion")
print("(2) Z12 = Z4 x Z3: lowest PQ-breaking operator Phi^12; Z12-SU(2)^2 anomaly of one chiral Delta pair = 1/2, must vanish mod 6")
# (3)
T3, th, gstar = 3e5, 900.0, 106.75; s3 = 2 * math.pi ** 2 / 45 * gstar * T3 ** 3; Yneed = f * f * th / s3
rows = []
for mS in (1e3, 1e5, 1e7, 1e9):
    Tosc = math.sqrt(mS * 1.2209e19 / (1.66 * math.sqrt(gstar))); sosc = 2 * math.pi ** 2 / 45 * gstar * Tosc ** 3
    for eps in (1.0, 0.1):
        Si = math.sqrt(Yneed * sosc / (eps * mS)); rows.append(dict(m_S=mS, eps=eps, T_osc=Tosc, S_i=Si, S_i_over_MP=Si / Mp))
O["rotation"] = dict(Y_needed=Yneed, rows=rows)
print(f"(3) needed Y = {Yneed:.1f}")
for r in rows: print(f"    m_S = {r['m_S']:.0e}, eps = {r['eps']}: T_osc = {r['T_osc']:.1e}, S_i = {r['S_i']:.1e} = {r['S_i_over_MP']:.1e} M_P")
# (4)
gF = math.sqrt(4 * math.pi / 42.0); y = gF / 0.534
b_light = 11 - 16 / 3
O["cascade_scalar"] = dict(g_F=gF, y_needed=y, b={"families only": b_light, "+ one complex triplet": b_light - 1 / 6, "+ two triplets": b_light - 2 / 6,
                                                   "+ triplet + sextet": b_light - 1 / 6 - 5 / 6}, target_b=[6.9, 1.5])
print(f"(4) g_F = {gF:.3f} -> y = {y:.2f};  b_F:", {k: round(v, 2) for k, v in O['cascade_scalar']['b'].items()}, " target 6.9 +- 1.5")
# (5)
a, r_, U = sp.symbols("a r U", positive=True)
psi = 1 + a / r_; chi = 1 - a / r_; N = chi / psi
gtt = sp.series(-(N ** 2), a, 0, 3).removeO(); grr = sp.series(psi ** 4, a, 0, 2).removeO()
M = 2 * a   # mass from the 1/r term of psi^4 = 1 + 4a/r = 1 + 2M/r
gtt_U = sp.expand(gtt.subs(a, U * r_ / 2)); beta = sp.Rational(1, 2) * sp.Poly(-gtt_U, U).coeff_monomial(U ** 2)
gamma = sp.Poly(sp.expand(grr.subs(a, U * r_ / 2)), U).coeff_monomial(U) / 2
komar = -sp.Poly(sp.expand(sp.series(N, a, 0, 2).removeO()), a).coeff_monomial(a) * r_ * 1   # N ~ 1 - 2a/r -> M_K = 2a
O["two_field"] = dict(g_tt=str(sp.expand(gtt)), beta=str(beta), gamma=str(gamma), M_ADM="2a", M_Komar=str(sp.simplify(komar * a)))
print(f"(5) two harmonic fields: g_tt = {sp.expand(gtt)}; beta = {beta}, gamma = {gamma}; M_ADM = 2a, M_Komar = {sp.simplify(komar * a)}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13058.json"), "w"), indent=1, default=str)
