"""Pass 12925 (Claude track): completion C-DM (Passes 12922-12924) made quantitative, plus the remaining checks.
 (1) Relic. Thermal gravitational production SM SM -> graviton -> XX, rate R = beta_{1/2} T^8/M_P^4 with beta_{1/2} = 11351 pi^3/20736000
     (Clery, Mambrini, Olive, Verner arXiv:2112.15214 Eq. 90; M_P reduced), instantaneous reheating: n/T^3 = beta sqrt3 T_rh^3/(3 sqrt(alpha) M_P^3),
     alpha = g pi^2/30; Omega h^2 = 1.6e8 (g0/g_RH) (n/T^3) m_X/GeV (their Eq. 41). Inflaton-condensate scattering is of the same order at
     m_X ~ 5e10 (their Eq. 78 ratio O(1) for m_phi ~ 3e13, rho_end ~ 1e64), so the needed T_rh carries a factor ~2 down-shift.
     CORRECTS Pass 12924 sec. 4: T_rh is ~1e13 GeV, not ~M ~ mu0 (Garny et al.'s T_rh ~ m_X is their heavy limit, misapplied there).
 (2) Ledger factors for C-DM under the ledger convention (toe_ledger.py, Passes 12733/12910-12912).
 (3) Other track's high-scale SUSY (superpartners >~ 1e13 GeV): size of its gravitational shift.
 (4) Higgs stability during the high-scale inflation C-DM needs, at the conformal coupling.
usage: py -3 analysis/toe_pass12925_cdm.py   (~1 min)"""
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP, MH = 2.435e18, 125.20
beta = 11351 * math.pi ** 3 / 20736000
gRH, g0 = 427 / 4, 43 / 11
alpha = gRH * math.pi ** 2 / 30


def omega_thermal(m, T):
    return 1.6e8 * (g0 / gRH) * beta * math.sqrt(3) * T ** 3 / (3 * math.sqrt(alpha) * MP ** 3) * m


def M_of(nf):  # conjecture C, xi = -1/6, delta m^2 = -m_h^2/2 (Pass 12924)
    return (96 * math.pi ** 2 * MP ** 2 * MH ** 2 / nf) ** 0.25


relic = []
for nf in (4, 8, 16, 64):
    M = M_of(nf)
    T = brentq(lambda t: omega_thermal(M, t) - 0.12, 1e8, 1e18)
    relic.append(dict(fermion_dof=nf, M_GeV=M, T_rh_thermal_only=T, T_rh_with_condensate_range=[T / 2 ** (1 / 3), T]))
    print(f"C-DM {nf:2d} fermion dof: M = {M:.2e} GeV, relic needs T_rh = {T:.2e} GeV (thermal only; ~{T / 2 ** (1 / 3):.1e} if the condensate doubles it)")
res["beta_half"] = beta
res["relic"] = relic
res["correction_12924"] = "T_rh ~ 1e13 GeV (not ~ mu0): 12924 sec. 4 applied Garny et al.'s heavy-limit T_rh ~ m_X outside its range"

# ---- (2) ledger factors. M_t: C-DM predicts M from N; prior log-uniform in N over [4, Nmax] dof -> uniform in log10 M over log10(Nmax/4)/4 decades
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
W = 15.0
def mt_at(Mscale, a_s):
    return brentq(lambda m: math.log(mu0(m, a3=a_s)) - math.log(Mscale), 170.5, 175.0, xtol=1e-4)
def gauss(x, m, s):
    return math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))
mt_fac = {}
for Nmax in (16, 64, 256):
    for a_s in (0.1180, 0.1183):
        lo, hi = mt_at(M_of(4), a_s), mt_at(M_of(Nmax), a_s)
        grid = [lo + (hi - lo) * (i + 0.5) / 200 for i in range(200)]
        for lab, (m, s) in {"toponium": (172.80, 0.26), "direct": (172.56, 0.31)}.items():
            mt_fac[f"Nmax {Nmax}, a_s {a_s}, {lab}"] = W * sum(gauss(x, m, s) for x in grid) / len(grid)
vals = list(mt_fac.values())
print(f"m_t factor W x <p_pred N(M_t)>: {min(vals):.1f}-{max(vals):.1f}")
# DM: Omega ~ T_rh^3, prior log-uniform T_rh over [1e9, 1e16] (7 decades) -> log Omega over 21 decades; density at 0.12 relative to 1/0.3
dm_fac = (1 / (0.12 * math.log(10) * 21)) / (1 / 0.3)
factors = [("m_t sharpness: W x <p_pred(M_t) x likelihood>, N log-uniform [4, 16-256] dof", (min(vals), max(vals)), "Pass 12925"),
           ("trials: xi = -1/6 among ~3-5 natural values (0, -1/6, loop-induced, O(1))", (1 / 5, 1 / 3), "Pass 12925"),
           ("prescription I (vs scale-invariant II, where C vanishes)", 0.5, "Pass 12924"),
           ("trials: coincidence M ~ mu0 (same as A's f_a ~ mu0)", 1 / 8, "Pass 12733 convention"),
           ("dark matter: PIDM relic, T_rh log-uniform 1e9-1e16", dm_fac, "Pass 12925"),
           ("baryogenesis density (thermal leptogenesis at T_rh ~ 1e13; A's factor)", 1.08, "Pass 12910 (A's value)")]
lo = hi = 1.0
for _, f, _ in factors:
    a, b = (f, f) if isinstance(f, (int, float)) else f
    lo *= a; hi *= b
res["ledger_factors"] = [dict(name=a, value=b, source=c) for a, b, c in factors]
res["ledger_evidence"] = [lo, hi]
print(f"C-DM evidence vs SM: {lo:.3f}-{hi:.3f}  (A 0.026-0.041, B' 0.013-0.048)")

# ---- (3) other track's high-scale SUSY: |delta m^2| ~ xi * n * m_S^4/(32 pi^2 M_P^2), n ~ 100 dof net splitting
for mS in (1e13, 1e14):
    d = (1 / 6) * 100 * mS ** 4 / (32 * math.pi ** 2 * MP ** 2)
    res[f"susy_grav_shift_mS_{mS:.0e}"] = dict(delta_m2=d, ratio_to_mh2=d / MH ** 2, ratio_to_direct_threshold=d / (mS ** 2 / (16 * math.pi ** 2)))
    print(f"other track m_S = {mS:.0e}: gravitational shift ~ {d / MH ** 2:.0e} m_h^2, but only {d / (mS ** 2 / (16 * math.pi ** 2)):.0e} of the "
          "ordinary one-loop SUSY threshold the Higgs mass is already tuned against -> no new constraint")

# ---- (4) Higgs stability during inflation
res["inflation_stability"] = ("conformal coupling is xi = +1/6 in the Herranen-Markkanen-Nurmi-Rajantie convention (V contains xi R h^2/2): above their "
                              "inflation bound xi >~ 0.1 (1407.3141) and below the xi >~ 1 post-inflation destabilisation (1506.04065); the 2015 paper "
                              "states that for xi > 1/6 the Higgs is effectively massive during inflation and is not displaced. C's xi lies in the "
                              "window that keeps the metastable vacuum safe through the high-scale inflation C-DM needs.")
res["verdict"] = (f"C-DM: gravity-only fermion dark sector at 5-7e10 GeV, relic for T_rh ~ 1e13 GeV (corrects 12924), conformal xi inside the "
                  f"inflation-stability window. Ledger evidence {lo:.3f}-{hi:.3f}, the same order as A and B'. Its strength is M_t sharpness and "
                  "it has no other near-term handle.")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12925_cdm.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12925_cdm.json")
