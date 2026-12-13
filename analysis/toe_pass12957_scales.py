"""Pass 12957 items 2-3 (order-of-magnitude, labelled).
(2) Dimension-5 proton decay in the parallel E6 doublet-triplet vacuum (b70f7d2fe s1) embedded in our closure
    (tan beta = 1 SUSY at M_S = mu0 = 3.3e10 GeV).  Scaling tau ~ 1e34 yr (M_HC/1e16)^2 (M_S/1e5)^2
    (Hisano-Kobayashi-Kuwahara-Nagata 1304.3651, Nagata-Shirai 1312.7854; low tan beta).  Minimum triplet mass for
    Super-K p->K+ nubar 5.9e33 yr and Hyper-K ~1e35.
(3) Onset of top-loop rank-1 selection: ratio r(mu) = [3 y_t^4/(8 pi^2)] / lambda(mu) in one-loop SM running;
    Pass 12955 found rank 1 for kappa/lambda >~ 1 (normalisation-dependent; scan thresholds 0.5,1,2)."""
import json
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp
MS = 3.3e10
out = {}
for lab, tau in [("SuperK_5.9e33", 5.9e33), ("HyperK_1e35", 1e35)]:
    out[f"M_HC_min_{lab}_GeV"] = 1e16 * np.sqrt(tau / 1e34) / (MS / 1e5)
k = 1 / (16 * np.pi ** 2)
def rge(t, y):
    g1, g2, g3, yt, lam = y
    return [k * 41 / 10 * g1 ** 3, -k * 19 / 6 * g2 ** 3, -k * 7 * g3 ** 3,
            k * yt * (4.5 * yt ** 2 - 8 * g3 ** 2 - 2.25 * g2 ** 2 - 17 / 20 * g1 ** 2),
            k * (24 * lam ** 2 - 6 * yt ** 4 + 12 * lam * yt ** 2 - 3 * lam * (3 * g2 ** 2 + 0.6 * g1 ** 2)
                 + 3 / 8 * (2 * g2 ** 4 + (g2 ** 2 + 0.6 * g1 ** 2) ** 2))]
mt = 172.7
s = solve_ivp(rge, [0, np.log(1e19 / mt)], [np.sqrt(5 / 3) * 0.3583, 0.6477, 1.1666, 0.9369, 0.1262],
              dense_output=True, rtol=1e-9)
ts = np.linspace(0, np.log(1e19 / mt), 4000); Y = s.sol(ts); mu = mt * np.exp(ts)
lam = Y[4]; r = 3 * Y[3] ** 4 / (8 * np.pi ** 2) / np.where(lam > 0, lam, np.nan)
i0 = np.argmax(lam < 0)
out["one_loop_lambda_zero_GeV"] = float(mu[i0])
out["note_lambda_zero"] = "one-loop SM; the programme's NNLO-calibrated mu0 = 3.33e10 GeV"
for th in (0.5, 1.0, 2.0):
    j = np.argmax(r > th); out[f"rank1_onset_ratio_{th}_GeV"] = float(mu[j])
    out[f"log10_gap_to_lambda_zero_{th}"] = float(np.log10(mu[i0] / mu[j]))
out["ratio_at_mt"] = float(r[0])
print(json.dumps(out, indent=1))
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12957_scales.json").write_text(json.dumps(out, indent=1))
