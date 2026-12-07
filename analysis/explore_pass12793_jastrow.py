r"""Pass 12793 (1): spin-S U(1) quantum links with a long-range PHOTON-JASTROW guide.
psi_T(e) = exp(-(1/2) sum_mu sum_{r,r'} e_mu(r) K(r - r') e_mu(r') - (Kl/2) sum e^2), K(k) = b / |k|, |k|^2 = sum_i 4 sin^2(k_i/2), k != 0.
At weak coupling the exact ground state of H = (U/2) E^2 + (J_eff/2) B^2 is exp(-(1/2) sum_k (g^2/|k|) |E_k|^2), g^2 = sqrt(U/J_eff): b ~ g^2.
Divergence-free zero-winding e has no k = 0 component, and the component-wise kernel equals the transverse one on such fields.
A plaquette flip changes four links by +-s; log psi changes by -[sum_l delta_l phi_l + 2 (K(0) - K(1))] - Kl * (local e^2 change)/2, phi = K * e
(the same-component link pairs of a plaquette are one lattice step apart).  phi is rebuilt per walker each generation (O(N^2)) and
updated incrementally after each move (O(N)).  Rest as explore_pass12792_spinS.py (normalised links, J = 4, RK potential V, forward walking, blocks).
usage: py -3 analysis/explore_pass12793_jastrow.py S U b [Kl] [L] [nw] [ngen] [V]"""
import json, os, sys, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def kernel(L, b):
    k = 2 * np.pi * np.fft.fftfreq(L) ; kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    kk = np.sqrt(4 * np.sin(kx / 2) ** 2 + 4 * np.sin(ky / 2) ** 2 + 4 * np.sin(kz / 2) ** 2); Kk = np.zeros_like(kk); Kk[kk > 0] = b / kk[kk > 0]
    return np.real(np.fft.ifftn(Kk))                      # K(r), r on L^3, (1/N) sum_k K(k) e^{ikr}


@njit
def amp_step(m, d, S):
    if abs(m + d) > S: return 0.0
    return np.sqrt((S * (S + 1) - m * (m + d)) / (S * (S + 1.0)))


@njit
def build_phi(e, Kr, L):
    phi = np.zeros((L, L, L, 3))
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for mu in range(3):
                    v = e[x, y, z, mu]
                    if v == 0: continue
                    for a in range(L):
                        for b2 in range(L):
                            for c in range(L): phi[a, b2, c, mu] += v * Kr[(a - x) % L, (b2 - y) % L, (c - z) % L]
    return phi


@njit
def add_phi(phi, Kr, L, x, y, z, mu, d):
    for a in range(L):
        for b2 in range(L):
            for c in range(L): phi[a, b2, c, mu] += d * Kr[(a - x) % L, (b2 - y) % L, (c - z) % L]


@njit
def rates(e, phi, L, J, Kl, quad, S):
    out = np.zeros((6 * L * L * L, 6), dtype=np.int64); r = np.zeros(6 * L * L * L); n = 0; asum = 0.0
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for pl in range(3):
                    mu = 0 if pl < 2 else 1; nu = 1 if pl == 0 else 2
                    a1 = (x + 1) % L if mu == 0 else x; b1 = (y + 1) % L if mu == 1 else y
                    a2 = (x + 1) % L if nu == 0 else x; b2 = (y + 1) % L if nu == 1 else y; c2 = (z + 1) % L if nu == 2 else z
                    for s in (1, -1):
                        e1 = e[x, y, z, mu]; e2 = e[a1, b1, z, nu]; e3 = e[a2, b2, c2, mu]; e4 = e[x, y, z, nu]
                        a = amp_step(e1, s, S) * amp_step(e2, s, S) * amp_step(e3, -s, S) * amp_step(e4, -s, S)
                        if a > 0:
                            dl = s * (phi[x, y, z, mu] + phi[a1, b1, z, nu] - phi[a2, b2, c2, mu] - phi[x, y, z, nu]) + quad
                            d = (e1 + s) ** 2 - e1 ** 2 + (e2 + s) ** 2 - e2 ** 2 + (e3 - s) ** 2 - e3 ** 2 + (e4 - s) ** 2 - e4 ** 2
                            out[n, 0] = x; out[n, 1] = y; out[n, 2] = z; out[n, 3] = mu; out[n, 4] = nu; out[n, 5] = s
                            r[n] = J * a * np.exp(-dl - 0.5 * Kl * d); asum += a * a; n += 1
    return out[:n], r[:n], asum


@njit
def apply(e, phi, Kr, f, L):
    x, y, z, mu, nu, s = f[0], f[1], f[2], f[3], f[4], f[5]
    a1 = (x + 1) % L if mu == 0 else x; b1 = (y + 1) % L if mu == 1 else y
    a2 = (x + 1) % L if nu == 0 else x; b2 = (y + 1) % L if nu == 1 else y; c2 = (z + 1) % L if nu == 2 else z
    e[x, y, z, mu] += s; e[a1, b1, z, nu] += s; e[a2, b2, c2, mu] -= s; e[x, y, z, nu] -= s
    add_phi(phi, Kr, L, x, y, z, mu, s); add_phi(phi, Kr, L, a1, b1, z, nu, s); add_phi(phi, Kr, L, a2, b2, c2, mu, -s); add_phi(phi, Kr, L, x, y, z, nu, -s)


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
def run(L, U, J, V, Kr, Kl, S, Tgen, nw, ngen, seed, nq, TF):
    np.random.seed(seed); quad = 2.0 * (Kr[0, 0, 0] - Kr[1, 0, 0])
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64); wt = np.ones(nw); ET = 0.0
    nob = 2 * nq + 2; buf = np.zeros((nw, TF + 1, nob)); filled = 0
    NB = 8; acc = np.zeros((NB, TF + 1, nob)); nacc = np.zeros(NB); Eacc = 0.0; nE = 0; g0 = ngen // 3 + TF + 2; blen = max(1, (ngen - g0) // NB)
    for g in range(ngen):
        Eg = 0.0; wg = 0.0
        for w in range(nw):
            e = W[w]; t = 0.0; phi = build_phi(e, Kr, L)
            while True:
                fl, r, asum = rates(e, phi, L, J, Kl, quad, S); Gs = r.sum(); El = 0.5 * U * e2_of(e) + V * asum - Gs
                dt = -np.log(np.random.random()) / Gs if Gs > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * Gs; a = 0.0
                for k in range(len(r)):
                    a += r[k]
                    if u <= a:
                        apply(e, phi, Kr, fl[k], L); break
            fl, r, asum = rates(e, phi, L, J, Kl, quad, S); El = 0.5 * U * e2_of(e) + V * asum - r.sum(); Eg += wt[w] * El; wg += wt[w]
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
    S = int(sys.argv[1]); U = float(sys.argv[2]); bJ = float(sys.argv[3]); Kl = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
    L = int(sys.argv[5]) if len(sys.argv) > 5 else 6; nw = int(sys.argv[6]) if len(sys.argv) > 6 else 200; ngen = int(sys.argv[7]) if len(sys.argv) > 7 else 600
    V = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0; J = 4.0; nq = L // 2; TF = int(sys.argv[9]) if len(sys.argv) > 9 else 20
    Kr = kernel(L, bJ)
    t0 = time.time(); A, E0 = run(L, U, J, V, Kr, Kl, S, 0.05, nw, ngen, 211 + 7 * S + int(100 * U) + int(100 * bJ) + L, nq, TF)
    qs = 2 * np.pi * np.arange(1, nq + 1) / L; k = 2 * np.sin(qs / 2)
    def stats(blocks):
        STb = 0.5 * (blocks[:, :nq] + blocks[:, nq:2 * nq]); g2b = k / (2 * STb); nb = len(blocks)
        return STb.mean(0), STb.std(0, ddof=1) / np.sqrt(nb), g2b.mean(0), g2b.std(0, ddof=1) / np.sqrt(nb)
    pure = A[:, TF].mean(0); Syy, Szz, e2 = pure[:nq], pure[nq:2 * nq], pure[2 * nq]
    ST, STerr, g2, g2err = stats(A[:, TF]); _, _, g2_fw10, _ = stats(A[:, TF // 2]); _, _, g2_mixed, _ = stats(A[:, 0])
    res = dict(S=S, L=L, U=U, J=J, V=V, b=bJ, Kl=Kl, nw=nw, ngen=ngen, E0_per_plaq=E0 / (3 * L ** 3), e2_per_link=e2 / (3 * L ** 3), Syy=Syy.tolist(), Szz=Szz.tolist(),
               shape=(ST / ST[-1]).tolist(), g2_by_q=g2.tolist(), g2_err=g2err.tolist(), g2_fw10=g2_fw10.tolist(), g2_mixed=g2_mixed.tolist(), g2=float(g2[0]),
               inv_alpha=float(4 * np.pi / g2[0]), g2_bare=float(np.sqrt(U / (2 * J))), seconds=time.time() - t0)
    path = os.path.join(ROOT, "data", f"explore_pass12793_jastrow_S{S}_U{U}_b{bJ}_Kl{Kl}_L{L}_V{V}" + (f"_TF{TF}" if TF != 20 else "") + ".json"); json.dump(res, open(path, "w"), indent=1)
    print(json.dumps({kk: (np.round(v, 4).tolist() if isinstance(v, list) else (round(v, 4) if isinstance(v, float) else v)) for kk, v in res.items()}), flush=True)
