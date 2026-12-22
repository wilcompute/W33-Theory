"""Pass 13057 (analytic parts).
(2) An axion-like particle from the Delta-partner mass field.  M_Delta = r k (3 S + ...) with r = 9.9e-5, k = 0.84: the lightest Delta is
    ~ 2.5e-4 S2.  If its mass comes from <Phi> with Phi charged under a U(1) acting chirally on Delta only (colour singlets), the phase has
    no QCD anomaly (an ALP) and a hypercharge and SU(2)_L anomaly.  f = M_Delta3 / y.  Requirements (Passes 13019, 13055): f <= 8e8 GeV;
    the conserved rotation must not overproduce dark matter: m <= DM s / (f^2 theta_dot) at T = 3e5 GeV.  Quality: explicit breaking by
    Planck-suppressed Phi^n / M_P^(n-4) gives m^2 ~ f^(n-2) / M_P^(n-4); the smallest n allowed.
(3) Target for any radiative cascade: if step_n = ln(4 pi / alpha_h(S_{n+1})), the data fix 1/alpha_h at S1 and S2 and the one-loop b_h.
    Propagate the profiled step errors (Pass 13054).
(5) Post-Newtonian beta of a single-field 'exchange-rate' gravity (parallel track, CRYSTAL_GRAVITY.md): V(u) = 1 - 2u + c u^2 + ..., lapse
    N = V, u = U/2 with U the Newtonian potential.  The static self-energy rule (1 - u) V' + 2 V = 0 fixes c; beta follows from
    g_tt = -N^2 = -(1 - 2U + 2 beta U^2 + ...).  Which c gives beta = 1, and is it compatible with the rule?"""
import json, math, os
import numpy as np
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
# (2)
S2 = 7.4819e11; r, k = 9.9e-5, 0.84; MD3 = 3 * r * k * S2
T, th, gstar = 3e5, 900.0, 106.75; s = 2 * math.pi ** 2 / 45 * gstar * T ** 3; DM = 4.4e-10; Mp = 2.435e18
alp = {}
for y in (0.3, 1.0, 3.0):
    f = MD3 / y; mmax = DM * s / (f * f * th)
    nmin = None
    for n in range(5, 30):
        if (n - 2) * math.log10(f) - (n - 4) * math.log10(Mp) <= 2 * math.log10(mmax): nmin = n; break
    alp[str(y)] = dict(f=f, f_ok=f <= 8e8, m_max_eV=mmax * 1e9, n_min=nmin)
O["alp"] = dict(M_Delta3=MD3, by_coupling=alp)
print(f"(2) lightest Delta partner ~ {MD3:.2e} GeV")
for y, v in alp.items(): print(f"    y = {y}: f = {v['f']:.2e} GeV (<= 8e8: {v['f_ok']}), m_max = {v['m_max_eV']*1e3:.1f} meV, Planck-suppressed breaking needs n >= {v['n_min']}")
# anomaly coefficients for a chiral U(1) on one vector-like Delta doublet (Y = +-1/2): E_Y = 2 * (1/2)^2 = 1/2, N_QCD = 0, T(SU2) = 1/2
O["alp_anomalies"] = dict(N_QCD=0, E_hypercharge=0.5, SU2=0.5)
# (3) radiative cascade target
st = json.load(open(os.path.join(ROOT, "data", "toe_pass13054_steps.json")))
s1, e1 = st["1"]["center"], st["1"]["sigma"]; s2, e2 = st["2"]["center"], st["2"]["sigma"]
S1, S2v = 3.3188e14, 7.4819e11
ia1 = math.exp(s1) / (4 * math.pi); ia2 = math.exp(s2) / (4 * math.pi)
L = math.log(S1 / S2v); b = 2 * math.pi * (ia1 - ia2) / L
# errors (independent steps)
dia1 = ia1 * e1; dia2 = ia2 * e2; db = 2 * math.pi * math.hypot(dia1, dia2) / L
O["cascade_target"] = dict(inv_alpha_S1=[ia1, dia1], inv_alpha_S2=[ia2, dia2], b=[b, db], QCD_inv_alpha=[40.78, 33.99], QCD_b=7)
print(f"(3) radiative cascade needs 1/alpha_h(3.3e14) = {ia1:.1f} +- {dia1:.1f}, 1/alpha_h(7.5e11) = {ia2:.1f} +- {dia2:.1f}, b_h = {b:.1f} +- {db:.1f}"
      f"  (QCD in the fit: 40.8, 34.0, b = 7)")
# (5) beta
u, c, U = sp.symbols("u c U")
V = 1 - 2 * u + c * u ** 2
rule = sp.expand((1 - u) * sp.diff(V, u) + 2 * V)
c_rule = sp.solve(sp.Poly(rule, u).coeff_monomial(u), c)
N = V.subs(u, U / 2)
gtt = sp.series(N ** 2, U, 0, 3).removeO()
beta = sp.solve(sp.Eq(sp.Poly(gtt, U).coeff_monomial(U ** 2), 2 * sp.Symbol("b")), sp.Symbol("b"))[0]
O["beta"] = dict(rule_c=[str(x) for x in c_rule], beta_of_c=str(sp.simplify(beta)), beta_at_rule=str(beta.subs(c, c_rule[0])), c_for_beta1=str(sp.solve(sp.Eq(beta, 1), c)))
print(f"(5) self-energy rule fixes c = {c_rule}; beta(c) = {sp.simplify(beta)}; beta at the rule = {beta.subs(c, c_rule[0])}; beta = 1 needs c = {sp.solve(sp.Eq(beta, 1), c)}")
print(f"    with c = 2 the rule fails at first order: (1-u)V' + 2V = {sp.expand(rule.subs(c, 2))}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13057.json"), "w"), indent=1, default=str)
