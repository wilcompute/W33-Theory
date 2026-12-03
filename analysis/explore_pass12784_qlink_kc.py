r"""Pass 12784 (1b): locate K_c of the qutrit-link loop-gas transition and test for hysteresis (first order vs continuous).
Fine K grid 1.0-1.5 at L = 8 and 12, cold start (e = 0) and hot start (configuration equilibrated at K = 0), same sweep count.
usage: py -3 analysis/explore_pass12784_qlink_kc.py"""
import json, os, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12784_qlink_mc.py"), "__name__": "m"}
exec(open(os.path.join(HERE, "explore_pass12784_qlink_mc.py"), encoding="utf-8").read().split("out = []")[0].replace("@njit(cache=True)", "@njit"), G)
sweep = G["sweep"]
out = []
for L in (8, 12):
    hot = np.zeros((L, L, L, 3), dtype=np.int64); sweep(hot, L, 0.0, 3000, 7, 1)      # equilibrate a hot configuration in place
    for K in (1.0, 1.1, 1.2, 1.25, 1.3, 1.35, 1.4, 1.5):
        for start in ("cold", "hot"):
            e = np.zeros((L, L, L, 3), dtype=np.int64) if start == "cold" else hot.copy()
            t0 = time.time(); Sy, Sz, Sx, e2 = sweep(e, L, K, 8000, 500 + int(100 * K) + L, 1)
            ST = 0.5 * (Sy[0] + Sz[0])
            out.append(dict(L=L, K=K, start=start, S_T_qmin=float(ST), S_T_times_L2=float(ST * L * L), mean_e2=float(e2)))
            print(f"L={L} K={K} {start}: S_T {ST:.4f}  S_T*L^2 {ST*L*L:.2f}  <e^2> {e2:.4f} ({time.time()-t0:.0f}s)", flush=True)
            json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12784_qlink_kc.json"), "w"), indent=1)
