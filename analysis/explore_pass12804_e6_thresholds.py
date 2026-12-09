r"""Pass 12804 (2): an E6-type threshold spectrum that closes the residuals of the W33 gauge links (40/27/26).
Baseline: two-loop SM couplings at mu_* (fixed by alpha_Y): 1/alpha_2 = 45.62, 1/alpha_3 = 44.98; links: 1/alpha_2 = 44.71 (rank 27 SO(5)),
1/alpha_3 = 45.31 (rank 26 Lambda^3).  Heavy states with mass M < mu_* modify the running between M and mu_*:
    1/alpha_i(mu_*) = 1/alpha_i^SM(mu_*) - (Delta b_i / 2 pi) ln(mu_*/M).
Multiplets (one loop; massive complex vector in R+Rbar with eaten Goldstone: Delta b = -7 T(R); Dirac fermion: (4/3) T(R)):
  * V: the E6/SU(3)^3 coset vectors (3,3,3)+c.c. -> SM: nine colour triplets and nine SU(2) doublets:  Delta b_2 = Delta b_3 = -7 * 4.5 = -31.5
  * H: three generations of the 27's lepton-doublet-like Dirac pairs H + Hbar:  Delta b_2 = 3 * 2/3 = 2, Delta b_3 = 0
Two equations (alpha_2, alpha_3) fix M_V and M_H.  Hypercharge thresholds (which shift mu_* slightly) are neglected: stated limitation.
usage: py -3 analysis/explore_pass12804_e6_thresholds.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
cp = json.load(open(os.path.join(ROOT, "data", "explore_pass12803_colour_plane.json")))
tl = json.load(open(os.path.join(ROOT, "data", "explore_pass12802_twoloop.json")))["mu_star"]["2loop"]
mu = 10 ** cp["log10_mu_star"]; sm2, sm3 = tl["inv_a2"], tl["inv_a3"]; l2, l3 = cp["inv_alpha2_link"], cp["inv_alpha3_link"]
dbV, dbH2 = -31.5, 2.0
LV = (l3 - sm3) * 2 * np.pi / (-dbV)                     # ln(mu/M_V) from alpha_3
LH = (sm2 - l2 + (-dbV) * LV / (2 * np.pi)) * 2 * np.pi / dbH2
out = dict(mu_star_GeV=mu, SM=dict(inv_a2=sm2, inv_a3=sm3), links=dict(inv_a2=l2, inv_a3=l3), dbV=dbV, dbH2=dbH2,
           ln_mu_over_MV=float(LV), MV_GeV=float(mu * np.exp(-LV)), MV_over_mu=float(np.exp(-LV)), ln_mu_over_MH=float(LH), MH_GeV=float(mu * np.exp(-LH)), mu_over_MH=float(np.exp(LH)))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12804_e6_thresholds.json"), "w"), indent=1)
print("mu_* = %.3e GeV;  SM (45.62, 44.98) -> links (%.2f, %.2f)" % (mu, l2, l3))
print("E6/SU(3)^3 vectors at M_V = %.3e GeV (= %.3f mu_*);  three H+Hbar generations at M_H = %.3e GeV (= mu_*/%.1f)" % (out["MV_GeV"], out["MV_over_mu"], out["MH_GeV"], out["mu_over_MH"]))
