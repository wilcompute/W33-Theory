r"""Pass 12790 (1): forward-walking (pure) estimator for the GFMC structure factor of qutrit links off the RK point.
Same continuous-time importance-sampled GFMC as Pass 12789; in addition every walker carries a ring buffer of S_T(q) values measured at
the last T_fw generations; the buffer is copied with the walker at each resampling, so the oldest slot averaged over walkers is the
forward-walking estimate <Psi|S|Psi>/<Psi|Psi> (descendant weighting), free of the guide bias that pulls the mixed estimate to RK-flat.
Runs: L = 6 and 8 at U/J = 0.5 (the magnetic side, where Pass 12789 saw RK flatness breaking), T_fw = 0, 10, 20 generations.
usage: py -3 analysis/explore_pass12790_fw.py"""
import json, os, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12789_gfmc.py"), encoding="utf-8").read().split("@njit\ndef gfmc(")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12789_gfmc.py"), "__name__": "g"}
exec(src, G)
rates, e2_of, apply, sq = G["rates"], G["e2_of"], G["apply"], G["sq"]


@njit
def gfmc_fw(L, U, J, Kg, Tgen, nw, ngen, seed, nq, TF):
    np.random.seed(seed)
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64); wt = np.ones(nw); ET = 0.0
    buf = np.zeros((nw, TF + 1, nq)); filled = 0
    acc = np.zeros((TF + 1, nq)); nacc = 0
    for g in range(ngen):
        Eg = 0.0; wg = 0.0
        for w in range(nw):
            e = W[w]; t = 0.0
            while True:
                fl, r = rates(e, L, J, Kg); Gs = r.sum(); El = 0.5 * U * e2_of(e) - Gs
                dt = -np.log(np.random.random()) / Gs if Gs > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * Gs; a = 0.0
                for k in range(len(r)):
                    a += r[k]
                    if u <= a:
                        apply(e, fl[k], L); break
            fl, r = rates(e, L, J, Kg); El = 0.5 * U * e2_of(e) - r.sum(); Eg += wt[w] * El; wg += wt[w]
        ET = Eg / wg
        cw = np.cumsum(wt / wt.sum()); newW = np.zeros_like(W); newb = np.zeros_like(buf)
        for w in range(nw):
            u = (w + np.random.random()) / nw; k = 0
            while cw[k] < u and k < nw - 1: k += 1
            newW[w] = W[k]; newb[w] = buf[k]
        W = newW; buf = newb; wt = np.ones(nw)
        # shift the buffer and record the current S_T(q) in slot 0
        for w in range(nw):
            for s in range(TF, 0, -1): buf[w, s] = buf[w, s - 1]
            buf[w, 0] = sq(W[w], L, nq)
        filled += 1
        if g > ngen // 3 and filled > TF:
            for s in range(TF + 1):
                for w in range(nw): acc[s] += buf[w, s] / nw
            nacc += 1
    return acc / nacc, ET


out = []
for L, nw, ngen in ((6, 60, 700), (8, 40, 500)):
    t0 = time.time(); A, ET = gfmc_fw(L, 0.5, 1.0, 0.5, 0.05, nw, ngen, 11 + L, L // 2, 20)
    row = dict(L=L, U_over_J=0.5, mixed=A[0].tolist(), fw10=A[10].tolist(), fw20=A[20].tolist(), E0_per_plaq=ET / (3 * L ** 3), seconds=time.time() - t0)
    out.append(row)
    shp = lambda v: [round(x / v[-1], 3) for x in v]
    lin = [round(2 * np.sin(np.pi * n / L) / (2 * np.sin(np.pi * (L // 2) / L)), 3) for n in range(1, L // 2 + 1)]
    print(f"L={L} U/J=0.5: shape mixed {shp(A[0])}  fw10 {shp(A[10])}  fw20 {shp(A[20])}   [linear {lin}]  E0/plaq {ET/(3*L**3):+.4f} ({row['seconds']:.0f}s)", flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12790_fw.json"), "w"), indent=1)
