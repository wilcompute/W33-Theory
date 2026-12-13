"""Pass 12965 item 4: E6SSM-type matter at mu0 and the closure's unification mismatch (one loop, labelled estimate).
SM (b = 41/10, -19/6, -7) from M_Z to M_SS = mu0 = 4.9e10 (PDG 2026), then MSSM (33/5, 1, -3) + n_27 complete 27s (shift all b equally,
no effect on mismatch) + n_D extra vectorlike doublet pairs (Delta b = 3/5, 1, 0) + n_T extra vectorlike colour-triplet pairs (2/5, 0, 1).
Mismatch = alpha1^-1 - alpha2^-1 at the scale where alpha2 = alpha3 (GUT normalisation)."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MZ, MSS = 91.1876, 4.86e10
a0 = np.array([1 / (0.0169225 * 5 / 3 / 1) * 1, 0, 0])
ai = np.array([59.0, 29.57, 8.47])  # alpha^-1 at M_Z (GUT-normalised alpha1^-1 ~ 59.0, alpha2^-1 ~ 29.6, alpha3^-1 ~ 8.47)
bSM = np.array([41 / 10, -19 / 6, -7]); bM = np.array([33 / 5, 1, -3])
def mismatch(nD, nT):
    tS = math.log(MSS / MZ)
    aS = ai - bSM / (2 * math.pi) * tS
    b = bM + nD * np.array([3 / 5, 1, 0]) + nT * np.array([2 / 5, 0, 1])
    # alpha2 = alpha3 at t: aS2 - b2 t/2pi = aS3 - b3 t/2pi
    t = (aS[1] - aS[2]) * 2 * math.pi / (b[1] - b[2])
    aG = aS - b / (2 * math.pi) * t
    return dict(M23=float(MSS * math.exp(t)), mismatch=float(aG[0] - aG[1]), alpha_inv_G=float(aG[1]))
res = {f"nD={nD},nT={nT}": mismatch(nD, nT) for nD in range(0, 4) for nT in range(0, 3)}
for k, v in res.items(): print(k, {a: round(b, 3) if isinstance(b, float) and b < 1e5 else f"{b:.2e}" for a, b in v.items()})
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12965_e6ssm_unif.json"), "w"), indent=1)
