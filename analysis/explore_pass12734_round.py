"""Pass 12734 (Claude track): a switch of direction.  Koide's charged-lepton relation read as a triangle with flux (the Z3 / ternary geometry),
tested against 2026 data with an explicit look-elsewhere calculation.
 (1) Precision test: Q = sum m / (sum sqrt m)^2 with PDG 2024 m_tau (1776.93 +- 0.09), Belle II 2023 (1777.09 +- 0.14), BESIII 2014 (1776.91 +- 0.17);
     Koide's m_tau prediction.
 (2) Triangle with flux: sqrt(m_n) = A (1 + B cos(delta + 2 pi n / 3)) are the eigenvalues of the circulant (Z3 hopping) matrix
     H = A 1 + (A B / 2)(e^{i delta} C + h.c.), C the cyclic shift; flux through the triangle = 3 delta.
     Q = (1 + B^2 / 2) / 3, so Q = 2/3 <=> B^2 = 2 <=> tr(onsite^2) = tr(hopping^2) ("equipartition on the triangle").  Fit delta; test Brannen's 2/9.
 (3) Look-elsewhere: probability that a random hierarchical triplet gives some simple formula value within the observed precision of a
     simple rational, times the number of formulas/triplets tried.
 (4) Radiative puzzle (Sumino): one-loop QED pole -> MS-bar conversion m(mu) = m_pole [1 - (alpha/pi)(1 + 3/2 ln(mu/m))] is non-universal
     (log m), so Q(running) differs from Q(pole) by ~1e-3, 100x the precision of Q(pole) = 2/3.
 (5) Neutrinos: Q = 2/3 with JUNO 2025 dm21 and NuFIT 6.1 dm31: solve for m1 (signed roots), sum, m_beta, delta_nu; compare DESI DR2 and
     Alikhanov 2601.18781.
 (6) Quark triplets and the lepton Koide scale vs m_p / 3 (coincidence check).
usage: py -3 analysis/explore_pass12734_round.py"""
import json, math, os, random
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
me, mmu = 0.51099895000, 105.6583755


def Q(ms, signs=(1, 1, 1)):
    return sum(ms) / sum(s * math.sqrt(m) for s, m in zip(signs, ms)) ** 2


def koide_tau():
    a, b = math.sqrt(me), math.sqrt(mmu)
    # solve 3 (me + mmu + x^2) = 2 (a + b + x)^2 for x = sqrt(m_tau) > 0
    A, B, C = 1.0, -4 * (a + b), 3 * (me + mmu) - 2 * (a + b) ** 2
    x = (-B + math.sqrt(B * B - 4 * A * C)) / 2
    return x * x


mtK = koide_tau()
rows = {}
for lab, mt, s in (("PDG 2024", 1776.93, 0.09), ("Belle II 2023", 1777.09, 0.14), ("BESIII 2014", 1776.91, 0.17)):
    q = Q((me, mmu, mt)); dq = (Q((me, mmu, mt + s)) - Q((me, mmu, mt - s))) / 2
    rows[lab] = dict(m_tau=mt, sigma=s, Q=q, Q_minus_2_3=q - 2 / 3, sigma_Q=abs(dq), pull=(q - 2 / 3) / abs(dq), m_tau_minus_koide=mt - mtK)
    print(f"(1) {lab:14s}: Q = {q:.8f}, Q - 2/3 = {q - 2/3:+.2e} +- {abs(dq):.1e} ({(q - 2/3)/abs(dq):+.2f} sigma); m_tau - Koide = {mt - mtK:+.3f} MeV")
print(f"(1) Koide prediction m_tau = {mtK:.4f} MeV")
res["precision"] = dict(rows=rows, m_tau_koide=mtK, future="BESIII aims at 0.05 MeV; STCF ~0.005 MeV (1e-5 of Koide's precision scale)")


def brannen(ms):
    r = [math.sqrt(m) for m in ms]  # order (e, mu, tau) -> n = 1, 2, 0 with tau at n = 0
    A = sum(r) / 3
    # sqrt m_n / A - 1 = B cos(delta + 2 pi n / 3); DFT on Z3
    n_of = {0: 2, 1: 0, 2: 1}  # n -> index in r: n=0 tau, n=1 e, n=2 mu
    c = sum((r[n_of[n]] / A - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    return A, abs(c), math.atan2(c.imag, c.real)


A, B, d = brannen((me, mmu, 1776.93))
_, _, dp = brannen((me, mmu, 1776.93 + 0.09)); _, _, dm = brannen((me, mmu, 1776.93 - 0.09))
sd = abs(dp - dm) / 2
res["triangle"] = dict(A_sqrtMeV=A, B=B, B2=B * B, delta=d, sigma_delta=sd, delta_minus_2_9=d - 2 / 9, pull_2_9=(d - 2 / 9) / sd, flux_3delta=3 * d,
                       scale_MeV=A * A, mp_over_3=938.27209 / 3, scale_ratio=A * A / (938.27209 / 3),
                       equipartition="tr(onsite^2) = 3 A^2, tr(hop^2) = (3/2) A^2 B^2: equal iff B^2 = 2 iff Q = 2/3")
# check the circulant really reproduces the masses
import cmath
lam = [A * (1 + B * math.cos(d + 2 * math.pi * n / 3)) for n in range(3)]
res["triangle"]["reconstructed_masses"] = sorted(l * l for l in lam)
print(f"(2) triangle: A^2 = {A*A:.3f} MeV, B^2 = {B*B:.7f}, delta = {d:.7f} +- {sd:.1e} rad; delta - 2/9 = {d - 2/9:+.2e} ({(d - 2/9)/sd:+.2f} sigma); "
      f"flux 3 delta = {3*d:.6f}; masses back: {[round(x, 4) for x in sorted(l*l for l in lam)]}")
print(f"(6) Koide scale A^2 = {A*A:.3f} MeV vs m_p/3 = {938.27209/3:.3f} MeV (ratio {A*A/(938.27209/3):.5f})")

# (3) look-elsewhere
simple = sorted({Fraction(p, q) for q in range(1, 11) for p in range(1, q + 1)})
simple_f = [float(x) for x in simple]


def dist_simple(x):
    return min(abs(x - s) for s in simple_f)


def formulas(ms):
    r = [math.sqrt(m) for m in ms]
    out = dict(Q_half=sum(r) / sum(m ** 0.25 for m in ms) ** 2, Q_1=sum(ms) / sum(r) ** 2, Q_2=sum(m * m for m in ms) / sum(ms) ** 2,
               Q_inv=sum(1 / m for m in ms) / sum(1 / x for x in r) ** 2)
    return out


obs = formulas((me, mmu, 1776.93)); tol = rows["PDG 2024"]["sigma_Q"]
random.seed(12734); N = 200000; hits = {k: 0 for k in obs}; anyhit = 0
for _ in range(N):
    l1 = 0.0; l2 = l1 + random.uniform(1, 3); l3 = l2 + random.uniform(1, 3)  # each ratio log-uniform in 10..1000
    f = formulas((10 ** l1, 10 ** l2, 10 ** l3)); h = False
    for k, v in f.items():
        if dist_simple(v) <= tol:
            hits[k] += 1; h = True
    anyhit += h
p_local = hits["Q_1"] / N; p_any = anyhit / N
trials = dict(formulas=4, triplets=5, extra_numbers=3)  # leptons + 4 quark triplets; Brannen delta, scale vs m_p, Alikhanov-type relation
n_tr = trials["triplets"] * (1 + trials["extra_numbers"] / 4)
p_global = 1 - (1 - p_any) ** n_tr


def zscore(p):
    lo, hi = 0.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if 0.5 * math.erfc(mid / math.sqrt(2)) > p: lo = mid
        else: hi = mid
    return mid


res["look_elsewhere"] = dict(tolerance=tol, simple_rationals=len(simple), p_local_Q1=p_local, p_any_formula=p_any, trials=trials, n_effective=n_tr,
                             p_global=p_global, z_local=zscore(max(p_local, 1e-9)), z_global=zscore(p_global), obs_formulas=obs)
print(f"(3) look-elsewhere: P(Q within {tol:.1e} of a p/q, q<=10) = {p_local:.2e} (z = {zscore(max(p_local,1e-9)):.2f}); any of 4 formulas {p_any:.2e}; "
      f"x {n_tr:.1f} effective trials -> p = {p_global:.3f} (z = {zscore(p_global):.2f})")

# (4) radiative puzzle
alpha = 1 / 137.036; MZ = 91.1876e3
ms_pole = (me, mmu, 1776.93)


def msbar(mu, a=alpha):
    return tuple(m * (1 - (a / math.pi) * (1 + 1.5 * math.log(mu / m))) for m in ms_pole)


rad = {}
for mu in (1776.93, MZ, 1e6):
    q = Q(msbar(mu)); rad[f"{mu:.4g}"] = dict(Q=q, dQ=q - Q(ms_pole))
q_mz = rad[f"{MZ:.4g}"]["Q"]
a_mz = 1 / 128.95
q_mz2 = Q(msbar(MZ, a_mz))
res["radiative"] = dict(rows=rad, Q_pole=Q(ms_pole), Q_msbar_MZ_alpha0=q_mz, Q_msbar_MZ_alphaMZ=q_mz2,
                        ratio_to_precision=abs(q_mz - Q(ms_pole)) / tol,
                        note="one-loop QED: the non-universal 3 alpha/(2 pi) ln m term shifts Q by the same amount at every mu (mu-independence of the "
                             "log m piece), so Q(running) != 2/3 at any scale while Q(pole) = 2/3 to 1e-5: either coincidence or Sumino-type cancellation "
                             "(U(3) family gauge bosons, 1e2-1e3 TeV)")
print(f"(4) Q(pole) = {Q(ms_pole):.7f}; Q(MS-bar, one-loop QED) at m_tau, M_Z, 1 TeV: " +
      ", ".join(f"{v['Q']:.6f}" for v in rad.values()) + f"  (shift {q_mz - Q(ms_pole):+.1e} = {abs(q_mz - Q(ms_pole))/tol:.0f} x the pole precision)")

# (5) neutrinos
dm21, s21 = 7.50e-5, 0.12e-5; dm31, s31 = 2.529e-3, 0.021e-3; dm32_IO = 2.50e-3
s12, s13 = 0.307, 0.0220
nu = {}


def solve(order, signs, d21=dm21, d31=dm31):
    def masses(ml):
        if order == "NO":
            return (ml, math.sqrt(ml ** 2 + d21), math.sqrt(ml ** 2 + d31))
        m3 = ml; m2 = math.sqrt(ml ** 2 + dm32_IO); m1 = math.sqrt(m2 ** 2 - d21)
        return (m1, m2, m3)
    f = lambda ml: Q(masses(ml), signs) - 2 / 3
    grid = [10 ** (-6 + 5 * i / 4000) for i in range(4001)]
    for a, b in zip(grid, grid[1:]):
        if f(a) * f(b) < 0:
            for _ in range(100):
                c = (a + b) / 2
                if f(a) * f(c) <= 0: b = c
                else: a = c
            return masses((a + b) / 2)
    return None


for order in ("NO", "IO"):
    for signs in ((1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)):
        ms = solve(order, signs)
        if ms is None:
            continue
        mb = math.sqrt((1 - s13) * (1 - s12) * ms[0] ** 2 + (1 - s13) * s12 * ms[1] ** 2 + s13 * ms[2] ** 2)
        key = f"{order} {''.join('+' if s > 0 else '-' for s in signs)}"
        # error on the sum from dm31 / dm21
        hi = solve(order, signs, dm21 + s21, dm31 + s31); lo = solve(order, signs, dm21 - s21, dm31 - s31)
        err = abs(sum(hi) - sum(lo)) / 2 if hi and lo else None
        nu[key] = dict(m=ms, sum=sum(ms), sum_err=err, m_beta=mb)
        print(f"(5) neutrino Koide {key}: m = ({ms[0]*1e3:.3f}, {ms[1]*1e3:.3f}, {ms[2]*1e3:.3f}) meV, sum = {sum(ms)*1e3:.2f} meV, m_beta = {mb*1e3:.2f} meV")
if "NO -++" in nu:
    m = nu["NO -++"]["m"]; r = [-math.sqrt(m[0]), math.sqrt(m[1]), math.sqrt(m[2])]
    Aν = sum(r) / 3
    c = sum((r[[2, 0, 1][n]] / Aν - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    dnu = math.atan2(c.imag, c.real)
    nu["delta_nu"] = dnu; nu["delta_nu_minus_delta_l"] = dnu - d; nu["pi_over_12"] = math.pi / 12
    print(f"(5) delta_nu = {dnu:.5f}, delta_nu - delta_l = {dnu - d:+.5f} (Brannen's pi/12 = {math.pi/12:.5f})")
nu["limits"] = dict(DESI_DR2_LCDM_bayes=0.064, Elbers_FC=0.053, Chebat_freq=0.285, w0wa=0.163, oscillation_min_NO=math.sqrt(dm21) + math.sqrt(dm31))
nu["Alikhanov_2601_18781"] = dict(sum=0.05895, m2=0.00866, m3=0.05029, m1=0)
res["neutrinos"] = nu

# (6) quark triplets (scheme-dependent; reported, not used)
qm = dict(u=2.16, d=4.70, s=93.5, c=1273.0, b=4183.0, t_pole=172800.0, t_msbar=162690.0)
quark = {}
for trip in (("u", "d", "s"), ("d", "s", "b"), ("s", "c", "b"), ("c", "b", "t_pole"), ("c", "b", "t_msbar"), ("u", "c", "t_pole"), ("d", "s", "b")):
    quark["".join(t[0] for t in trip) + ("(pole t)" if "t_pole" in trip else "(MSbar t)" if "t_msbar" in trip else "")] = Q([qm[t] for t in trip])
res["quarks"] = quark
print("(6) quark triplets Q: " + ", ".join(f"{k} {v:.4f}" for k, v in quark.items()))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12734_round.json"), "w"), indent=1, default=float)

# (7) joint test: B^2 = 2 and delta = 2/9 together fix both mass ratios; predict m_e and m_tau from m_mu alone
def tri_masses(A, B, dl):
    lam = [A * (1 + B * math.cos(dl + 2 * math.pi * n / 3)) for n in range(3)]
    return lam[1] ** 2, lam[2] ** 2, lam[0] ** 2  # (e, mu, tau)


u = tri_masses(1.0, math.sqrt(2), 2 / 9)
Afit = math.sqrt(mmu / u[1])
pe, pm, pt = tri_masses(Afit, math.sqrt(2), 2 / 9)
# sensitivity of predicted m_e to delta (to express the miss in units of the delta uncertainty from m_tau)
pe2 = tri_masses(math.sqrt(mmu / tri_masses(1.0, math.sqrt(2), 2 / 9 + 1e-6)[1]), math.sqrt(2), 2 / 9 + 1e-6)[0]
dme_ddelta = (pe2 - pe) / 1e-6
joint = dict(pred_me=pe, pred_mtau=pt, me_rel_miss=(pe - me) / me, mtau_miss=pt - 1776.93, mtau_pull=(pt - 1776.93) / 0.09,
             me_miss_in_delta_units=(pe - me) / dme_ddelta / sd)
print(f"(7) B^2 = 2 & delta = 2/9 & m_mu -> m_e = {pe:.6f} MeV (obs {me:.6f}; rel miss {(pe-me)/me:+.2e}), m_tau = {pt:.3f} MeV (obs 1776.93 +- 0.09, pull {(pt-1776.93)/0.09:+.2f})")

# joint look-elsewhere: Q near simple rational AND delta near a simple rational or simple rational x pi
tol_d = sd
phases = sorted(set([float(Fraction(p, q)) for q in range(1, 11) for p in range(0, 2 * q + 1)] +
                    [math.pi * float(Fraction(p, q)) for q in range(1, 13) for p in range(0, q + 1)]))
random.seed(7); N2 = 400000; hitQ = hitD = hitJ = hitRel = 0
for _ in range(N2):
    l2 = random.uniform(1, 3); l3 = l2 + random.uniform(1, 3)
    ms = (1.0, 10 ** l2, 10 ** l3)
    q = Q(ms); a_, b_, d_ = brannen(ms)
    hq = dist_simple(q) <= tol; hd = min(abs(d_ - p) for p in phases) <= tol_d
    hitQ += hq; hitD += hd; hitJ += hq and hd
    hitRel += hq and abs(3 * d_ - q) <= 3 * tol_d  # the specific pattern flux = Q
pD = hitD / N2
p_joint_est = (hitQ / N2) * pD
p_rel_est = (hitQ / N2) * (sum(1 for _ in [0]) * 0 + (6 * tol_d) / 1.0)  # flux within 3 sigma_delta*... of Q: width 6 tol_d over an O(1) range
pj_global = 1 - (1 - p_joint_est * 4) ** n_tr  # 4 formulas for Q, same trial count
res["joint"] = dict(**joint, p_Q=hitQ / N2, p_delta=pD, p_joint_MC_hits=hitJ, N=N2, p_joint_est=p_joint_est, p_joint_global=pj_global,
                    z_joint_global=zscore(pj_global), n_phases=len(phases), p_flux_equals_Q_est=p_rel_est,
                    caveat="delta's 2/9 was found a posteriori (Brannen 2006) among phases measured in radians; the trial factor for 'what counts as "
                           "simple' is the dominant uncertainty")
print(f"(7) look-elsewhere: P(delta within {tol_d:.1e} of one of {len(phases)} simple phases) = {pD:.2e}; joint ~ {p_joint_est:.1e} (MC hits {hitJ}/{N2}); "
      f"global ~ {pj_global:.1e} (z = {zscore(pj_global):.2f})")

# (8) neutrino delta uncertainty and Brannen pi/12
dn = []
for d21 in (dm21 - s21, dm21 + s21):
    for d31 in (dm31 - s31, dm31 + s31):
        mm = solve("NO", (-1, 1, 1), d21, d31); r = [-math.sqrt(mm[0]), math.sqrt(mm[1]), math.sqrt(mm[2])]; Av = sum(r) / 3
        c = sum((r[[2, 0, 1][n]] / Av - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
        dn.append(math.atan2(c.imag, c.real))
res["neutrinos"]["delta_nu_range"] = [min(dn), max(dn)]
print(f"(8) delta_nu over dm^2 1-sigma box: {min(dn):.4f}..{max(dn):.4f}; delta_l + pi/12 = {d + math.pi/12:.4f}")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12734_round.json"), "w"), indent=1, default=float)

# (9) the two rules cannot both be exact: each predicts m_tau from (m_e, m_mu)
def delta_of(mt):
    return brannen((me, mmu, mt))[2]


lo_, hi_ = 1776.0, 1778.0
for _ in range(100):
    mid = (lo_ + hi_) / 2
    if (delta_of(lo_) - 2 / 9) * (delta_of(mid) - 2 / 9) <= 0: hi_ = mid
    else: lo_ = mid
mt_delta = (lo_ + hi_) / 2
res["two_rules"] = dict(m_tau_from_Q=mtK, m_tau_from_delta=mt_delta, split_MeV=mtK - mt_delta,
                        verdict="Q = 2/3 and delta = 2/9 cannot both be exact (m_e, m_mu known to <1e-8); they predict m_tau "
                                f"{mtK:.3f} vs {mt_delta:.3f} MeV; a <=20 keV m_tau measurement (BESIII 50 keV goal, STCF ~5 keV) separates them")
print(f"(9) m_tau from Q = 2/3: {mtK:.4f}; from delta = 2/9: {mt_delta:.4f} MeV (split {mtK - mt_delta:.3f} MeV)")

# Brannen neutrino phase delta_l + pi/12 -> m1
target = d + math.pi / 12
def dnu_of(m1):
    m2 = math.sqrt(m1 ** 2 + dm21); m3 = math.sqrt(m1 ** 2 + dm31)
    r = [-math.sqrt(m1), math.sqrt(m2), math.sqrt(m3)]; Av = sum(r) / 3
    c = sum((r[[2, 0, 1][n]] / Av - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    return math.atan2(c.imag, c.real), (6 * (abs(c) ** 2) / 4 + 2) / 6 * 0 + Q((m1, m2, m3), (-1, 1, 1))
print("(9) Brannen phase scan: " + ", ".join(f"m1={m1*1e3:.2f} meV: delta={dnu_of(m1)[0]:.4f}, Q={dnu_of(m1)[1]:.4f}" for m1 in (0.0002, 0.000363, 0.0006, 0.001)))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12734_round.json"), "w"), indent=1, default=float)

# (10) every sector as a triangle with flux (running masses at M_Z, Huang-Zhou 2009.04851 central values)
mz = dict(lep=(0.48307, 101.766, 1728.56), up=(1.23, 620.0, 168260.0), down=(2.67, 53.16, 2839.0))
sect = {}
for k, ms in mz.items():
    A_, B_, d_ = brannen(ms)
    sect[k] = dict(B2=B_ * B_, Q=(1 + B_ * B_ / 2) / 3, delta=d_, three_delta=3 * d_)
mnu = res["neutrinos"]["NO -++"]["m"]
r = [-math.sqrt(mnu[0]), math.sqrt(mnu[1]), math.sqrt(mnu[2])]; Av = sum(r) / 3
c = sum((r[[2, 0, 1][n]] / Av - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
sect["nu (Koide NO)"] = dict(B2=abs(c) ** 2, Q=(1 + abs(c) ** 2 / 2) / 3, delta=math.atan2(c.imag, c.real), three_delta=3 * math.atan2(c.imag, c.real))
pl = brannen((me, mmu, 1776.93)); sect["lep (pole)"] = dict(B2=pl[1] ** 2, Q=(1 + pl[1] ** 2 / 2) / 3, delta=pl[2], three_delta=3 * pl[2])
res["sectors"] = sect
for k, v in sect.items():
    print(f"(10) {k:14s}: B^2 = {v['B2']:.4f}, Q = {v['Q']:.4f}, delta = {v['delta']:.4f}, 3 delta = {v['three_delta']:.4f}")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12734_round.json"), "w"), indent=1, default=float)
