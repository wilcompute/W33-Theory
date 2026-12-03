r"""Pass 12784 (1): the Coulomb window of qutrit (spin-1) U(1) quantum links at large L.
A stochastic-matrix-form (generalised Rokhsar-Kivelson) quantum-link Hamiltonian has a ground state whose squared amplitudes are the
classical weight exp(-K sum_l e_l^2) over divergence-free link configurations (e in {-1, 0, +1}, zero winding).  K is a loop tension
that spin-1/2 links cannot have (their e^2 is constant).  Classical Monte Carlo with plaquette moves on L^3 periodic cubic lattices,
L = 6, 8, 10: the transverse electric structure factor S_T(q_min) = <|e_y(q)|^2>, q = (2 pi / L, 0, 0) (longitudinal part vanishes
exactly by the Gauss law).  Coulomb phase: S_T(q -> 0) finite (pinch points); confined (small loops): S_T(q) ~ q^2 -> 0, so
L^2-scaled S_T distinguishes them: S_T roughly L-independent in the Coulomb phase, S_T * L^2 roughly constant when confined.
usage: py -3 analysis/explore_pass12784_qlink_mc.py"""
import json, os, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


@njit(cache=True)
def sweep(e, L, K, nsweep, seed, qbins):
    np.random.seed(seed)
    Sy = np.zeros(qbins); Sz = np.zeros(qbins); Sx = np.zeros(qbins); cnt = 0; e2sum = 0.0
    for sw in range(nsweep):
        for t in range(3 * L * L * L):
            x = np.random.randint(L); y = np.random.randint(L); z = np.random.randint(L); pl = np.random.randint(3)
            if pl == 0: mu, nu = 0, 1
            elif pl == 1: mu, nu = 0, 2
            else: mu, nu = 1, 2
            s = 1 if np.random.random() < 0.5 else -1
            p = np.array([x, y, z]); pm = p.copy(); pm[mu] = (pm[mu] + 1) % L; pn = p.copy(); pn[nu] = (pn[nu] + 1) % L
            a = e[p[0], p[1], p[2], mu] + s; b = e[pm[0], pm[1], pm[2], nu] + s
            c = e[pn[0], pn[1], pn[2], mu] - s; d = e[p[0], p[1], p[2], nu] - s
            if abs(a) > 1 or abs(b) > 1 or abs(c) > 1 or abs(d) > 1: continue
            old = e[p[0], p[1], p[2], mu] ** 2 + e[pm[0], pm[1], pm[2], nu] ** 2 + e[pn[0], pn[1], pn[2], mu] ** 2 + e[p[0], p[1], p[2], nu] ** 2
            dE = K * (a * a + b * b + c * c + d * d - old)
            if dE <= 0 or np.random.random() < np.exp(-dE):
                e[p[0], p[1], p[2], mu] = a; e[pm[0], pm[1], pm[2], nu] = b; e[pn[0], pn[1], pn[2], mu] = c; e[p[0], p[1], p[2], nu] = d
        if sw >= nsweep // 4 and sw % 2 == 0:
            for n in range(1, qbins + 1):
                qx = 2 * np.pi * n / L
                ry = 0.0; iy = 0.0; rz = 0.0; iz = 0.0; rx = 0.0; ix = 0.0
                for i in range(L):
                    cy = 0.0; cz = 0.0; cx = 0.0
                    for j in range(L):
                        for k in range(L):
                            cy += e[i, j, k, 1]; cz += e[i, j, k, 2]; cx += e[i, j, k, 0]
                    ry += cy * np.cos(qx * i); iy += cy * np.sin(qx * i)
                    rz += cz * np.cos(qx * i); iz += cz * np.sin(qx * i)
                    rx += cx * np.cos(qx * i); ix += cx * np.sin(qx * i)
                V = L ** 3
                Sy[n - 1] += (ry * ry + iy * iy) / V; Sz[n - 1] += (rz * rz + iz * iz) / V; Sx[n - 1] += (rx * rx + ix * ix) / V
            e2 = 0.0
            for i in range(L):
                for j in range(L):
                    for k in range(L):
                        for m in range(3): e2 += e[i, j, k, m] ** 2
            e2sum += e2 / (3 * L ** 3); cnt += 1
    return Sy / cnt, Sz / cnt, Sx / cnt, e2sum / cnt


out = []
for L in (6, 8, 10):
    for K in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0):
        t0 = time.time(); e = np.zeros((L, L, L, 3), dtype=np.int64)
        Sy, Sz, Sx, e2 = sweep(e, L, K, 6000 if L < 10 else 4000, 1000 + int(10 * K) + L, 2)
        ST = 0.5 * (Sy[0] + Sz[0])
        row = dict(L=L, K=K, S_T_qmin=float(ST), S_T_q2=float(0.5 * (Sy[1] + Sz[1])), S_L_qmin=float(Sx[0]), mean_e2=float(e2), S_T_times_L2=float(ST * L * L), seconds=time.time() - t0)
        out.append(row)
        print(f"L={L} K={K}: S_T(q_min) {ST:.4f}  S_T*L^2 {ST*L*L:.3f}  S_L {Sx[0]:.1e}  <e^2> {e2:.4f} ({row['seconds']:.0f}s)", flush=True)
        json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12784_qlink_mc.json"), "w"), indent=1)
