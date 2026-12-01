r"""Pass 12772 round.
 (2) Is K/J a property of the code or of its check presentation?  In the vertex-code gauge theory s_i = total weight of the X checks that a
     single-site error violates.  Adding (weighted) redundant checks from the row space changes s_i but not the code.  For the SM code
     [[15,1,3]]_3 (checks = sign bits w1..w4, weights c = -w5): for every weight-3 phase logical with support {a, b, c}, is there a row-space
     vector r with r_a = 0 and r_b, r_c != 0 (it then automatically commutes with the logical)?  Weighting such a row by w raises s_b, s_c
     and not s_a.  Minimal w for K/J >= 16 per support; the census after adding the single best row; and the full-row-space presentation.
 (3) Muon decay bound on the purely leptonic flipped operator O_LNLe = (L-bar^j N) eps_jk (L-bar^k e) with a light N:
     eps_jk(L^j N)(L^k e) -> (nu-bar N)(e-bar_L mu_R) - (e-bar_L N)(nu-bar mu_R); Fierz of the first term to charge-retention order,
     (a_L b_R)(c_L d_R) = -1/2 (a_L d_R)(c_L b_R) - 1/8 (a_L s^{mn} d_R)(c_L s_{mn} b_R), gives g^S_LR = -3/2 kappa, |g^T_LR| = kappa/8 (in the
     same tensor normalisation, up to Fetscher's 1/sqrt2 convention), kappa = C v^2/(2 Lambda^2) / (normalisation 4G_F/sqrt2 = 2/v^2).
     TWIST final global fit (Bueno et al. 2011, 1112.3606): |g^S_LR| < 0.050; |g^T_LR| < 0.015 (PDG; 90 %).
 (5) Full three-coupling portal fit: copy classes kappa_a = lambda_1 - 5/6 lambda_78 (two copies), kappa_b = lambda_1 + 7/6 lambda_78 +
     lambda_x/4 (one copy); the d-tensor adds nothing (Pass 12771).  Floor shift f(kappa_GUT) from Pass 12769 (all copies sharing kappa);
     per-copy approximation shift = (2 f(kappa_a) + f(kappa_b))/3.  Profiling lambda_1 leaves Delta = kappa_b - kappa_a = 2 lambda_78 +
     lambda_x/4 as the only constrained direction: minimal floor shift vs Delta, and the FCC-hh 1- and 2-sigma (sigma_y' = 0.017) bands.
usage: py -3 analysis/explore_pass12772_round.py"""
import json, math, os, sys, itertools, io, contextlib
import numpy as np
from fractions import Fraction
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W = np.array(G["W15"]); p = 3; out = {}
# ---------------------------------------------------------------- (2) presentation dependence of K/J
k = 4; others = [0, 1, 2, 3]
G0 = ((1 - W[:, others].T) // 2); c = (-W[:, k]) % p; SX = (G0 * c) % p
rowspace = []
for coeffs in itertools.product(range(p), repeat=4):
    r = (np.array(coeffs) @ SX) % p
    if r.any():
        rowspace.append(r)
rowspace = np.unique(np.array(rowspace), axis=0)
LX = c % p


def KJ(s):
    a = sum(Fraction(1, x * x) for x in s); b = sum(Fraction(1, s[i] * s[j]) for i, j in itertools.combinations(range(3), 2))
    return 3 * a / b


sups = []
for supp in itertools.combinations(range(15), 3):
    sub = SX[:, supp]; found = False
    for vals in itertools.product(range(1, p), repeat=3):
        v = np.array(vals)
        if not (sub @ v % p).any() and int(LX[list(supp)] @ v) % p:
            found = True; break
    if found:
        sups.append(supp)
base_s = (SX != 0).sum(0)
rows_info = []; minw = {}
for supp in sups:
    s0 = [int(base_s[i]) for i in supp]
    best = None
    for lead in range(3):
        a = supp[lead]; bc = [x for x in supp if x != a]
        cand = [r for r in rowspace if r[a] == 0 and r[bc[0]] and r[bc[1]]]
        if not cand:
            continue
        for w in range(1, 200):
            s = [s0[lead], s0[[0, 1, 2].index(supp.index(bc[0]))] + w, s0[[0, 1, 2].index(supp.index(bc[1]))] + w]
            if KJ(s) >= 16:
                if best is None or w < best["w"]:
                    best = dict(w=w, light_leg=int(a), rows_available=len(cand), s=s)
                break
    rows_info.append(dict(support=list(map(int, supp)), s0=s0, KJ0=str(KJ(s0)), unbalance=best))
n_ok = sum(1 for r in rows_info if r["unbalance"])
ws = [r["unbalance"]["w"] for r in rows_info if r["unbalance"]]
full_s = (rowspace != 0).sum(0)
out["presentation"] = dict(rowspace_size=len(rowspace), supports=len(sups), unbalanceable=n_ok, min_extra_weight_for_KJ16=min(ws) if ws else None,
                           max_extra_weight_for_KJ16=max(ws) if ws else None, full_rowspace_s=sorted(set(full_s.tolist())),
                           full_rowspace_KJ="3 (all s equal)" if len(set(full_s.tolist())) == 1 else "unequal", examples=rows_info[:5])
print(f"(2) row space {len(rowspace)} nonzero checks; {len(sups)} weight-3 logical supports; {n_ok} admit an unbalancing redundant check; "
      f"extra check weight needed for K/J >= 16: {min(ws) if ws else None}..{max(ws) if ws else None}; full-row-space presentation s = {sorted(set(full_s.tolist()))}", flush=True)
# census after weighting the single best row for the most common class
best_row = None; best_frac = -1
for r in rowspace:
    for w in (6, 12, 24):
        s_all = base_s + w * (r != 0)
        kjs = [float(KJ([int(s_all[i]) for i in supp])) for supp in sups]
        frac = np.mean([x >= 16 for x in kjs])
        if frac > best_frac:
            best_frac, best_row = frac, dict(row=r.tolist(), w=w, frac_KJ_ge_16=float(frac), min_KJ=min(kjs), max_KJ=max(kjs))
out["presentation"]["best_single_row"] = best_row
print(f"(2) best single redundant row (weight up to 24): {best_row}", flush=True)
# ---------------------------------------------------------------- (3) muon decay
v = 246.22; gS_lim, gT_lim = 0.050, 0.015
# g^S_LR = -(3/2) * (C/Lambda^2) * (v^2/2) ;  g^T_LR = (1/8) * (C/Lambda^2) * (v^2/2) (tensor-normalisation caveat)
lam_S = v * math.sqrt(1.5 * 0.5 / gS_lim) / 1e3; lam_T = v * math.sqrt(0.125 * 0.5 / gT_lim) / 1e3
R71 = json.load(open(os.path.join(ROOT, "data", "explore_pass12771_round.json")))
lam_pion = R71["flipped_vs_data"]["reach_TeV_over_sqrt_c0"]["pion"]
ratio_LNLe = (8 / 3) / 6
out["muon_decay"] = dict(gS_LR=-1.5, gT_LR=0.125, limits=dict(gS_LR=gS_lim, gT_LR=gT_lim), reach_TeV_over_sqrt_C=dict(scalar=lam_S, tensor=lam_T),
                         flipped_ratio_C_LNLe_over_C_ledq=ratio_LNLe, implied_gS_LR_at_pion_limit=1.5 * ratio_LNLe * 0.5 * (v / (lam_pion * 1e3)) ** 2,
                         note="requires m_N < m_mu - m_e; for a heavy (seesaw) N the operator does not enter muon decay at tree level")
print(f"(3) muon decay: g^S_LR = -3/2 kappa, g^T_LR = 1/8 kappa; reach Lambda/sqrt(C) {lam_S:.2f} TeV (scalar), {lam_T:.2f} TeV (tensor) vs pion "
      f"{lam_pion:.0f} TeV on C_ledq; at the pion limit the flipped ratio implies |g^S_LR| ~ {out['muon_decay']['implied_gS_LR_at_pion_limit']:.1e}", flush=True)
# ---------------------------------------------------------------- (5) portal fit
R69 = json.load(open(os.path.join(ROOT, "data", "explore_pass12769_round.json")))
tab = R69["e6_portal"]["window"]["rows"]
kk = np.array([r["kappa_GUT"] for r in tab]); ff = np.array([r["shift"] for r in tab])
f = CubicSpline(kk, ff)
sig = 0.017
def total(ka, D):
    return (2 * f(ka) + f(ka + D)) / 3
Ds = np.round(np.arange(-0.12, 0.1201, 0.01), 3); prof = []
for D in Ds:
    lo, hi = max(kk[0], kk[0] - D), min(kk[-1], kk[-1] - D)
    r = minimize_scalar(lambda x: float(total(x, D)), bounds=(lo, hi), method="bounded")
    prof.append(dict(Delta=float(D), min_shift=float(r.fun), kappa_a=float(r.x), kappa_b=float(r.x + D)))
ms = np.array([x["min_shift"] for x in prof]); g = CubicSpline(Ds, ms)
def band(level):
    roots = [brentq(lambda d: g(d) - level, a, b) for a, b in zip(Ds[:-1], Ds[1:]) if (g(a) - level) * (g(b) - level) < 0]
    return roots
b1, b2 = band(sig), band(2 * sig)
fmin = float(min(ff)); kmin = float(kk[np.argmin(ff)])
out["portal_fit"] = dict(profile=prof, sigma=sig, band_1sigma=b1, band_2sigma=b2, single_kappa_min=dict(kappa=kmin, shift=fmin),
                         region="FCC-hh at the base band: 2 lambda_78 + lambda_x/4 in band_1sigma (1 sigma) / band_2sigma (2 sigma); lambda_1 free",
                         caveat="per-copy additivity of the floor shift is an approximation (the shift enters through sum_copies kappa_c^2 in beta_lambda_H); copy-resolved running would sharpen it")
print(f"(5) min floor shift vs Delta = 2 lambda_78 + lambda_x/4: " + ", ".join(f"{x['Delta']:+.2f}:{x['min_shift']:.4f}" for x in prof[::2])
      + f"; 1-sigma band {np.round(b1, 4).tolist()}, 2-sigma band {np.round(b2, 4).tolist()}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12772_round.json"), "w"), indent=1, default=str)
