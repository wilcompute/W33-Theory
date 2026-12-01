r"""Pass 12773 (5): an amplification-proof Ramsey observable?  All 12 flat 4-link configurations f_i of the 2x2 torus cost the same 12J, so
their phase DIFFERENCES are J-independent at leading order and carry only the h-induced (deconfined-regime) dressing.  Start from
(|0> + sum_i |f_i>)/sqrt(13), evolve exactly (expm_multiply) for T = pi/(12 J'), J' = A J_Golay, and read each slope arg(<0|psi><psi|f_i>)/t.
Differential slopes delta_i = slope_i - mean_i(slope) at A = 1 and A = 16, h/K = 0.1 and 0.3: does delta survive amplification?
usage: py -3 analysis/explore_pass12773_diff.py"""
import json, math, os, io, contextlib, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("out = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
plaq, link, Xsum, cand, digits, dim, phase_slope = (G[k] for k in ("plaq", "link", "Xsum", "cand", "digits", "dim", "phase_slope"))
JG = 1 / 1035.72241183
psi0 = np.zeros(dim, complex); psi0[0] = 1; psi0[cand] = 1; psi0 /= np.linalg.norm(psi0)
out = {"configs": [digits[:, i].tolist() for i in cand], "rows": []}
for h in (0.1, 0.3):
    for A in (1, 16):
        J = A * JG; H = sp.diags(-2 * plaq - 2 * J * link) - h * Xsum; T = math.pi / (12 * J); t0 = time.time()
        ex = expm_multiply(-1j * H, psi0, start=0.0, stop=T, num=17, endpoint=True)
        tg = np.linspace(0, T, 17)
        sl = np.array([phase_slope(tg[1:], ex[1:, 0], ex[1:, i]) for i in cand])
        d = sl - sl.mean()
        out["rows"].append(dict(h=h, A=A, J=J, slopes=sl.tolist(), mean_over_12J=float(sl.mean() / (12 * J)), delta=d.tolist(),
                                delta_spread=float(d.max() - d.min())))
        print(f"h/K={h} A={A:2d}: mean slope/12J {sl.mean()/(12*J):.4f}; differential slopes {np.round(d, 6).tolist()} (spread {d.max()-d.min():.2e})  ({time.time()-t0:.0f}s)", flush=True)
for h in (0.1, 0.3):
    a, b = [r for r in out["rows"] if r["h"] == h]
    da, db = np.array(a["delta"]), np.array(b["delta"])
    out[f"survival_h{h}"] = dict(corr=float(np.corrcoef(da, db)[0, 1]) if da.std() > 0 and db.std() > 0 else None,
                                 ratio_spread_A16_over_A1=b["delta_spread"] / a["delta_spread"] if a["delta_spread"] > 0 else None)
    print(f"h/K={h}: differential pattern A=16 vs A=1: {out[f'survival_h{h}']}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12773_diff.json"), "w"), indent=1)
