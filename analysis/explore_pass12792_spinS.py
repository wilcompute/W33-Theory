r"""Pass 12792 (1): spin-S U(1) quantum links by continuous-time forward-walking GFMC -- does the emergent-coupling floor fall with S?
H = (U/2) sum e^2 - J sum_p (U_p + U_p^dag), with NORMALISED link raising operators U_l = S^+ / sqrt(S(S+1)) (large S -> e^{i theta}).
For S = 1 every allowed step has amplitude 1, so J here = 4 J_code of Passes 12789-12791 (whose spin-1 flips carried sqrt(2)^4 = 4):
U/J = 0.125 here is U/J_code = 0.5 there.  Weak-coupling (Villain) reference: -J (U_p + h.c.) ~ J B^2 = (J_eff/2) B^2 with J_eff = 2J, so
g^2_bare = sqrt(U / 2J), c_bare = sqrt(2 U J).  Renormalised coupling from the pure structure factor: S_T(q) = |k|/(2 g^2), k = 2 sin(q/2).
Optional RK potential + V sum_p (U_p U_p^dag + U_p^dag U_p) (diagonal); for S = 1 (all normalised amplitudes 1) the plaquette term at V = J
is J x (graph Laplacian of the plaquette flip graph), positive semidefinite with the equal-amplitude zero mode: an exact frustration-free RK point.
usage: py -3 analysis/explore_pass12792_spinS.py S U [L] [nw] [ngen] [V] [Kg]   (J = 4 fixed so the Pass 12791 time step carries over)"""
import json, os, sys, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


@njit
def amp_step(m, d, S):
    if abs(m + d) > S: return 0.0
    return np.sqrt((S * (S + 1) - m * (m + d)) / (S * (S + 1.0)))


@njit
def rates(e, L, J, Kg, S):
    out = np.zeros((6 * L * L * L, 6), dtype=np.int64); r = np.zeros(6 * L * L * L); n = 0; asum = 0.0
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for pl in range(3):
                    mu = 0 if pl < 2 else 1; nu = 1 if pl == 0 else 2
                    a1 = (x + 1) % L if mu == 0 else x; b1 = (y + 1) % L if mu == 1 else y; c1 = z
                    a2 = (x + 1) % L if nu == 0 else x; b2 = (y + 1) % L if nu == 1 else y; c2 = (z + 1) % L if nu == 2 else z
                    for s in (1, -1):
                        e1 = e[x, y, z, mu]; e2 = e[a1, b1, c1, nu]; e3 = e[a2, b2, c2, mu]; e4 = e[x, y, z, nu]
                        a = amp_step(e1, s, S) * amp_step(e2, s, S) * amp_step(e3, -s, S) * amp_step(e4, -s, S)
                        if a > 0:
                            d = (e1 + s) ** 2 - e1 ** 2 + (e2 + s) ** 2 - e2 ** 2 + (e3 - s) ** 2 - e3 ** 2 + (e4 - s) ** 2 - e4 ** 2
                            out[n, 0] = x; out[n, 1] = y; out[n, 2] = z; out[n, 3] = mu; out[n, 4] = nu; out[n, 5] = s
                            r[n] = J * a * np.exp(-0.5 * Kg * d); asum += a * a; n += 1
    return out[:n], r[:n], asum


@njit
def apply(e, f, L):
    x, y, z, mu, nu, s = f[0], f[1], f[2], f[3], f[4], f[5]
    a1 = (x + 1) % L if mu == 0 else x; b1 = (y + 1) % L if mu == 1 else y
    a2 = (x + 1) % L if nu == 0 else x; b2 = (y + 1) % L if nu == 1 else y; c2 = (z + 1) % L if nu == 2 else z
    e[x, y, z, mu] += s; e[a1, b1, z, nu] += s; e[a2, b2, c2, mu] -= s; e[x, y, z, nu] -= s


@njit
def e2_of(e):
    return float((e * e).sum())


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
def run(L, U, J, V, Kg, S, Tgen, nw, ngen, seed, nq, TF):
    np.random.seed(seed)
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64); wt = np.ones(nw); ET = 0.0
    nob = 2 * nq + 2; buf = np.zeros((nw, TF + 1, nob)); filled = 0
    NB = 8; acc = np.zeros((NB, TF + 1, nob)); nacc = np.zeros(NB); Eacc = 0.0; nE = 0; g0 = ngen // 3 + TF + 2; blen = max(1, (ngen - g0) // NB)
    for g in range(ngen):
        Eg = 0.0; wg = 0.0
        for w in range(nw):
            e = W[w]; t = 0.0
            while True:
                fl, r, asum = rates(e, L, J, Kg, S); Gs = r.sum(); El = 0.5 * U * e2_of(e) + V * asum - Gs
                dt = -np.log(np.random.random()) / Gs if Gs > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * Gs; a = 0.0
                for k in range(len(r)):
                    a += r[k]
                    if u <= a:
                        apply(e, fl[k], L); break
            fl, r, asum = rates(e, L, J, Kg, S); El = 0.5 * U * e2_of(e) + V * asum - r.sum(); Eg += wt[w] * El; wg += wt[w]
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
            buf[w, 0, 2 * nq] = e2_of(W[w]); buf[w, 0, 2 * nq + 1] = np.abs(W[w]).max()
        filled += 1
        if g >= g0:
            b = min(NB - 1, (g - g0) // blen)
            for s in range(TF + 1):
                for w in range(nw): acc[b, s] += buf[w, s] / nw
            nacc[b] += 1; Eacc += ET; nE += 1
    for b in range(NB): acc[b] /= max(nacc[b], 1.0)
    return acc, Eacc / nE


if __name__ == "__main__":
    S = int(sys.argv[1]); U = float(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    nw = int(sys.argv[4]) if len(sys.argv) > 4 else 40; ngen = int(sys.argv[5]) if len(sys.argv) > 5 else 450
    J = 4.0; nq = L // 2; TF = 20
    V = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0; Kg = float(sys.argv[7]) if len(sys.argv) > 7 else U
    t0 = time.time(); A, E0 = run(L, U, J, V, Kg, S, 0.05, nw, ngen, 101 + 7 * S + int(100 * U) + L, nq, TF)
    qs = 2 * np.pi * np.arange(1, nq + 1) / L; k = 2 * np.sin(qs / 2)
    def stats(blocks):                                   # blocks: (NB, nob) -> means, std errors of S_T, g2
        STb = 0.5 * (blocks[:, :nq] + blocks[:, nq:2 * nq]); g2b = k / (2 * STb); nb = len(blocks)
        return STb.mean(0), STb.std(0, ddof=1) / np.sqrt(nb), g2b.mean(0), g2b.std(0, ddof=1) / np.sqrt(nb)
    pure = A[:, TF].mean(0); Syy, Szz, e2, emax = pure[:nq], pure[nq:2 * nq], pure[2 * nq], pure[2 * nq + 1]
    ST, STerr, g2, g2err = stats(A[:, TF]); _, _, g2_fw10, _ = stats(A[:, TF // 2]); _, _, g2_mixed, _ = stats(A[:, 0])
    res = dict(S=S, L=L, U=U, J=J, V=V, mu=V / J, Kg=Kg, U_over_J=U / J, nw=nw, ngen=ngen, E0_per_plaq=E0 / (3 * L ** 3), e2_per_link=e2 / (3 * L ** 3), max_abs_e_mean=emax,
               Syy=Syy.tolist(), Szz=Szz.tolist(), shape=(ST / ST[-1]).tolist(), g2_by_q=g2.tolist(), g2_err=g2err.tolist(), ST_err=STerr.tolist(), g2_fw10=g2_fw10.tolist(), g2_mixed=g2_mixed.tolist(), g2=float(g2[0]), inv_alpha=float(4 * np.pi / g2[0]),
               g2_bare=float(np.sqrt(U / (2 * J))), seconds=time.time() - t0)
    path = os.path.join(ROOT, "data", (f"explore_pass12792_spinS_S{S}_U{U}_L{L}.json" if V == 0 else f"explore_pass12792_rk_S{S}_U{U}_mu{V / J}_L{L}.json")); json.dump(res, open(path, "w"), indent=1)
    print(json.dumps({kk: (np.round(v, 4).tolist() if isinstance(v, list) else (round(v, 4) if isinstance(v, float) else v)) for kk, v in res.items()}), flush=True)
