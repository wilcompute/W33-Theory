r"""Pass 12803: (1) a rigorous gap for the SO(m)-vector ferromagnet (the rank-n SU(2) link) and its value on the W33 27-point subgraph;
(3) the threshold corrections that would close the percent-level residuals of the rank-27 prediction.
(1) H = -J sum_e L_i.L_j with L_i.L_j = P_e - K_e on V (x) V (P swap, K = |delta><delta|, ||K|| = m).
  * Ground space (all n, m): each edge term P - K has eigenvalues 1 (sym-traceless), -1 (antisym), 1-m (trace); H >= -J|E| with equality iff
    every edge is symmetric traceless, i.e. (connected graph) the rank-n harmonic irrep.
  * H + J|E| = A + B, A = J sum (1 - P_e) (interchange process; gap J lambda2 on Sym^perp by Caputo-Liggett-Richthammer), B = J sum K_e >= 0.
  * On Sym (-) harmonic: P_sym B P_sym = J|E| P_sym K_12 P_sym, and sum_{i<j} K_ij = j(2n-2j+m-2) on the trace-j component, so
    b = J|E| (2n+m-4)/C(n,2)  (minimum at j = 1).
  * Mixing: for psi = phi + chi (phi in Sym (-) G, chi in Sym^perp), ||B^1/2 psi|| >= sqrt(b)||phi|| - sqrt(beta)||chi|| with beta = J m |E|, so
    Delta >= a b beta / ((a + beta)(b + beta)),  a = J lambda2.   (rigorous; not sharp -- numerics give Delta = J lambda2 exactly)
(3) Residuals of the rank-27 prediction: SM two-loop values at mu_* versus the link value 44.71 give the required threshold shifts
    delta_i = 1/alpha_i^SM(mu_*) - 44.71, compared with one-loop shifts (b_i^H/2pi) ln(mu_*/M) of simple heavy multiplets.
usage: py -3 analysis/explore_pass12803_gap_thresholds.py"""
import json, os
import numpy as np
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def bound(lam2, nE, n, m, J=1.0):
    a = J * lam2; b = J * nE * (2 * n + m - 4) / comb(n, 2); beta = J * m * nE
    return dict(a=a, b=b, beta=beta, gap_lower_bound=a * b * beta / ((a + beta) * (b + beta)), conjectured_exact=a)
so5 = json.load(open(os.path.join(ROOT, "data", "explore_pass12802_so5_rotor.json")))
checks = []
for r in so5["so5_ferromagnet"]:
    n = r["n"]; nE = {"path": n - 1, "cycle": n if n > 2 else 1, "complete": comb(n, 2)}[r["graph"]]
    bd = bound(r["laplacian_gap"], nE, n, 5)
    checks.append(dict(n=n, graph=r["graph"], exact_gap=r["gap"], lower_bound=bd["gap_lower_bound"], bound_holds=bool(bd["gap_lower_bound"] <= r["gap"] + 1e-12)))
w33 = bound(6.0, 27 * 8 // 2, 27, 5)
# (3) thresholds
tl = json.load(open(os.path.join(ROOT, "data", "explore_pass12802_twoloop.json")))
m2 = tl["mu_star"]["2loop"]; link = tl["rank27_value"]
d2, d3 = m2["inv_a2"] - link, m2["inv_a3"] - link
mult = {"real SU(2) triplet scalar": (0.0, 1 / 3, 0.0), "colour-octet real scalar": (0.0, 0.0, 1 / 2), "vectorlike quark doublet (Dirac)": (2 / 15, 2.0, 4 / 3),
        "vectorlike lepton doublet (Dirac)": (2 / 5, 2 / 3, 0.0)}
# one-loop coefficients b_i = (2/3) T(R) per Weyl fermion (x2 for Dirac), (1/6) T(R) per real scalar; GUT-normalised b1; only b2, b3 are used
need = {}
for nm, (b1, b2, b3) in mult.items():
    need[nm] = dict(b2=b2, b3=b3, ln_mu_over_M_for_d2=(2 * np.pi * d2 / b2 if b2 else None), ln_mu_over_M_for_d3=(2 * np.pi * d3 / b3 if b3 else None))
out = dict(small_graph_checks=checks, w33_27=w33, thresholds=dict(link_value=link, inv_a2_SM=m2["inv_a2"], inv_a3_SM=m2["inv_a3"], delta2=d2, delta3=d3,
           relative=dict(delta2=d2 / link, delta3=d3 / link), illustrative_multiplets=need))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12803_gap_thresholds.json"), "w"), indent=1)
print("bound <= exact on all small graphs:", all(c["bound_holds"] for c in checks), [round(c["lower_bound"], 4) for c in checks])
print("W33 27-point rank-27 link: a %.1f b %.2f beta %.0f  rigorous gap >= %.3f J  (conjectured exact %.1f J)" % (w33["a"], w33["b"], w33["beta"], w33["gap_lower_bound"], w33["conjectured_exact"]))
print("thresholds needed at mu_*: delta(1/alpha_2) = %.3f (%.1f%%), delta(1/alpha_3) = %.3f (%.1f%%)" % (d2, 100 * d2 / link, d3, 100 * d3 / link))
for k, v in need.items(): print("  ", k, {kk: (round(vv, 2) if isinstance(vv, float) else vv) for kk, vv in v.items()})
# E6-native closure: the 27's exotic states D + Dbar (colour triplet, SU(2) singlet; Dirac: b3 = 2/3, b2 = 0) and H + Hbar (lepton-doublet-like; Dirac: b2 = 2/3)
xD = 2 * np.pi * d3 / (2 / 3); yH = 2 * np.pi * d2 / (2 / 3); mu = 10 ** m2["log10_mu_star"]
e6 = dict(ln_mu_over_MD=xD, MD_GeV=float(mu * np.exp(-xD)), ln_mu_over_MH=yH, MH_GeV=float(mu * np.exp(-yH)))
out["thresholds"]["E6_27_exotics_closure"] = e6
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12803_gap_thresholds.json"), "w"), indent=1)
print("E6 27 exotics closing both residuals: M_D = %.2e GeV (mu*/%.0f), M_H = %.2e GeV (mu*/%.0f)" % (e6["MD_GeV"], np.exp(xD), e6["MH_GeV"], np.exp(yH)))
