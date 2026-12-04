r"""Pass 12794 (5): static charges on the qutrit-link photon -- an independent measurement of the emergent coupling.
Walkers start from a +1 flux string along x from site 0 to site r (charges +1 at 0, -1 at r); plaquette flips preserve Gauss's law, so the
charges are static.  For a free lattice photon with electric coefficient U_eff (H = (U_eff/2) sum E^2 + ...), the static-pair energy is
E(r) - E(0) = U_eff [G(0) - G(r)], G = lattice Green's function of the 3D Laplacian (G(r) -> 1/(4 pi r)), so U_eff follows from E(r), and with
g^2 from the transverse structure factor (Pass 12793), the photon speed c = U_eff / g^2 (compare: single-mode upper bound c_SMA).
Uses the photon-Jastrow GFMC of explore_pass12793_jastrow.py.  usage: py -3 analysis/explore_pass12794_coulomb.py S U b r [L] [nw] [ngen] [seed]"""
import json, os, sys, time, importlib.util
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("jas", os.path.join(HERE, "explore_pass12793_jastrow.py")); jas = importlib.util.module_from_spec(spec); spec.loader.exec_module(jas)
kernel, rates, apply, e2_of, build_phi = jas.kernel, jas.rates, jas.apply, jas.e2_of, jas.build_phi


@njit
def run(L, U, J, Kr, S, Tgen, nw, ngen, seed, r):
    np.random.seed(seed); quad = 2.0 * (Kr[0, 0, 0] - Kr[1, 0, 0])
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64)
    for w in range(nw):
        for x in range(r): W[w, x, 0, 0, 0] = 1
    wt = np.ones(nw); ET = 0.0; NB = 8; Eb = np.zeros(NB); nb = np.zeros(NB); g0 = ngen // 3; blen = max(1, (ngen - g0) // NB)
    Esum = 0.0
    for g in range(ngen):
        Eg = 0.0; wg = 0.0
        for w in range(nw):
            e = W[w]; t = 0.0; phi = build_phi(e, Kr, L)
            while True:
                fl, rr, asum = rates(e, phi, L, J, 0.0, quad, S); Gs = rr.sum(); El = 0.5 * U * e2_of(e) - Gs
                dt = -np.log(np.random.random()) / Gs if Gs > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * Gs; a = 0.0
                for k in range(len(rr)):
                    a += rr[k]
                    if u <= a:
                        apply(e, phi, Kr, fl[k], L); break
            fl, rr, asum = rates(e, phi, L, J, 0.0, quad, S); El = 0.5 * U * e2_of(e) - rr.sum(); Eg += wt[w] * El; wg += wt[w]
        ET = Eg / wg
        cw = np.cumsum(wt / wt.sum()); newW = np.zeros_like(W)
        for w in range(nw):
            u = (w + np.random.random()) / nw; k = 0
            while cw[k] < u and k < nw - 1: k += 1
            newW[w] = W[k]
        W = newW; wt = np.ones(nw)
        if g >= g0:
            b = min(NB - 1, (g - g0) // blen); Eb[b] += ET; nb[b] += 1
    return Eb / nb


def greens(L):
    k = 2 * np.pi * np.fft.fftfreq(L); kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    lap = 4 * (np.sin(kx / 2) ** 2 + np.sin(ky / 2) ** 2 + np.sin(kz / 2) ** 2); inv = np.zeros_like(lap); inv[lap > 0] = 1 / lap[lap > 0]
    return np.real(np.fft.ifftn(inv))                  # periodic Green's function (zero mode removed)


if __name__ == "__main__":
    S = int(sys.argv[1]); U = float(sys.argv[2]); b = float(sys.argv[3]); r = int(sys.argv[4]); L = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    nw = int(sys.argv[6]) if len(sys.argv) > 6 else 200; ngen = int(sys.argv[7]) if len(sys.argv) > 7 else 600; seed = int(sys.argv[8]) if len(sys.argv) > 8 else 1
    t0 = time.time(); Eb = run(L, U, 4.0, kernel(L, b), S, 0.05, nw, ngen, 1000 * seed + 17 * r + S, r)
    G = greens(L)
    res = dict(S=S, U=U, b=b, r=r, L=L, nw=nw, ngen=ngen, seed=seed, E_total=float(Eb.mean()), E_err=float(Eb.std(ddof=1) / np.sqrt(len(Eb))),
               G0_minus_Gr=float(2 * (G[0, 0, 0] - G[r % L, 0, 0])), seconds=time.time() - t0)
    path = os.path.join(ROOT, "data", f"explore_pass12794_coulomb_S{S}_U{U}_r{r}_L{L}_s{seed}.json"); json.dump(res, open(path, "w"), indent=1)
    print(json.dumps(res), flush=True)
