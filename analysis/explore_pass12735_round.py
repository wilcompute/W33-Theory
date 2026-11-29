"""Pass 12735 (Claude track): the lepton triangle, five follow-ups and more.
 (1)+(3) Sumino-type cancellation of the QED logarithm and its present limits: the non-universal pole term is -(3 alpha/2 pi) ln m_i; a family
     gauge boson with M_ii^2 proportional to m_i gives +(3 alpha_F c/4 pi) ln m_i, so the cancellation needs alpha_F c = 2 alpha (opposite sign:
     L and R in conjugate representations -> Delta N_family = 2, muonium-antimuonium).  Limits: MACS (G_MMbar < 3.0e-3 G_F), MACE goal
     (~1e-4 G_F), LEP e+e- -> e+e- contact (Lambda ~ 15 TeV at g^2 = 4 pi).  Hierarchy M_ee / M_tautau = sqrt(m_e/m_tau).
 (2) Pre-registered blind calibration (data/blind_trios_pass12735.json, committed before this script was run): 13 trios, Koide Q and Brannen
     delta, 1-sigma propagated tolerance, frozen simple set.  Observed hits vs expected chance hits.
 (4) Z3 / ternary reading: the triangle with B^2 = 2 has an exact zero mode at delta = pi/12 (total flux pi/4); compare the lepton flux 2/9
     (total 2/3) with Z3 (2 pi/3) and qutrit-T (2 pi/9) phases; linearised electron mass sqrt(m_e)/A ~ pi/12 - delta.
 (5) Neutrino Koide (NO, m1 = 0.363 meV): m_bb band over Majorana phases; reach of JUNO (ordering), LEGEND-1000, nEXO, Project 8, cosmology.
 (6) Rivero's inverse down-quark ratio at M_Z; (7) what m_tau precision decides Koide if the PDG central value stays put.
usage: py -3 analysis/explore_pass12735_round.py"""
import json, math, os, random
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
alpha = 1 / 137.036; GF = 1.1663787e-5
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93


def Q(ms, signs=(1, 1, 1)):
    return sum(ms) / sum(s * math.sqrt(m) for s, m in zip(signs, ms)) ** 2


def brannen(ms):
    ms = sorted(ms); r = [math.sqrt(m) for m in ms]; A = sum(r) / 3
    idx = {0: 2, 1: 0, 2: 1}
    c = sum((r[idx[n]] / A - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    return A, abs(c), math.atan2(c.imag, c.real)


# (1)+(3)
aF = 2 * alpha; g2 = 4 * math.pi * aF
def M_mm(Glim):  # G/sqrt2 = g^2 / (8 M^2)
    return math.sqrt(g2 * math.sqrt(2) / (8 * Glim))
lim = dict(MACS=M_mm(3.0e-3 * GF), MACE_goal=M_mm(1.0e-4 * GF), LEP_contact=15e3 * math.sqrt(aF))
ratio = math.sqrt(me / mtau)
res["sumino"] = dict(alpha_F_required=aF, condition="alpha_F c = 2 alpha with M_ii^2 proportional to m_i", limits_GeV=lim,
                     M_ee_over_M_tautau=ratio, M_tautau_min_if_M_ee_at_LEP_GeV=lim["LEP_contact"] / ratio,
                     note="leptonic data allow TeV-scale family bosons; Sumino's 1e2-1e3 TeV comes from quark-sector (K-Kbar) limits; "
                          "no link to mu0 ~ 1e10 GeV")
print(f"(1/3) Sumino cancellation needs alpha_F c = 2 alpha = {aF:.4f}; limits on the e-mu boson: MACS {lim['MACS']/1e3:.1f} TeV, MACE goal "
      f"{lim['MACE_goal']/1e3:.1f} TeV, LEP contact {lim['LEP_contact']/1e3:.1f} TeV; M_ee/M_tautau = {ratio:.4f} -> M_tautau >~ {lim['LEP_contact']/ratio/1e3:.0f} TeV")

# (2) blind calibration
B = json.load(open(os.path.join(ROOT, "data", "blind_trios_pass12735.json")))
simple = sorted(set([float(Fraction(p, q)) for q in range(1, 11) for p in range(1, 2 * q + 1)]))
phases = sorted(set([float(Fraction(p, q)) for q in range(1, 11) for p in range(0, 2 * q + 1)] +
                    [math.pi * float(Fraction(p, q)) for q in range(1, 13) for p in range(0, q + 1)]))


def cover(x, tol, S):  # chance a uniform value near x hits the set: local density of S times 2 tol
    near = [s for s in S if abs(s - x) < 0.1]
    return min(1.0, len(near) / 0.2 * 2 * tol)


rows = {}; expQ = expD = 0.0; hitQ = hitD = 0
for name, keys in B["trios"].items():
    ms = [B["masses_MeV"][k][0] for k in keys]; es = [B["masses_MeV"][k][1] for k in keys]
    q = Q(ms); _, _, d = brannen(ms)
    sq = math.sqrt(sum(((Q([m + (e if j == i else 0) for j, m in enumerate(ms)]) - q) / 1) ** 2 for i, e in enumerate(es)))
    sd = math.sqrt(sum((brannen([m + (e if j == i else 0) for j, m in enumerate(ms)])[2] - d) ** 2 for i, e in enumerate(es)))
    dq = min(abs(q - s) for s in simple); dd = min(abs(d - p) for p in phases)
    hq = dq <= sq; hd = dd <= sd
    eq = cover(q, sq, simple); ed = cover(d, sd, phases)
    expQ += eq; expD += ed; hitQ += hq; hitD += hd
    rows[name] = dict(Q=q, sigma_Q=sq, dist_Q=dq, hit_Q=hq, p_chance_Q=eq, delta=d, sigma_delta=sd, dist_delta=dd, hit_delta=hd, p_chance_delta=ed)
    print(f"(2) {name:58s} Q = {q:.6f} +- {sq:.1e} (to simple {dq:.1e}{' HIT' if hq else ''}); delta = {d:.5f} +- {sd:.1e} ({dd:.1e}{' HIT' if hd else ''})")
lepQ = dict(dist=abs(Q((me, mmu, mtau)) - 2 / 3), sigma=5.1e-6)
res["blind"] = dict(rows=rows, hits_Q=hitQ, expected_Q=expQ, hits_delta=hitD, expected_delta=expD, n=len(rows),
                    best_precision_trio=min(rows, key=lambda k: rows[k]["sigma_Q"]))
print(f"(2) blind: Q hits {hitQ} (chance expectation {expQ:.2f}); delta hits {hitD} (expectation {expD:.2f}) over {len(rows)} trios")

# (4) zero mode
A, Bv, dl = brannen((me, mmu, mtau))
lam = lambda dd, n: 1 + math.sqrt(2) * math.cos(dd + 2 * math.pi * n / 3)
zero = dict(delta_zero_mode=math.pi / 12, total_flux_zero=math.pi / 4, lepton_delta=dl, offset=math.pi / 12 - dl,
            sqrt_me_over_A=math.sqrt(me) / A, linearised_ratio=(math.pi / 12 - dl) / (math.sqrt(me) / A),
            ratios_at_zero_mode=dict(mtau_over_mmu=(lam(math.pi / 12, 0) / lam(math.pi / 12, 2)) ** 2), ratios_obs=dict(mtau_over_mmu=mtau / mmu),
            Z3_flux=2 * math.pi / 3, qutrit_T_phase=2 * math.pi / 9, lepton_total_flux=3 * dl,
            verdict="3 delta = 2/3 rad is neither a Z3 flux (2 pi/3) nor a qutrit-T phase (2 pi/9): it misses each by a factor pi; the natural special "
                    "point of the B^2 = 2 triangle is the zero mode at total flux pi/4, and the electron is the small detuning from it")
res["zero_mode"] = zero
print(f"(4) zero mode at delta = pi/12 = {math.pi/12:.5f}; leptons at {dl:.5f}; offset {math.pi/12 - dl:.5f} vs sqrt(m_e)/A = {math.sqrt(me)/A:.5f} "
      f"(ratio {zero['linearised_ratio']:.3f}); m_tau/m_mu at the zero mode {zero['ratios_at_zero_mode']['mtau_over_mmu']:.2f} vs {mtau/mmu:.2f}")

# (5) neutrino Koide vs experiments
m1, m2, m3 = 0.363e-3, 8.668e-3, 50.29e-3
s12, s13 = 0.307, 0.0220
c12, c13 = 1 - s12, 1 - s13
a1, a2, a3 = c12 * c13 * m1, s12 * c13 * m2, s13 * m3
vals = [abs(a1 + a2 * complex(math.cos(x), math.sin(x)) + a3 * complex(math.cos(y), math.sin(y))) for x in [i * math.pi / 60 for i in range(121)]
        for y in [j * math.pi / 60 for j in range(121)]]
mbb = (min(vals), max(vals))
exps = {"JUNO ordering (3 sigma ~2031-32)": "kills it if inverted ordering", "LEGEND-1000 (m_bb 9-21 meV)": "a signal kills it (prediction "
        f"{mbb[0]*1e3:.1f}-{mbb[1]*1e3:.1f} meV)", "nEXO (m_bb 4.7-20 meV)": "a signal kills it", "Project 8 (m_beta 40 meV goal)": "cannot reach 8.85 meV",
        "cosmology (DESI + CMB, sigma ~ 15-20 meV by ~2030)": "kills it if sum < 58.9 meV at high significance or sum > ~0.1 eV"}
res["neutrino_tests"] = dict(m=[m1, m2, m3], m_bb_range=mbb, experiments=exps)
print(f"(5) neutrino Koide m_bb = {mbb[0]*1e3:.2f}-{mbb[1]*1e3:.2f} meV (below LEGEND-1000 / nEXO); first possible killers: JUNO ordering, a 0vbb signal, cosmology")

# (6) Rivero inverse down-quark ratio at M_Z (Huang-Zhou)
dsb = (2.67, 53.16, 2839.0)
Kinv = sum(1 / m for m in dsb) / sum(1 / math.sqrt(m) for m in dsb) ** 2
res["rivero_inverse"] = dict(K_inv_MZ=Kinv, minus_2_3=Kinv - 2 / 3, note="dominated by m_d (10% error); not a precision relation")
print(f"(6) Rivero inverse (d,s,b) at M_Z = {Kinv:.4f} ({Kinv - 2/3:+.4f})")

# (7) tau-mass precision needed
off = mtau - 1776.969
need = {s: abs(off) / s for s in (0.09, 0.05, 0.02, 0.01, 0.005)}
res["tau_precision"] = dict(offset_MeV=off, pull_by_sigma=need)
print("(7) if the PDG central value holds: " + ", ".join(f"sigma {s*1e3:.0f} keV -> {p:.1f} sigma" for s, p in need.items()))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12735_round.json"), "w"), indent=1, default=float)
