r"""Pass 12784 (2): robustness of the one-loop minimal left-right unification scale v_R (Pass 12783: ~6e9 GeV).
Vary alpha_3(M_Z) = 0.1169 / 0.1179 / 0.1189 and the scalar content (one or two bidoublets; with / without Delta_L), and record the v_R
and M_U of exact one-loop three-way unification and the proton-lifetime proxy tau ~ M_U^4 / (alpha_U^2 m_p^5) against Super-K
(tau(p -> e+ pi0) > 2.4e34 yr).  Non-SUSY, threshold-free; b-coefficients for (B-L GUT-normalised, 2L, 2R, 3).
usage: py -3 analysis/explore_pass12784_lr_sensitivity.py"""
import json, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem_inv = 127.95; s2w = 0.23122
bSM = np.array([41 / 10, -19 / 6, -7])
# one-loop LR beta coefficients: gauge + 3 generations (incl. nu^c) + scalars; B-L in SO(10) normalisation sqrt(3/2)(B-L)/2
def bLR(n_bidoublet, deltaL):
    b3 = -7.0
    b2L = -22 / 3 + 4 + n_bidoublet * (1 / 3) + (2 / 3 if deltaL else 0)          # gauge -22/3, fermions +4, each bidoublet +1/3, Delta_L(3) +2/3
    b2R = -22 / 3 + 4 + n_bidoublet * (1 / 3) + 2 / 3                               # Delta_R always
    bBL = 4 + (3 / 2) * (1 if deltaL else 0) + 3 / 2                                 # fermions 4, each triplet (charge 2 under (B-L)/2 -> GUT-normalised) 3/2
    return np.array([bBL, b2L, b2R, b3])
res = []
for a3 in (0.1169, 0.1179, 0.1189):
    a1i = (3 / 5) * aem_inv * (1 - s2w); a2i = aem_inv * s2w; a3i = 1 / a3
    for nbd in (1, 2):
        for dL in (True, False):
            b = bLR(nbd, dL); best = None
            for vR in np.logspace(7, 16, 1801):
                t1 = math.log(vR / MZ); i1, i2, i3 = np.array([a1i, a2i, a3i]) - bSM / (2 * math.pi) * t1
                aBL = ((5 / 3) * i1 - i2) / (2 / 3)
                if aBL <= 0: continue
                inv = np.array([aBL, i2, i2, i3]); dt = (inv[1] - inv[3]) / ((b[1] - b[3]) / (2 * math.pi))
                if dt <= 0: continue
                invU = inv - b / (2 * math.pi) * dt; mis = invU[0] - invU[1]
                if best is None or abs(mis) < abs(best[0]): best = (mis, vR, vR * math.exp(dt), invU[1])
            mis, vR, MU, aUi = best
            tau = (MU ** 4) / ((1 / aUi) ** 2 * 0.938 ** 5) * 6.58e-25 / 3.15e7       # GeV^-1 -> s -> yr (order of magnitude)
            res.append(dict(alpha3=a3, bidoublets=nbd, Delta_L=dL, v_R=vR, M_U=MU, alpha_U_inv=aUi, mismatch=mis, tau_p_years=tau))
            print(f"alpha3={a3} bidoublets={nbd} Delta_L={dL}: v_R {vR:.2e}  M_U {MU:.2e}  1/alpha_U {aUi:.1f}  tau_p ~ {tau:.1e} yr  (mismatch {mis:+.3f})", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12784_lr_sensitivity.json"), "w"), indent=1)
