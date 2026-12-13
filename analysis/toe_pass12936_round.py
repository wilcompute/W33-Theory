"""Pass 12936 (Claude track): five follow-ups to the A-U1' model (Passes 12932-12935).
 (1) DFSZ-type route: can the MSSM Higgs bilinear carry a gauge-protected PQ charge while tan beta = 1 is protected? Constraints on U(1)' charges:
     shift-symmetric Kahler |H_u + H_d^dag|^2 needs q_u = -q_d; equal soft masses under the U(1)' D-term (D' ~ m_soft^2/g' after soft breaking)
     need q_u = q_d; a gauge-protected PQ coupling phi^k H_u H_d needs q_u + q_d = -k q_phi != 0.
 (2) String scale if M_SS = mu0: large-volume (LVS) relations m_3/2 ~ W0 M_P/V, M_s ~ M_P/sqrt(V); unsequestered m_soft ~ m_3/2,
     sequestered m_soft ~ W0 M_P/V^(3/2). Gauge couplings at M_s from the two-loop running of Pass 12935.
 (3) Bino freeze-in (T_rh ~ m/23, Pass 12935) vs thermal leptogenesis (T_rh >~ 2e9 GeV, Giudice et al. hep-ph/0310123 order): joint window.
 (4) Structural prior for A-U1': choice among known derivations of lambda(M)=0 and among ways to tie f_a to M_SS.
 (5) Completion A's own axion quality: dimension n of Planck-suppressed PQ violation needed at f_a = mu0 (non-SUSY V ~ f^n/M^(n-4));
     discrete gauge Z_N protection obeys the Ibanez-Ross condition N_Q = 0 mod N for KSVZ quarks (no Green-Schwarz), i.e. N_DW >= N >= n.
usage: py -3 analysis/toe_pass12936_round.py   (~1 min)"""
import json, math, os
import sympy as sp
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10; chi = 0.0755 ** 4

# ---- (1)
qu, qd, k, qphi = sp.symbols("q_u q_d k q_phi")
sol = sp.solve([sp.Eq(qu, -qd), sp.Eq(qu, qd)], [qu, qd], dict=True)
pq = [s[qu] + s[qd] for s in sol]
res["dfsz"] = dict(solution=str(sol), Hu_Hd_charge=str(pq), verdict="q_u = q_d = 0: H_u H_d is U(1)'-neutral, so mu H_u H_d is allowed and "
                   "no gauge-protected PQ charge can sit on the Higgs bilinear; colour anomaly must come from new heavy quarks (floor of Pass 12935 stands)")
print("(1) tan beta = 1 constraints on Higgs U(1)' charges ->", sol, "; H_u H_d charge", pq)

# ---- (2) LVS
p35 = json.load(open(os.path.join(ROOT, "data", "toe_pass12935_round.json")))
lvs = {}
for W0 in (0.01, 1.0, 10.0):
    V_u = W0 * MP / mu0; Ms_u = MP / math.sqrt(V_u)
    V_s = (W0 * MP / mu0) ** (2 / 3); Ms_s = MP / math.sqrt(V_s)
    lvs[str(W0)] = dict(V_unseq=V_u, Ms_unseq=Ms_u, V_seq=V_s, Ms_seq=Ms_s, m32_seq=W0 * MP / V_s)
    print(f"(2) W0 = {W0}: unsequestered V = {V_u:.1e}, M_s = {Ms_u:.1e}; sequestered V = {V_s:.1e}, M_s = {Ms_s:.1e}, m_3/2 = {W0 * MP / V_s:.1e}")
poles = [v["scale"] for v in p35["two_loop_poles"].values()]
res["lvs"] = lvs
res["Ms_range"] = [min(min(v["Ms_unseq"], v["Ms_seq"]) for v in lvs.values()), max(max(v["Ms_unseq"], v["Ms_seq"]) for v in lvs.values())]
res["pole_range"] = [min(poles), max(poles)]
print(f"(2) string scale {res['Ms_range'][0]:.1e}-{res['Ms_range'][1]:.1e} GeV vs hypercharge strong-coupling scale {min(poles):.1e}-{max(poles):.1e}: "
      f"{'field theory ends before the pole' if res['Ms_range'][1] < min(poles) else 'overlap'}")

# ---- (3) bino + leptogenesis
Tlep = 2e9
x = 23.0
m_needed = Tlep * x
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
mu0f = G3["mu0"]
from scipy.optimize import brentq
Mt_max = brentq(lambda m: math.log10(mu0f(m, a3=0.1180)) - math.log10(m_needed), 171.5, 173.5, xtol=1e-3)
res["bino_lepto"] = dict(T_lepto_min=Tlep, m_chi_min=m_needed, M_SS_min=m_needed, Mt_max=Mt_max, pull_combined=(172.71 - Mt_max) / 0.23)
print(f"(3) thermal leptogenesis (T_rh >= {Tlep:.0e}) + bino freeze-in (T_rh = m/23) need m_chi >= {m_needed:.1e} <= M_SS <= mu0 -> M_t <= {Mt_max:.2f} "
      f"({(172.71 - Mt_max) / 0.23:+.1f} sigma vs combined 172.71); otherwise non-thermal leptogenesis")

# ---- (4) structural prior
mech_lambda = ["SUSY tan beta = 1 (shift-symmetric Kahler)", "SUSY tan beta = 1 (H_u <-> H_d^dag exchange)", "supersoft Dirac gauginos",
               "5D gauge-Higgs unification", "Higgs parity / mirror Z2"]
mech_fa = ["U(1)' broken by soft terms (f ~ M_SS/g')", "anomalous U(1) D-term (f ~ sqrt(m M))", "Kim-Nilles / flat direction (f ~ sqrt(M_SS M))"]
susy_share = 3 / 5  # three of five lambda=0 mechanisms are supersymmetric
f = (susy_share / 3 / 3, susy_share / 3 * 1.0)  # pick U(1)' among 3 f_a routes; tan beta route 1/3 of SUSY ones, or allow any SUSY route
res["structural_prior"] = dict(lambda_mechanisms=mech_lambda, fa_mechanisms=mech_fa, factor=f)
print(f"(4) structural prior for A-U1': {f[0]:.3f}-{f[1]:.3f} (vs A's coincidence factor 1/8 = 0.125)")

# ---- (5) A's quality
def n_nonsusy(fv):
    n = 5
    while fv ** 4 * (fv / MP) ** (n - 4) > 1e-10 * chi: n += 1
    return n
qa = {f"{fv:.0e}": n_nonsusy(fv) for fv in (1e10, 2.5e10, 5.6e10, 1e11)}
cmax = 1e-10 * chi / ((2.5e10) ** 5 / MP)
res["A_quality"] = dict(n_needed=qa, dim5_coefficient_max=cmax, Z_N_floor="Ibanez-Ross: Z_N x SU(3)^2 anomaly N_Q/2 = 0 mod N/2 -> N_Q = N_DW >= N >= n")
print(f"(5) A at f_a = 1e10-1e11 (non-SUSY): PQ-violating operators must start at dimension {qa}; a dimension-5 coefficient must be <= {cmax:.0e}; "
      f"gauge-discrete Z_N protection needs N_DW >= N >= {min(qa.values())} heavy quarks (same floor as A-U1') unless Green-Schwarz")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12936_round.json"), "w"), indent=1, default=str)
print("wrote data/toe_pass12936_round.json")
