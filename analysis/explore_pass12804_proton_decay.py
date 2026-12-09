r"""Pass 12804: proton lifetime from the E6/SU(3)^3 coset vectors at M_V (the threshold spectrum that closes the W33-link residuals).
Gauge-mediated p -> e+ pi0 (standard dimension-six estimate, e.g. Nath & Fileviez Perez, Phys. Rep. 441 (2007)):
  Gamma = m_p / (32 pi f_pi^2) * |alpha_H|^2 * A_R^2 * (1 + D + F)^2 * (g^4 / M_V^4) * [1 + (1 + |V_ud|^2)^2]
with g^2 = 4 pi alpha_G (alpha_G^{-1} ~ 45 at mu_*), alpha_H = -0.0112 GeV^3 (lattice), f_pi = 0.130 GeV, D + F = 1.267, A_R = 2.5 (long+short
distance), |V_ud| = 0.974.  Order-of-magnitude estimate (the E6 flavour structure of the coset couplings is not specified here).
Comparison: Super-Kamiokande tau(p -> e+ pi0) > 2.4e34 yr; Hyper-Kamiokande 3 sigma discovery reach ~1e35 yr (20 yr).
usage: py -3 analysis/explore_pass12804_proton_decay.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
th = json.load(open(os.path.join(ROOT, "data", "explore_pass12804_e6_thresholds.json")))
sc = [r for r in json.load(open(os.path.join(ROOT, "data", "explore_pass12806_selfconsistent_thresholds.json")))["rows"] if r["r"] == 1.0][0]
MV = sc["MV_over_mu"] * 10 ** sc["log10_mu_star"]; inv_aG = 0.5 * (th["links"]["inv_a2"] + th["links"]["inv_a3"])   # self-consistent (r = 1) heavy-vector mass
mp, fpi, aH, DF, AR, Vud = 0.938272, 0.130, 0.0112, 1.267, 2.5, 0.974
g2 = 4 * np.pi / inv_aG
def tau_years(M, AR=AR, aH=aH):
    G = mp / (32 * np.pi * fpi ** 2) * aH ** 2 * AR ** 2 * DF ** 2 * g2 ** 2 / M ** 4 * (1 + (1 + Vud ** 2) ** 2)
    return 6.582e-25 / G / 3.156e7
t = tau_years(MV)
band = [tau_years(MV * f, AR=a) for f in (0.5, 2.0) for a in (1.5, 3.5)]
out = dict(MV_GeV=MV, inv_alphaG=inv_aG, tau_years=t, tau_band_years=[min(band), max(band)], superK_bound=2.4e34, hyperK_reach=1e35)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12804_proton_decay.json"), "w"), indent=1)
print("M_V = %.3e GeV, alpha_G^-1 = %.2f:  tau(p -> e+ pi0) ~ %.2e yr  (band %.1e - %.1e for M_V x[0.5,2], A_R 1.5-3.5)" % (MV, inv_aG, t, min(band), max(band)))
print("Super-K bound 2.4e34 yr; Hyper-K reach ~1e35 yr")
