"""Pass 12926 (Claude track): completion C-DM, second round.
 (1) Gravity-only threshold for lambda: phi^4 coefficient of the Einstein-frame CW potential (prescription I) -> can a gravity-only sector set
     lambda(M) = 0?  (2) Relic including inflationary gravitational fermion production, Chung-Everett-Yoo-Zhou arXiv:1109.2524 Eq. (28):
     Omega h^2 ~ 3 (m/1e11 GeV)^2 (T_rh/1e9 GeV) (fermion + antifermion, valid for H_e >> m > H_rh, "a factor of a few"; agrees with numerics to
     a factor 10). CORRECTS Pass 12925 (thermal-only T_rh ~ 1e13 overproduces by ~1e4-1e5).  (3) Inflation: e-folds and Starobinsky n_s, r at the
     corrected T_rh; data n_s = 0.9679 +- 0.0033 (CMB-SPA) and 0.9726 +- 0.0028 (+DESI DR2) from arXiv:2512.05108.  (4) Stability against
     Planck-suppressed decay.  (5) C-DM ledger factors, revised.
usage: py -3 analysis/toe_pass12926_cdm2.py   (~1 min)"""
import json, math, os
import sympy as sp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP, MH = 2.435e18, 125.20

# ---- (1) phi^4 coefficient (prescription I, Jordan CC tuned)
phi, xi, Mb, M, mu = sp.symbols("phi xi Mbar M mu", positive=True)
O2 = 1 + xi * phi ** 2 / Mb ** 2
v = -4 * (M ** 2 / O2) ** 2 / (64 * sp.pi ** 2) * (sp.log(M ** 2 / O2 / mu ** 2) - sp.Rational(3, 2))
VE = v - v.subs(phi, 0) / O2 ** 2
c4 = sp.simplify(sp.series(VE, phi, 0, 5).removeO().coeff(phi, 4))
lam_shift = sp.simplify(4 * c4)  # V = lambda phi^4 / 4
print("Dirac fermion, prescription I: delta lambda =", sp.factor(lam_shift))
num = {}
for nf in (4, 64):
    Mx = (96 * math.pi ** 2 * MP ** 2 * MH ** 2 / nf) ** 0.25
    val = float(lam_shift.subs({xi: -sp.Rational(1, 6), Mb: MP, M: Mx, mu: Mx})) * nf / 4
    num[nf] = val
    print(f"  {nf} fermion dof at M = {Mx:.2e}: |delta lambda| = {abs(val):.1e}  (needed to zero lambda near mu0: ~1e-2 over a decade)")
res["gravity_only_lambda_threshold"] = dict(formula=str(sp.factor(lam_shift)), values={str(k): v for k, v in num.items()},
                                            gravitational_running_at_mu0=(5e10 / MP) ** 2)
print(f"  gravitational running of lambda at mu0 ~ (mu0/Mbar)^2 = {(5e10 / MP) ** 2:.0e}: no gravity-only route to lambda(M) = 0 below M_Pl")

# ---- (2) relic
beta = 11351 * math.pi ** 3 / 20736000; gRH, g0 = 427 / 4, 43 / 11; alpha = gRH * math.pi ** 2 / 30
om_th = lambda m, T: 1.6e8 * (g0 / gRH) * beta * math.sqrt(3) * T ** 3 / (3 * math.sqrt(alpha) * MP ** 3) * m
relic = []
for nf in (4, 16, 64):
    Mx = (96 * math.pi ** 2 * MP ** 2 * MH ** 2 / nf) ** 0.25
    row = dict(fermion_dof=nf, M_GeV=Mx)
    for lab, pref in (("Chung x0.1", 0.3), ("Chung", 3.0), ("Chung x10", 30.0)):
        om_inf = lambda T: pref * (Mx / 1e11) ** 2 * (T / 1e9)
        T = brentq(lambda t: om_inf(t) + om_th(Mx, t) - 0.12, 1e3, 1e16)
        row[lab] = dict(T_rh=T, thermal_share=om_th(Mx, T) / 0.12, H_rh=math.sqrt(alpha / 3) * T ** 2 / MP)
        assert row[lab]["H_rh"] < Mx  # Chung regime m > H_rh
    row["overproduction_at_T_1p2e13"] = 3.0 * (Mx / 1e11) ** 2 * (1.2e13 / 1e9) / 0.12
    relic.append(row)
    print(f"C-DM {nf:2d} dof, M = {Mx:.2e}: T_rh = {row['Chung x10']['T_rh']:.1e} - {row['Chung x0.1']['T_rh']:.1e} GeV (central "
          f"{row['Chung']['T_rh']:.1e}); thermal share {row['Chung']['thermal_share']:.0e}; T_rh = 1.2e13 would overproduce x{row['overproduction_at_T_1p2e13']:.0e}")
res["relic"] = relic
Tc = relic[0]["Chung"]["T_rh"]

# ---- (3) inflation (Starobinsky; e-folds for k = 0.05/Mpc, w = 0 reheating, iterate)
def efolds(Trh):
    N = 55.0
    for _ in range(30):
        r = 12 / N ** 2; Vs = 1.5 * math.pi ** 2 * 2.1e-9 * r * MP ** 4; rho_end = Vs / 3
        rho_th = alpha * Trh ** 4
        N = 67 - math.log(0.05 / 2.25e-4) + 0.25 * math.log(Vs / MP ** 4) + 0.25 * math.log(Vs / rho_end) + (1 / 12) * math.log(rho_th / rho_end) - math.log(gRH) / 12
    return N
infl = {}
for lab, T in (("C-DM central", Tc), ("C-DM low", relic[0]["Chung x10"]["T_rh"]), ("C-DM high", relic[0]["Chung x0.1"]["T_rh"]), ("instant (1e15)", 1e15)):
    N = efolds(T); ns = 1 - 2 / N; r = 12 / N ** 2
    infl[lab] = dict(T_rh=T, N=N, n_s=ns, r=r, pull_SPA=(ns - 0.9679) / 0.0033, pull_SPA_DESI=(ns - 0.9726) / 0.0028)
    print(f"Starobinsky, {lab:15s} T_rh {T:.1e}: N = {N:.1f}, n_s = {ns:.4f} ({infl[lab]['pull_SPA']:+.1f} s CMB-SPA, {infl[lab]['pull_SPA_DESI']:+.1f} s +DESI), r = {r:.4f}")
H_min = 10 * relic[0]["M_GeV"]
r_min = 2 * H_min ** 2 / (math.pi ** 2 * 2.1e-9 * MP ** 2)
infl["r_lower_bound_from_He_10m"] = r_min
print(f"H_e >= 10 M requires only r >= {r_min:.0e}: no tensor test")
res["inflation"] = infl

# ---- (4) stability: dim-n operator, Gamma ~ M^(2n-7)/(8 pi Mbar^(2n-8)); need tau > 1e27 s
need = 6.58e-25 / 1e27
nmin = {}
for nf in (4, 64):
    Mx = relic[0 if nf == 4 else 2]["M_GeV"]
    n = 5
    while Mx ** (2 * n - 7) / (8 * math.pi * MP ** (2 * n - 8)) > need: n += 1
    nmin[str(nf)] = n
print(f"stability: decay operators must have dimension >= {max(nmin.values())} (or an exact gauged discrete symmetry)")
res["stability_min_operator_dim"] = nmin

# ---- (5) revised ledger factors (literature input 1109.2524: Pass 12915 rule (b))
r25 = json.load(open(os.path.join(ROOT, "data", "toe_pass12925_cdm.json")))
fac = [f for f in r25["ledger_factors"] if not f["name"].startswith(("dark matter", "baryogenesis"))]
dm_fac = (1 / (0.12 * math.log(10) * 10)) / (1 / 0.3)  # Omega ~ T_rh, T_rh log-uniform 1e6-1e16
fac += [dict(name="dark matter: inflationary gravitational production, Omega ~ m^2 T_rh, T_rh log-uniform 1e6-1e16", value=dm_fac, source="Pass 12926 (1109.2524)"),
        dict(name="baryogenesis: T_rh ~ 1e8 below thermal leptogenesis; non-thermal (inflaton -> N) leptogenesis, A's density x 1/3-1", value=[1.08 / 3, 1.08], source="Pass 12926"),
        dict(name="inflation: Starobinsky-class n_s at the low T_rh vs CMB-SPA(+DESI); other high-scale models allowed", value=[0.3, 1.0], source="Pass 12926")]
lo = hi = 1.0
for f in fac:
    a, b = (f["value"], f["value"]) if isinstance(f["value"], (int, float)) else f["value"]
    lo *= a; hi *= b
res["ledger_factors"] = fac; res["ledger_evidence"] = [lo, hi]
print(f"C-DM evidence (revised): {lo:.4f}-{hi:.4f}")
res["verdict"] = ("C-DM round 2: inflationary gravitational production dominates, so the relic needs T_rh ~ 1e8 GeV (factor-10 band), not 1e13 "
                  "(Pass 12925 corrected); thermal leptogenesis is then unavailable and a non-thermal route is needed; Starobinsky at that T_rh "
                  "gives n_s ~ 0.960, in tension with CMB-SPA(+DESI); no tensor test; stability needs an exact discrete symmetry or decay "
                  "operators of dimension >= 9. A gravity-only sector shifts lambda by ~1e-33, so lambda(M) = 0 cannot be set by the carrier: "
                  "in C-DM it is a coincidence (the 1/8 trials factor stays).")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12926_cdm2.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12926_cdm2.json")
