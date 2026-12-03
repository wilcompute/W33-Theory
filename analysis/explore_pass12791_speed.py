r"""Pass 12791 (1, 2): photon speed and polarisations of qutrit links from forward-walking GFMC.
Forward-walking buffers carry, per walker: S_yy(q), S_zz(q) (q along x; S_xx = 0 exactly by Gauss), and e^2.  Pure <e^2> plus the exact
mixed energy E0 give the pure plaquette kinetic term K_p = ((U/2)<e^2> - E0)/J (per plaquette).  The f-sum (first moment) for O = e_y(q)
is M1(q) = J (2 - 2 cos q) k_xy, k_xy = <U_p + U_p^dag> per xy plaquette = K_p (cubic symmetry), and omega_SMA(q) = M1/S_T(q).
Photon speed estimate c = omega_SMA(q_min)/q_min.  Polarisations: S_yy = S_zz within errors -> two transverse modes.
usage: py -3 analysis/explore_pass12791_speed.py U [L]"""
import json, os, sys, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12789_gfmc.py"), encoding="utf-8").read().split("@njit\ndef gfmc(")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12789_gfmc.py"), "__name__": "g"}
exec(src, G)
rates, e2_of, apply = G["rates"], G["e2_of"], G["apply"]


@njit
def syz(e, L, nq):
    out = np.zeros(2 * nq)
    for n in range(1, nq + 1):
        qx = 2 * np.pi * n / L; ry = 0.0; iy = 0.0; rz = 0.0; iz = 0.0
        for i in range(L):
            cy = 0.0; cz = 0.0
            for j in range(L):
                for k in range(L): cy += e[i, j, k, 1]; cz += e[i, j, k, 2]
            ry += cy * np.cos(qx * i); iy += cy * np.sin(qx * i); rz += cz * np.cos(qx * i); iz += cz * np.sin(qx * i)
        out[n - 1] = (ry * ry + iy * iy) / L ** 3; out[nq + n - 1] = (rz * rz + iz * iz) / L ** 3
    return out


@njit
def run(L, U, J, Kg, Tgen, nw, ngen, seed, nq, TF):
    np.random.seed(seed)
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64); wt = np.ones(nw); ET = 0.0
    nob = 2 * nq + 1; buf = np.zeros((nw, TF + 1, nob)); filled = 0
    acc = np.zeros((TF + 1, nob)); nacc = 0; Eacc = 0.0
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
        for w in range(nw):
            for s in range(TF, 0, -1): buf[w, s] = buf[w, s - 1]
            v = syz(W[w], L, nq)
            for j in range(2 * nq): buf[w, 0, j] = v[j]
            buf[w, 0, 2 * nq] = e2_of(W[w])
        filled += 1
        if g > ngen // 3 and filled > TF:
            for s in range(TF + 1):
                for w in range(nw): acc[s] += buf[w, s] / nw
            nacc += 1; Eacc += ET
    return acc / nacc, Eacc / nacc


if __name__ == "__main__":
    U = float(sys.argv[1]); L = int(sys.argv[2]) if len(sys.argv) > 2 else 6; J = 1.0; nq = L // 2; TF = 20
    t0 = time.time(); A, E0 = run(L, U, J, U, 0.05, 40, 450, 31 + int(100 * U) + L, nq, TF)
    pure = A[TF]; Syy, Szz, e2 = pure[:nq], pure[nq:2 * nq], pure[2 * nq]
    nplaq = 3 * L ** 3; Kp = (0.5 * U * e2 - E0) / J / nplaq                    # <U_p + U_p^dag> per plaquette
    qs = 2 * np.pi * np.arange(1, nq + 1) / L
    ST = 0.5 * (Syy + Szz); M1 = J * (2 - 2 * np.cos(qs)) * Kp / 2              # per-site normalisation as S_T (one xy plaquette per site)
    w = M1 / ST; c = w[0] / qs[0]
    res = dict(L=L, U_over_J=U / J, E0_per_plaq=E0 / nplaq, e2_per_link=e2 / nplaq, Kp=Kp, Syy=Syy.tolist(), Szz=Szz.tolist(),
               polarisation_ratio_yy_over_zz=(Syy / Szz).tolist(), shape=(ST / ST[-1]).tolist(), omega_SMA=w.tolist(), omega_over_q=(w / qs).tolist(), c_estimate=float(c),
               seconds=time.time() - t0)
    path = os.path.join(ROOT, "data", f"explore_pass12791_speed_U{U}_L{L}.json"); json.dump(res, open(path, "w"), indent=1)
    print(json.dumps({k: (np.round(v, 4).tolist() if isinstance(v, list) else (round(v, 4) if isinstance(v, float) else v)) for k, v in res.items()}), flush=True)
