"""Pass 12954 item 5: Georgi-Jarlskog second generation in the tan beta = 1 closure.

Double ratio R = (m_s/m_mu)/(m_b/m_tau) is RG-invariant except for the third-family
top-vertex term: SM d ln(y_b/y_s)/dt = -(3/2) y_t^2/16pi^2, MSSM +y_t^2/16pi^2 (one loop,
CKM-suppressed s terms dropped).  QED/QCD cancel in R.  Low-scale R from PDG masses run to
M_Z (QCD 4-loop factors from RunDec-type standard values, quoted in-line).
Prediction with 45_H mixture: third family (x+y)/(x-3y)=0.71 (Pass 12952), second
family pure 45_H in the 22 entry -> 1/3; so R_GUT = (1/3)/0.71.
"""
import json
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

# MS-bar masses at M_Z (Xing-Zhang-Zhou style values, quoted ranges).
ms_mz, dms = 0.0540, 0.0010   # from m_s(2 GeV)=93.5 MeV
mb_mz, dmb = 2.86, 0.03       # from m_b(m_b)=4.18
mmu_mz, mtau_mz = 0.10272, 1.7462
R_mz = (ms_mz / mmu_mz) / (mb_mz / mtau_mz)
dR = R_mz * np.hypot(dms / ms_mz, dmb / mb_mz)

k = 1 / (16 * np.pi ** 2)
def sm(t, y):
    g1, g2, g3, yt, L = y
    return [k * 41 / 10 * g1 ** 3, -k * 19 / 6 * g2 ** 3, -k * 7 * g3 ** 3,
            k * yt * (4.5 * yt ** 2 - 8 * g3 ** 2 - 2.25 * g2 ** 2 - 17 / 20 * g1 ** 2),
            -1.5 * k * yt ** 2]
def mssm(t, y):
    g1, g2, g3, yt, L = y
    return [k * 33 / 5 * g1 ** 3, k * 1 * g2 ** 3, -k * 3 * g3 ** 3,
            k * yt * (6 * yt ** 2 - 16 / 3 * g3 ** 2 - 3 * g2 ** 2 - 13 / 15 * g1 ** 2),
            +1.0 * k * yt ** 2]
MZ, MSS, MX = 91.19, 3.33e10, 2.0e16
y0 = [np.sqrt(5 / 3) * 0.3575, 0.6517, 1.2104, 0.9369 * 0.99, 0.0]  # y_t(M_Z)~0.97 (MS-bar)
a = solve_ivp(sm, [0, np.log(MSS / MZ)], y0, rtol=1e-9).y[:, -1]
b0 = a.copy(); b0[3] = a[3] * np.sqrt(2)  # tan beta = 1 matching y_t^MSSM = y_t/sin beta
b = solve_ivp(mssm, [np.log(MSS / MZ), np.log(MX / MZ)], b0, rtol=1e-9).y[:, -1]
L = b[4]   # ln[(y_b/y_s)(MX)/(y_b/y_s)(MZ)]
R_gut = R_mz * np.exp(-L)
pred = (1 / 3) / 0.71
out = dict(R_MZ=R_mz, dR_MZ=dR, ln_b_over_s_running=L, R_GUT_measured=R_gut, dR_GUT=dR * np.exp(-L),
           yt_SM_at_MSS=a[3], yt_MSSM_at_MX=b[3], R_GUT_GJ_prediction=pred,
           pull_sigma=(pred - R_gut) / (dR * np.exp(-L)), ratio_pred_over_meas=pred / R_gut,
           note="GJ with the 0.093 45_H admixture needed for b-tau over-predicts m_s/m_mu by this ratio; "
                "SUSY threshold corrections at tan beta=1 are small (no tan beta enhancement).")
print(json.dumps(out, indent=1))
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12954_gj_double_ratio.json").write_text(json.dumps(out, indent=1))
