"""Pass 12958 item 3: two-loop (NNLO-calibrated, Pass 12685 pipeline) onset of top-loop rank-1 selection.
r(mu) = [3 y_t^4/(8 pi^2)] / lambda(mu); Pass 12955 found rank 1 for kappa/lambda >~ 1 with a
normalisation-dependent threshold, scanned 0.5/1/2.  Gap log10(mu0/mu_onset) and its M_t dependence."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__))
G85 = {"__name__": "x", "__file__": os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py")}
exec(open(os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py"), encoding="utf-8").read().split("res = {}")[0], G85)
initial, beta_sm, mu0, OFF3, MPL = G85["initial"], G85["beta_sm"], G85["mu0"], G85["OFF3"], G85["MPL"]
out = {}
for Mt in (172.48, 172.71, 172.94):
    y0 = initial(Mt); Mt0 = Mt - OFF3
    s = solve_ivp(lambda t, y: beta_sm(*y), (0, math.log(1e18 / Mt0)), y0, rtol=1e-9, atol=1e-12, dense_output=True, max_step=0.5)
    ts = np.linspace(0, s.t[-1], 6000); Y = s.sol(ts); mu = Mt0 * np.exp(ts); lam, yt = Y[4], Y[3]
    z = mu0(Mt); r = 3 * yt ** 4 / (8 * math.pi ** 2) / np.where(lam > 0, lam, np.nan)
    row = dict(mu0=float(z), r_at_mt=float(r[0]))
    for th in (0.5, 1.0, 2.0, 5.0):
        j = int(np.nanargmax(r > th)) if np.any(r > th) else None
        row[f"onset_{th}"] = float(mu[j]); row[f"gap_dex_{th}"] = float(math.log10(z / mu[j]))
    out[str(Mt)] = row; print(Mt, {k: (f"{v:.3g}") for k, v in row.items()})
g = [out["172.71"][f"gap_dex_{t}"] for t in (0.5, 1.0, 2.0)]
out["summary"] = dict(gap_dex_range_thresholds_0p5_to_2=[min(g), max(g)],
                      Mt_sensitivity_gap_1=abs(out["172.94"]["gap_dex_1.0"] - out["172.48"]["gap_dex_1.0"]) / 2)
print(out["summary"])
json.dump(out, open(os.path.join(os.path.dirname(HERE), "data", "toe_pass12958_onset_two_loop.json"), "w"), indent=1)
