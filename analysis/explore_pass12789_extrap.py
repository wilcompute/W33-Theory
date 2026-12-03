r"""Pass 12789 (1b): guide-bias removal for the GFMC structure factor.  The guide psi_T = exp(-K sum e^2 / 2) has the classical S_T(q) of the
K-ensemble (flat in q: the RK photon).  Compute it at K = U on the same L = 6 momenta and form the extrapolated estimator
S_ext = 2 S_mixed - S_guide; compare the shape with the linear-photon form 2 sin(q/2) and the RK form (flat).
usage: py -3 analysis/explore_pass12789_extrap.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12785_sma.py"), "__name__": "s"}
exec(open(os.path.join(HERE, "explore_pass12785_sma.py"), encoding="utf-8").read().split("out = []")[0], G)
run = G["run"]
gf = [r for r in json.load(open(os.path.join(ROOT, "data", "explore_pass12789_gfmc.json"))) if r.get("L") == 6]
L = 6; qs = 2 * np.pi * np.arange(1, 4) / L; lin = 2 * np.sin(qs / 2); lin /= lin[-1]; q2 = (2 * np.sin(qs / 2)) ** 2; q2 /= q2[-1]
out = []
for r in gf:
    K = r["U"]; _, Sg = run(L, K, 8000, 99 + int(10 * K), 3)
    Sm = np.array(r["S_mixed"]); Se = 2 * Sm - Sg
    shape = lambda S: (S / S[-1]).tolist()
    row = dict(U_over_J=r["U"] / r["J"], S_mixed=Sm.tolist(), S_guide=Sg.tolist(), S_extrap=Se.tolist(),
               shape_mixed=shape(Sm), shape_guide=shape(Sg), shape_extrap=shape(Se), shape_linear=lin.tolist(), shape_q2=q2.tolist())
    out.append(row)
    print(f"U/J={r['U']}: shape (S/S(pi)) guide {np.round(shape(Sg),3).tolist()}  mixed {np.round(shape(Sm),3).tolist()}  extrapolated {np.round(shape(Se),3).tolist()}"
          f"   [linear {np.round(lin,3).tolist()}, q^2 {np.round(q2,3).tolist()}]", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12789_extrap.json"), "w"), indent=1)
