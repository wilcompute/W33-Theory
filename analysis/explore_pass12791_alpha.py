r"""Pass 12791 (extra): renormalised coupling of the qutrit-link photon from the pure structure factor.
Free lattice photon H_eff = (U_eff/2) sum E^2 + (J_eff/2) sum B^2: each transverse polarisation (per-site normalised, as S_yy, S_zz in
explore_pass12791_speed.py) has S_T(q) = |k| / (2 g^2), k = 2 sin(q/2), g^2 = sqrt(U_eff/J_eff), independent of the speed c = sqrt(U_eff J_eff).
So g^2 = |k| / (2 S_T) at the smallest q, alpha_eff = g^2/(4 pi); with c from the SMA, U_eff = g^2 c and J_eff = c / g^2.
Bare reference: sqrt(U/J) (classical lattice value at weak coupling)."""
import glob, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rows = []
for p in sorted(glob.glob(os.path.join(ROOT, "data", "explore_pass12791_speed_U*_L*.json"))):
    r = json.load(open(p)); L = r["L"]; nq = L // 2
    qs = 2 * np.pi * np.arange(1, nq + 1) / L; k = 2 * np.sin(qs / 2)
    ST = 0.5 * (np.array(r["Syy"]) + np.array(r["Szz"]))
    g2_q = k / (2 * ST); g2 = float(g2_q[0]); c = float(r["c_estimate"])
    rows.append(dict(L=L, U_over_J=r["U_over_J"], g2_by_q=g2_q.tolist(), g2=g2, alpha_eff=g2 / (4 * np.pi), inv_alpha=4 * np.pi / g2,
                     c=c, U_eff=g2 * c, J_eff=c / g2, g2_bare=float(np.sqrt(r["U_over_J"])), polarisation_ratio=r["polarisation_ratio_yy_over_zz"]))
    print({kk: (np.round(v, 4).tolist() if isinstance(v, list) else (round(v, 4) if isinstance(v, float) else v)) for kk, v in rows[-1].items()})
json.dump(dict(rows=rows, note="alpha_eff = g^2/4pi with g^2 = |k|/(2 S_T(q_min)); alpha = 1/137 would need g^2 = 0.0917"),
          open(os.path.join(ROOT, "data", "explore_pass12791_alpha.json"), "w"), indent=1)
