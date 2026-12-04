r"""Pass 12795 (1): direct photon frequency from imaginary-time correlations along GFMC ancestry (photon-Jastrow guide).
Each walker carries a buffer of its complex transverse amplitudes O_mu(q) = sum_r e_mu(r) e^{i q x} / sqrt(N) (mu = y, z; q = 2pi n/L, n = 1, 2)
along its ancestral path (copied at resampling).  C(n) = < Re O*(slot TF) O(slot TF + n) > estimates <0|O^dag e^{-tau (H - E0)} O|0>, tau = n Tgen,
with TF generations of forward walking on the later end.  For a single photon mode C(tau) ~ S_T e^{-omega tau}: omega(q) and c = omega/|k|,
compared with the single-mode bound c_SMA = M1/(S_T |k|), M1 = (J/2)(2 - 2 cos q) K_p.
usage: py -3 analysis/explore_pass12795_omega.py S U b [L] [nw] [ngen] [NL] [Tgen] [TF] [V]"""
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
def amps(e, L):
    out = np.zeros(8)                                       # Re/Im of O_y(q1), O_z(q1), O_y(q2), O_z(q2)
    for n in (1, 2):
        qx = 2 * np.pi * n / L; ry = 0.0; iy = 0.0; rz = 0.0; iz = 0.0
        for i in range(L):
            cy = 0.0; cz = 0.0
            for j in range(L):
                for k in range(L): cy += e[i, j, k, 1]; cz += e[i, j, k, 2]
            ry += cy * np.cos(qx * i); iy += cy * np.sin(qx * i); rz += cz * np.cos(qx * i); iz += cz * np.sin(qx * i)
        s = 1.0 / np.sqrt(L ** 3); o = 4 * (n - 1)
        out[o] = ry * s; out[o + 1] = iy * s; out[o + 2] = rz * s; out[o + 3] = iz * s
    return out


@njit
def run(L, U, J, V, Kr, Kl, S, Tgen, nw, ngen, seed, nq, TF, NL):
    np.random.seed(seed); quad = 2.0 * (Kr[0, 0, 0] - Kr[1, 0, 0])
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64); wt = np.ones(nw); ET = 0.0
    nob = 8; BL = TF + NL + 1; buf = np.zeros((nw, BL, nob)); filled = 0; Cacc = np.zeros((8, NL + 1, 2)); Ccnt = np.zeros(8); e2acc = 0.0
    NB = 8; Eacc = 0.0; nE = 0; g0 = ngen // 3 + TF + 2; blen = max(1, (ngen - g0) // NB)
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
            for s in range(BL - 1, 0, -1): buf[w, s] = buf[w, s - 1]
            buf[w, 0] = amps(W[w], L)
        filled += 1
        if g >= g0 + NL:
            b = min(NB - 1, (g - g0 - NL) // blen)
            for n in range(NL + 1):
                for w in range(nw):
                    for qi in range(2):
                        o = 4 * qi
                        # y and z polarisations: Re(O*(TF) O(TF+n))
                        cyy = buf[w, TF, o] * buf[w, TF + n, o] + buf[w, TF, o + 1] * buf[w, TF + n, o + 1]
                        czz = buf[w, TF, o + 2] * buf[w, TF + n, o + 2] + buf[w, TF, o + 3] * buf[w, TF + n, o + 3]
                        Cacc[b, n, qi] += 0.5 * (cyy + czz) / nw
            Ccnt[b] += 1; Eacc += ET; nE += 1
            for w in range(nw): e2acc += e2_of(W[w]) / nw
    for b in range(NB): Cacc[b] /= max(Ccnt[b], 1.0)
    return Cacc, Eacc / nE, e2acc / nE


if __name__ == "__main__":
    S = int(sys.argv[1]); U = float(sys.argv[2]); bJ = float(sys.argv[3]); L = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    nw = int(sys.argv[5]) if len(sys.argv) > 5 else 200; ngen = int(sys.argv[6]) if len(sys.argv) > 6 else 800; NL = int(sys.argv[7]) if len(sys.argv) > 7 else 16
    J = 4.0; Tgen = float(sys.argv[8]) if len(sys.argv) > 8 else 0.01; TF = int(sys.argv[9]) if len(sys.argv) > 9 else 100; V = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0; Kr = kernel(L, bJ)
    t0 = time.time(); C, E0, e2 = run(L, U, J, V, Kr, 0.0, S, Tgen, nw, ngen, 311 + 7 * S + L + int(100 * bJ), 2, TF, NL)
    nplaq = 3 * L ** 3; Kp = None if V != 0 else (0.5 * U * e2 / nplaq - E0 / nplaq) / J
    res = dict(S=S, U=U, V=V, b=bJ, L=L, nw=nw, ngen=ngen, Tgen=Tgen, NL=NL, TF=TF, E0_per_plaq=E0 / nplaq, Kp=Kp, q=[]); tau = Tgen * np.arange(NL + 1)
    for qi in range(2):
        q = 2 * np.pi * (qi + 1) / L; k = 2 * np.sin(q / 2); Cm = C[:, :, qi].mean(0); Ce = C[:, :, qi].std(0, ddof=1) / np.sqrt(C.shape[0])
        ST = Cm[0]; om_sma = (0.5 * J * (2 - 2 * np.cos(q)) * Kp / ST) if Kp is not None else float('nan')
        sel = (Cm > 3 * Ce) & (np.arange(NL + 1) >= 1) & (np.arange(NL + 1) <= NL)
        fit = np.polyfit(tau[sel], np.log(Cm[sel]), 1, w=(Cm[sel] / Ce[sel])) if sel.sum() >= 2 else [np.nan]; om = -fit[0]
        loglag = [float(np.log(Cm[n] / Cm[n + 1]) / Tgen) if Cm[n + 1] > 2 * Ce[n + 1] else None for n in range(NL)]
        res["q"].append(dict(q=q, k=k, S_T=float(ST), C=Cm.tolist(), C_err=Ce.tolist(), omega_fit=float(om), omega_SMA=float(om_sma), c=float(om / k), c_SMA=float(om_sma / k),
                             g2=float(k / (2 * ST)), local_omega=loglag, n_fit_points=int(sel.sum())))
    res["seconds"] = time.time() - t0
    json.dump(res, open(os.path.join(ROOT, "data", (f"explore_pass12795_omega_S{S}_U{U}_b{bJ}_L{L}.json" if V == 0 else f"explore_pass12796_omega_S{S}_U{U}_V{V}_b{bJ}_L{L}.json")), "w"), indent=1)
    for d in res["q"]: print(f"q={d['q']:.3f}: S_T={d['S_T']:.4f} g2={d['g2']:.3f} omega_fit={d['omega_fit']:.3f} omega_SMA={d['omega_SMA']:.3f} c={d['c']:.3f} c_SMA={d['c_SMA']:.3f} npts={d['n_fit_points']}", flush=True)
    print("local omega q1:", [None if x is None else round(x, 2) for x in res["q"][0]["local_omega"]], flush=True)
