"""Pass 12924 (Claude track): own one-loop derivation of the gravitational Higgs-mass shift behind conjecture C (Passes 12922-12923), and what
 heavy sector can carry it.
 (1) Einstein-frame Coleman-Weinberg potential of a heavy sector with field-dependent masses m_i^2 = M_i^2/Omega^2, Omega^2 = 1 + xi phi^2/Mbar^2,
     Jordan-frame cosmological constant tuned so V_E(0) = 0 (sympy, exact):
       prescription I  (renormalisation scale fixed in the Einstein frame):  delta m^2 = - xi STr M^4 / (32 pi^2 Mbar^2),
                         STr M^4 = sum_bosons n M^4 - sum_fermions n M^4  (Dirac fermion: + xi M^4/(8 pi^2 Mbar^2), half of 2504.17846 Eq. 5);
                         exactly linear in xi at O(phi^2) - no small-xi assumption needed.
       prescription II (scale tied to the Jordan frame / scale-invariant regularisation, Shaposhnikov et al.): delta m^2 = 0 identically.
     => C exists only in prescription I. A supersymmetric heavy sector has STr M^4 = 0: C needs a fermion-heavy, SUSY-broken sector and xi < 0.
 (2) Generation convention: delta m^2 (coefficient of h^2/2) = - m_h^2/2. With xi = -1/6 this reproduces Pass 12923's M^4 = 24 pi^2 Mbar^2 m_h^2 / N
     exactly, so the 12923 band (M_t 172.51-172.79) stands under prescription I.
 (3) PQ-assisted unification content (Passes 12603-12608): (3,1,-1/3) + 2 x (3,2,1/6) = 15 Dirac colour components at M_Q.
 (4) Gauge-loop check (Farina-Pappadopulo-Strumia 1303.7244 two-loop scaling) for those quarks.
 (5) Gravity-only dark matter (PIDM, Garny et al. 1511.03278, 1709.09688: T_rh ~ m_X in the heavy limit) as the heavy sector instead.
usage: py -3 analysis/toe_pass12924_derivation.py   (~1 min)"""
import json, math, os
import sympy as sp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}

# ---- (1) symbolic derivation
phi, xi, Mb, M, mu = sp.symbols("phi xi Mbar M mu", positive=True)
O2 = 1 + xi * phi ** 2 / Mb ** 2
out = {}
for pres, muE in (("I", mu), ("II", mu / sp.sqrt(O2))):
    for lab, n, s in (("Dirac fermion", 4, -1), ("real scalar", 1, 1)):
        m2 = M ** 2 / O2
        v = s * n * m2 ** 2 / (64 * sp.pi ** 2) * (sp.log(m2 / muE ** 2) - sp.Rational(3, 2))
        VE = v - v.subs(phi, 0) / O2 ** 2
        dm2 = sp.factor(sp.simplify(2 * sp.series(VE, phi, 0, 3).removeO().coeff(phi, 2)))
        out[f"{pres} {lab}"] = str(dm2)
        print(f"prescription {pres:2s} {lab:13s}: delta m^2 = {dm2}")
        if pres == "I":  # supertrace form check
            assert sp.simplify(dm2 - (-xi * (s * n * M ** 4) / (32 * sp.pi ** 2 * Mb ** 2))) == 0
        else:
            assert dm2 == 0
res["one_loop"] = out
res["supertrace_form"] = "prescription I: delta m^2 = - xi STr M^4/(32 pi^2 Mbar^2); prescription II: 0"

# ---- (2)-(3) numbers
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
MBAR, MH = 2.435e18, 125.20
def M_of(ndof_fermion):  # xi = -1/6, delta m^2 = -m_h^2/2: n M^4 = 96 pi^2 Mbar^2 m_h^2
    return (96 * math.pi ** 2 * MBAR ** 2 * MH ** 2 / ndof_fermion) ** 0.25
def mt_at(Mscale, a_s):
    return brentq(lambda m: math.log(mu0(m, a3=a_s)) - math.log(Mscale), 170.5, 175.0, xtol=1e-4)
assert abs(M_of(4) - ((4 * math.pi) ** 2 * MBAR ** 2 * MH ** 2 / (4 / 6)) ** 0.25) / M_of(4) < 1e-12  # = Pass 12923 N = 1
pq = {}
for lab, nd in (("15 Dirac quarks, radial PQ scalar decoupled", 60), ("15 Dirac quarks, radial scalar at M_Q", 59)):
    MQ = M_of(nd)
    r = dict(M_Q_GeV=MQ, Mt_0p1180=mt_at(MQ, 0.1180), Mt_0p1183=mt_at(MQ, 0.1183))
    r["y_Q_for_m_a_25_60_ueV"] = [math.sqrt(2) * MQ / (5.69e12 / 25), math.sqrt(2) * MQ / (5.69e12 / 60)]
    pq[lab] = r
    print(f"PQ unification, {lab}: M_Q = {MQ:.3e} GeV, M_t = {r['Mt_0p1180']:.3f} / {r['Mt_0p1183']:.3f}; "
          f"m_a 25-60 ueV needs y_Q = {r['y_Q_for_m_a_25_60_ueV'][0]:.2f}-{r['y_Q_for_m_a_25_60_ueV'][1]:.2f}")
res["pq_unification"] = pq

# ---- (4) gauge two-loop shift for the same quarks (order of magnitude): g^4 n M^2/(4 pi)^4, g2 ~ 0.53 at 1e10 GeV, n = 12 doublet components
MQ = pq["15 Dirac quarks, radial PQ scalar decoupled"]["M_Q_GeV"]
dm2_gauge = 0.53 ** 4 * 12 * MQ ** 2 / (4 * math.pi) ** 4
res["gauge_two_loop"] = dict(delta_m2_GeV2=dm2_gauge, ratio_to_mh2=dm2_gauge / MH ** 2)
print(f"two-loop gauge shift of the same quarks ~ {dm2_gauge:.1e} GeV^2 = {dm2_gauge / MH ** 2:.0e} m_h^2 -> C cannot use SM-charged heavy states")

# ---- (5) gravity-only (PIDM) heavy sector
pidm = []
for nd in (4, 8, 16):
    Mx = M_of(nd)
    pidm.append(dict(fermion_dof=nd, M_GeV=Mx, T_rh_needed_GeV=Mx, Mt_0p1180=mt_at(Mx, 0.1180), Mt_0p1183=mt_at(Mx, 0.1183)))
    print(f"PIDM: {nd:2d} fermion dof: M = {Mx:.2e} GeV, T_rh ~ M (Garny et al.), M_t = {pidm[-1]['Mt_0p1180']:.3f} / {pidm[-1]['Mt_0p1183']:.3f}")
res["pidm"] = pidm
res["verdict"] = ("Derivation: the gravitational shift is a supertrace, -xi STr M^4/(32 pi^2 Mbar^2), in prescription I and vanishes in prescription II, so "
                  "C is a statement about how gravity regularises the SM as much as about a heavy sector. Carrier: the axion's KSVZ/PQ-unification quarks "
                  "would give M_t 172.70-172.81 but shift m_h^2 ~1e12 times too much through gauge loops, so they cannot carry C; a gravity-only, "
                  "fermion-heavy dark sector at 5-7e10 GeV can (PIDM relic needs T_rh ~ M ~ mu0). In that reading C is decoupled from the axion "
                  "and predicts no m_a. lambda(M) = 0 still imposed.")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12924_derivation.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12924_derivation.json")
