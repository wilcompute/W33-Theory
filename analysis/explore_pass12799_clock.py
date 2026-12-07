r"""Pass 12799 (3): the UNITARY counterpart of the truncated link -- Z_K clock links (K = 0: unbounded integer rotor).
Plaquette steps act with amplitude exactly 1 (cyclic shift, unitary link: U U^dag = 1, no unitarity defect); electric energy
U (K/2pi)^2 sum_l (1 - cos(2 pi e_l / K))  (-> (U/2) sum e^2 for K -> inf).  e is stored on the covering space (unwrapped integers; the
Hamiltonian is periodic, so the covering-space ground state is the quotient ground state; measurements use unwrapped e, valid while
<e^2> << (K/2)^2).  Prediction: no induced electric term; g^2 = sqrt(U <cos(2 pi e/K)> / (2J <cos B>)) with SEPARATE Debye-Waller factors.
usage: py -3 analysis/explore_pass12799_clock.py K U b [L] [nw] [ngen] [TF]"""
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
    return 1.0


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
def elec(e, K):
    if K == 0: return 0.5 * float((e * e).sum())
    s = 0.0; c = (K / (2 * np.pi)) ** 2
    for v in e.ravel(): s += c * (1.0 - np.cos(2 * np.pi * v / K))
    return s


@njit
def cosE(e, K):
    if K == 0: return 1.0
    s = 0.0; n = 0
    for v in e.ravel(): s += np.cos(2 * np.pi * v / K); n += 1
    return s / n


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
                fl, r, asum = rates(e, phi, L, J, Kl, quad, S); Gs = r.sum(); El = U * elec(e, S) + V * asum - Gs
                dt = -np.log(np.random.random()) / Gs if Gs > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * Gs; a = 0.0
                for k in range(len(r)):
                    a += r[k]
                    if u <= a:
                        apply(e, phi, Kr, fl[k], L); break
            fl, r, asum = rates(e, phi, L, J, Kl, quad, S); El = U * elec(e, S) + V * asum - r.sum(); Eg += wt[w] * El; wg += wt[w]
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
            buf[w, 0, 2 * nq] = e2_of(W[w]); buf[w, 0, 2 * nq + 1] = cosE(W[w], S)
        filled += 1
        if g >= g0:
            b = min(NB - 1, (g - g0) // blen)
            for s in range(TF + 1):
                for w in range(nw): acc[b, s] += buf[w, s] / nw
            nacc[b] += 1; Eacc += ET; nE += 1
    for b in range(NB): acc[b] /= max(nacc[b], 1.0)
    return acc, Eacc / nE


if __name__ == "__main__":
    Kc = int(sys.argv[1]); U = float(sys.argv[2]); bJ = float(sys.argv[3]); L = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    nw = int(sys.argv[5]) if len(sys.argv) > 5 else 200; ngen = int(sys.argv[6]) if len(sys.argv) > 6 else 800; TF = int(sys.argv[7]) if len(sys.argv) > 7 else 20
    J = 4.0; nq = L // 2; Kr = kernel(L, bJ)
    t0 = time.time(); A, E0 = run(L, U, J, 0.0, Kr, 0.0, Kc, 0.05, nw, ngen, 5003 + Kc + int(100 * U) + int(100 * bJ) + L, nq, TF)
    qs = 2 * np.pi * np.arange(1, nq + 1) / L; k = 2 * np.sin(qs / 2)
    STb = 0.5 * (A[:, TF, :nq] + A[:, TF, nq:2 * nq]); g2b = k / (2 * STb); nb = len(STb)
    pure = A[:, TF].mean(0); e2 = pure[2 * nq] / (3 * L ** 3); cE = pure[2 * nq + 1]
    Eel = U * ((Kc / (2 * np.pi)) ** 2 * (1 - cE) if Kc else 0.5 * e2)       # electric energy per link (pure estimate)
    cosB = -(E0 / (3 * L ** 3) - Eel) / (2 * J)                                # <cos B> per plaquette from the mixed total energy (approximate)
    pred = float(np.sqrt(U * cE / (2 * J * cosB)))
    res = dict(K=Kc, L=L, U=U, J=J, b=bJ, nw=nw, ngen=ngen, TF=TF, E0_per_plaq=E0 / (3 * L ** 3), e2_per_link=float(e2), cosE=float(cE), cosB=float(cosB),
               g2_by_q=g2b.mean(0).tolist(), g2_err=(g2b.std(0, ddof=1) / np.sqrt(nb)).tolist(), shape=(STb.mean(0) / STb.mean(0)[-1]).tolist(),
               g2_pred_separate_DW=pred, g2_naive=float(np.sqrt(U / (2 * J))), seconds=time.time() - t0)
    json.dump(res, open(os.path.join(ROOT, "data", f"explore_pass12799_clock_K{Kc}_U{U}_b{bJ}_L{L}.json"), "w"), indent=1)
    print(json.dumps({kk: (np.round(v, 4).tolist() if isinstance(v, list) else (round(v, 4) if isinstance(v, float) else v)) for kk, v in res.items()}), flush=True)
