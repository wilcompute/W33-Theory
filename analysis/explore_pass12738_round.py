"""Pass 12738 (Claude track): flux = Koide ratio, round five.
 (1) Flux action toy: V(Phi) = (kappa/2)(Phi - Q)^2 + V_F(Phi), V_F = -c sum_n |lambda_n(Phi)| (Dirac-sea energy of the ring, B^2 = 2).
     The fermion loop shifts the minimum by dPhi = -V_F'(Q)/kappa.  The residual needs dPhi = 3 x (delta* - 2/9) = -5.2e-7.  Report the kappa/c
     required and compare with natural sizes (1/alpha, 4 pi/alpha, k/(2 pi) for integer CS level).
 (2) DESI likelihood: Kibris & Elbers 2605.21456 (DESI DR2 BAO + CMB + DES-Dovekie, LCDM): m_eff = -0.075 +0.039 -0.053 eV (asymmetric
     Gaussian); w0waCDM approximated by a half-Gaussian with 95% at 0.163 eV (Elbers et al. 2503.14744).  chi^2 for the three neutrino rules.
 (3) The flux = Q rule on the pre-registered trios: fit (A, Q) with delta = Q/3 to the two lighter masses, predict the heaviest, pull.
 (4) Rival neutrino relations head-to-head (Alikhanov m1 = 0; Koide Q = 2/3; flux = Q): which observable separates which pair, and by how much.
 (5) Referee: prior sensitivity of the look-elsewhere numbers (ratio ranges 3-3000, 30-300, 10-1000, and uniform-in-log over a fixed window).
usage: py -3 analysis/explore_pass12738_round.py"""
import json, math, os, random
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93
alpha = 1 / 137.036


def lam(A, B, d):
    return [A * (1 + B * math.cos(d + 2 * math.pi * n / 3)) for n in range(3)]


def Q(ms):
    return sum(ms) / sum(math.sqrt(m) for m in ms) ** 2


def brannen(ms):
    ms = sorted(ms); r = [math.sqrt(m) for m in ms]; A = sum(r) / 3
    idx = {0: 2, 1: 0, 2: 1}
    c = sum((r[idx[n]] / A - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    return A, abs(c), math.atan2(c.imag, c.real)


# (1) flux action toy
def VF_sea(Phi):
    return -sum(abs(x) for x in lam(1.0, math.sqrt(2), Phi / 3))
def VF(Phi):  # Coleman-Weinberg form with masses m_n = lambda_n^2 (units A = 1, mu = 1): -sum m^4 (ln m^2 - 3/2)
    out = 0.0
    for x in lam(1.0, math.sqrt(2), Phi / 3):
        m = x * x
        out -= (m ** 4) * (math.log(m * m) - 1.5) if m > 0 else 0.0
    return out
sea_slope = (VF_sea(2 / 3 + 1e-6) - VF_sea(2 / 3 - 1e-6)) / 2e-6
h = 1e-6
dVF = (VF(2 / 3 + h) - VF(2 / 3 - h)) / (2 * h)
dPhi_needed = 3 * (0.222222047 - 2 / 9)
kappa_over_c = -dVF / dPhi_needed
natural = {"1/alpha": 1 / alpha, "4 pi/alpha": 4 * math.pi / alpha, "1/alpha^2": 1 / alpha ** 2, "(4 pi)^2/alpha": (4 * math.pi) ** 2 / alpha,
           "m_tau/m_e": mtau / me, "(m_tau/m_e)^2": (mtau / me) ** 2}
res["flux_action"] = dict(dirac_sea_slope=sea_slope, dirac_sea_note="sum |lambda| = 3A is flux-independent while all lambda > 0", dVF_dPhi_at_Q=dVF, dPhi_needed=dPhi_needed, kappa_over_c=kappa_over_c,
                          ratios={k: kappa_over_c / v for k, v in natural.items()},
                          sign_ok=(-dVF / kappa_over_c) * dPhi_needed > 0,
                          verdict="the needed stiffness is a free number; any of several natural sizes can be hit by choosing c, so the toy "
                                  "reproduces the residual only by tuning, not by prediction")
print(f"(1) V_F'(Q) = {dVF:+.4f}; residual needs dPhi = {dPhi_needed:+.2e} -> kappa/c = {kappa_over_c:.3e}; vs " +
      ", ".join(f"{k}: {v:.2f}" for k, v in res["flux_action"]["ratios"].items()))

# (2) DESI likelihood
def chi2_lcdm(S):
    mu, up, dn = -0.075, 0.039, 0.053
    s = up if S > mu else dn
    return ((S - mu) / s) ** 2
def chi2_w0wa(S):
    return (S / (0.163 / 1.96)) ** 2
rules = {"NO minimum (m1 = 0)": 0.05889, "Alikhanov (m1 = 0)": 0.05895, "Koide Q = 2/3": 0.05932, "flux = Q": 0.0705}
desi = {}
for k, S in rules.items():
    desi[k] = dict(sum=S, chi2_LCDM=chi2_lcdm(S), chi2_w0wa=chi2_w0wa(S))
base = desi["NO minimum (m1 = 0)"]
for k in desi:
    desi[k]["dchi2_LCDM_vs_NOmin"] = desi[k]["chi2_LCDM"] - base["chi2_LCDM"]
    desi[k]["dchi2_w0wa_vs_NOmin"] = desi[k]["chi2_w0wa"] - base["chi2_w0wa"]
res["desi"] = dict(rules=desi, source="Kibris & Elbers 2605.21456 (LCDM); w0wa half-Gaussian from Sigma < 0.163 eV (95%)")
for k, v in desi.items():
    print(f"(2) {k:22s}: sum {v['sum']*1e3:.1f} meV, LCDM chi2 {v['chi2_LCDM']:.1f} (d = {v['dchi2_LCDM_vs_NOmin']:+.2f}), "
          f"w0wa chi2 {v['chi2_w0wa']:.2f} (d = {v['dchi2_w0wa_vs_NOmin']:+.2f})")

# (3) flux = Q rule on the pre-registered trios
B = json.load(open(os.path.join(ROOT, "data", "blind_trios_pass12735.json")))
def tri_sorted(A, q):
    l = lam(A, math.sqrt(6 * q - 2), q / 3); return sorted(x * x for x in l)
def predict_heavy(m1, m2):
    target = math.log(m1 / m2); best = None
    qs = [1 / 3 + 1e-6 + i * (2 / 3 - 2e-6) / 20000 for i in range(20001)]
    vals = []
    for q in qs:
        s = tri_sorted(1, q)
        if s[0] <= 0 or s[1] <= 0:
            vals.append(None); continue
        vals.append(math.log(s[0] / s[1]) - target)
    roots = []
    for i in range(len(qs) - 1):
        if vals[i] is not None and vals[i + 1] is not None and vals[i] * vals[i + 1] < 0:
            lo, hi = qs[i], qs[i + 1]
            for _ in range(60):
                mid = (lo + hi) / 2; s = tri_sorted(1, mid); v = math.log(s[0] / s[1]) - target
                s_lo = tri_sorted(1, lo); vlo = math.log(s_lo[0] / s_lo[1]) - target
                if vlo * v <= 0: hi = mid
                else: lo = mid
            q = (lo + hi) / 2; s = tri_sorted(1, q); roots.append((q, m2 * s[2] / s[1]))
    return roots
blind = {}
for name, keys in B["trios"].items():
    ms = sorted((B["masses_MeV"][k][0], B["masses_MeV"][k][1]) for k in keys)
    rts = predict_heavy(ms[0][0], ms[1][0])
    if not rts:
        blind[name] = dict(roots=0); continue
    q, m3p = min(rts, key=lambda r: abs(r[1] - ms[2][0]))
    pull = (m3p - ms[2][0]) / ms[2][1]
    blind[name] = dict(roots=len(rts), Q=q, m3_pred=m3p, m3_obs=ms[2][0], rel=(m3p - ms[2][0]) / ms[2][0], pull=pull)
lep = predict_heavy(me, mmu)
res["flux_rule_trios"] = dict(rows=blind, leptons=[dict(Q=q, mtau=m) for q, m in lep],
                              hits_1sigma=sum(1 for v in blind.values() if v.get("roots") and abs(v["pull"]) < 1))
for k, v in blind.items():
    if v.get("roots"):
        print(f"(3) {k:62s} Q = {v['Q']:.4f}, heavy pred {v['m3_pred']:.2f} vs {v['m3_obs']:.2f} (rel {v['rel']:+.1e}, pull {v['pull']:+.1e})")
    else:
        print(f"(3) {k:62s} no solution")
print(f"(3) leptons: {[(round(q, 7), round(m, 3)) for q, m in lep]}; hadron/boson hits within 1 sigma: {res['flux_rule_trios']['hits_1sigma']}")

# (4) rival neutrino relations
riv = {"Alikhanov": dict(m1=0.0, sum=58.95, m_beta=8.92, mbb=(1.41, 3.83)), "Koide Q = 2/3": dict(m1=0.363, sum=59.32, m_beta=8.85, mbb=(1.25, 3.95)),
       "flux = Q": dict(m1=7.88, sum=70.5, m_beta=11.84, mbb=(0.71, 9.97))}
sep = {"Alikhanov vs Koide": dict(d_sum=0.37, d_mbeta=0.07, verdict="not separable by any planned experiment (m1 = 0 vs 0.36 meV)"),
       "Koide vs flux = Q": dict(d_sum=11.2, d_mbeta=3.0, verdict="cosmology: needs sigma(sum) ~ 3.7 meV for 3 sigma (beyond 2030s forecasts of "
                                 "~12-20 meV) -- but the LCDM likelihood already prefers Koide by the chi2 difference above"),
       "Alikhanov vs flux = Q": dict(d_sum=11.6, d_mbeta=2.9, verdict="as above; also a 0vbb signal at 5-10 meV would favour flux = Q (only it "
                                     "reaches above 4 meV)")}
res["rivals"] = dict(predictions=riv, separations=sep, common_killers="inverted ordering (JUNO), sum < 58.9 meV at high significance")
for k, v in sep.items():
    print(f"(4) {k}: d(sum) = {v['d_sum']} meV, d(m_beta) = {v['d_mbeta']} meV -> {v['verdict']}")

# (5) referee: prior sensitivity of the Q look-elsewhere
simple = sorted(set(float(Fraction(p, q)) for q in range(1, 11) for p in range(1, 2 * q + 1)))
def dist(x):
    return min(abs(x - s) for s in simple)
tol = 5.1e-6
pri = {}
random.seed(12738)
for lab, (lo, hi) in {"ratios 10-1000": (1, 3), "ratios 3-3000": (math.log10(3), math.log10(3000)), "ratios 30-300": (math.log10(30), math.log10(300)),
                      "ratios 100-10000": (2, 4)}.items():
    N = 200000; hit = 0
    for _ in range(N):
        l2 = random.uniform(lo, hi); l3 = l2 + random.uniform(lo, hi)
        if dist(Q((1.0, 10 ** l2, 10 ** l3))) <= tol:
            hit += 1
    pri[lab] = hit / N
res["prior_sensitivity"] = dict(p_local=pri, tol=tol)
print("(5) P(Q within 5.1e-6 of p/q) by prior: " + ", ".join(f"{k}: {v:.1e}" for k, v in pri.items()))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12738_round.json"), "w"), indent=1, default=float)
