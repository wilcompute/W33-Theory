r"""Pass 12798: half-integer spin quantum links (the 3+1D spin-1/2 U(1) quantum link model and its relatives) with the photon-Jastrow GFMC.
Links store E2 = 2e (odd integers for half-integer S); plaquette steps are +-2; amplitudes use S2(S2+2) = 4 S(S+1); the Jastrow kernel acts on e,
so it is built with b/4 on E2 and the self term is 8(K(0) - K(1)).  Start: staggered zero-winding configuration e_mu(r) = (1/2)(-1)^(sum of the
two transverse coordinates) (divergence-free, zero flux through every plane for even L).  Normalised links U = S^+/sqrt(S(S+1)), J = 4.
Truncation-law prediction (Pass 12797, large-S): g^2 = 2/S at U = 0, i.e. alpha = 1/pi for S = 1/2 (above alpha_c ~ 0.2: confinement expected).
usage: py -3 analysis/explore_pass12798_halfspin.py S2 U b [L] [nw] [ngen] [V] [TF]     (S2 = 2S, odd)"""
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
    return np.sqrt((S * (S + 2) - m * (m + d)) / (S * (S + 2.0)))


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
                    for s in (2, -2):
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
    np.random.seed(seed); quad = 8.0 * (Kr[0, 0, 0] - Kr[1, 0, 0])
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64)
    for w in range(nw):
        for x in range(L):
            for y in range(L):
                for z in range(L):
                    W[w, x, y, z, 0] = 1 - 2 * ((y + z) % 2); W[w, x, y, z, 1] = 1 - 2 * ((x + z) % 2); W[w, x, y, z, 2] = 1 - 2 * ((x + y) % 2); wt = np.ones(nw); ET = 0.0
    nob = 2 * nq + 2; buf = np.zeros((nw, TF + 1, nob)); filled = 0
    NB = 8; acc = np.zeros((NB, TF + 1, nob)); nacc = np.zeros(NB); Eacc = 0.0; nE = 0; g0 = ngen // 3 + TF + 2; blen = max(1, (ngen - g0) // NB)
    for g in range(ngen):
        Eg = 0.0; wg = 0.0
        for w in range(nw):
            e = W[w]; t = 0.0; phi = build_phi(e, Kr, L)
            while True:
                fl, r, asum = rates(e, phi, L, J, Kl, quad, S); Gs = r.sum(); El = 0.125 * U * e2_of(e) + V * asum - Gs
                dt = -np.log(np.random.random()) / Gs if Gs > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * Gs; a = 0.0
                for k in range(len(r)):
                    a += r[k]
                    if u <= a:
                        apply(e, phi, Kr, fl[k], L); break
            fl, r, asum = rates(e, phi, L, J, Kl, quad, S); El = 0.125 * U * e2_of(e) + V * asum - r.sum(); Eg += wt[w] * El; wg += wt[w]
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
    S2 = int(sys.argv[1]); U = float(sys.argv[2]); bJ = float(sys.argv[3]); L = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    nw = int(sys.argv[5]) if len(sys.argv) > 5 else 200; ngen = int(sys.argv[6]) if len(sys.argv) > 6 else 600; V = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
    TF = int(sys.argv[8]) if len(sys.argv) > 8 else 20; J = 4.0; nq = L // 2; Kr = kernel(L, bJ / 4.0)
    t0 = time.time(); A, E0 = run(L, U, J, V, Kr, 0.0, S2, 0.05, nw, ngen, 977 + 7 * S2 + int(100 * U) + int(100 * bJ) + L + int(10 * V), nq, TF)
    A[:, :, :2 * nq] /= 4.0; A[:, :, 2 * nq] /= 4.0                       # E2 -> e
    qs = 2 * np.pi * np.arange(1, nq + 1) / L; k = 2 * np.sin(qs / 2)
    def stats(blocks):
        STb = 0.5 * (blocks[:, :nq] + blocks[:, nq:2 * nq]); g2b = k / (2 * STb); nb = len(blocks)
        return STb.mean(0), STb.std(0, ddof=1) / np.sqrt(nb), g2b.mean(0), g2b.std(0, ddof=1) / np.sqrt(nb)
    pure = A[:, TF].mean(0); e2 = pure[2 * nq]
    ST, STerr, g2, g2err = stats(A[:, TF]); _, _, g2_mixed, _ = stats(A[:, 0])
    res = dict(S=S2 / 2, L=L, U=U, J=J, V=V, b=bJ, nw=nw, ngen=ngen, TF=TF, E0_per_plaq=E0 / (3 * L ** 3), e2_per_link=e2 / (3 * L ** 3), ST=ST.tolist(), ST_err=STerr.tolist(),
               shape=(ST / ST[-1]).tolist(), g2_by_q=g2.tolist(), g2_err=g2err.tolist(), g2_mixed=g2_mixed.tolist(), law_g2=4.0 / S2, seconds=time.time() - t0)
    path = os.path.join(ROOT, "data", f"explore_pass12798_halfspin_S2_{S2}_U{U}_b{bJ}_L{L}_V{V}_TF{TF}.json"); json.dump(res, open(path, "w"), indent=1)
    print(json.dumps({kk: (np.round(v, 4).tolist() if isinstance(v, list) else (round(v, 4) if isinstance(v, float) else v)) for kk, v in res.items()}), flush=True)
