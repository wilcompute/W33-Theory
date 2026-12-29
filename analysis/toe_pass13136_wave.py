"""Pass 13136a: a law of motion for spin on ordered events (1+1).
Wave on the order: G = C/2 (1 + m^2/(2 rho) C)^-1 (Johnston), F = G G / rho.  Both depend only on sigma = own time squared,
and sigma = 2 N / rho, N = number of events between.  So a derivative is a difference: what does ONE MORE EVENT change?
   spin step:  d-slash F = 2 x-slash dF/d(sigma) = rho x-slash dF/dN ;   electron: S = m G + i rho x-slash dG/dN.
Test 1: dG/dN and dF/dN from the order against the Dirac equation's exact functions.
Test 2 (square root law): two spin steps make the scalar wave,
   (2/rho) sum_z F'(1) F'(2) (sigma - sigma1 - sigma2)  =  (G*F - m^2 F*F) ,   both sides from the order alone.
args: SIDE M SEED"""
import json
import sys

import numpy as np
from scipy.special import j0, j1
from toe_pass13133_cone import net


def study(side, M, seed, mt=10.0):
    R, dt, dx, T, d = net("line", side, M, seed)
    r = np.abs(dx[..., 0])
    rho = M / (side * T)
    m = mt / T
    out = dict(side=side, M=M, seed=seed, mass_times_T=mt)
    for name, C in (("copied", R), ("exact", (dt > 0) & (r <= dt))):
        C = C.astype(float)
        G = 0.5 * np.linalg.solve(np.eye(M) + (m * m / (2 * rho)) * C, C)
        F = G @ G / rho
        N = np.rint(C @ C) * (C > 0)
        z = C > 0
        n = N[z].astype(int)
        top = int(np.quantile(n, 0.995))
        w = np.bincount(n, minlength=top + 1)[: top + 1]
        k = np.arange(top + 1)

        def curve(A):
            y = np.bincount(n, A[z], minlength=top + 1)[: top + 1] / np.maximum(w, 1)
            p = np.polynomial.Chebyshev.fit(k, y, 9, w=np.sqrt(w))
            return p, p.deriv()

        pG, dG = curve(G)
        pF, dF = curve(F)
        s = np.sqrt(2 * k / rho)
        q = np.linspace(0.05, 0.9, 7)
        i = np.clip((q * top).astype(int), 1, top)
        exG = -m * j1(m * s[i]) / (4 * s[i])  # dG/dsigma
        exF = j0(m * s[i]) / 8  # dF/dsigma, F = s J1(ms)/(4m)
        t1 = dict(ms=(m * s[i]).tolist(), dG=(dG(i) * rho / 2).tolist(), dG_exact=exG.tolist(), dF=(dF(i) * rho / 2).tolist(), dF_exact=exF.tolist())
        sig = 2 * N / rho * z
        fs = np.where(z, dF(np.minimum(N, top)) * rho / 2, 0)
        a, b = fs, fs * sig
        L = (2 / rho) * (sig * (a @ a) - b @ a - a @ b) * z
        Q = (G @ F - m * m * (F @ F)) / rho * z
        v = r / np.where(dt > 0, dt, 1)
        rows = []
        for lo, hi in ((0.2, 0.3), (0.35, 0.45), (0.5, 0.6)):
            u = z & (sig > (lo * T) ** 2) & (sig < (hi * T) ** 2)
            rows.append([[float(L[u & g].mean()), float(Q[u & g].mean()), int((u & g).sum())] for g in (v < 0.3, (v >= 0.3) & (v < 0.6), v >= 0.6)])
        u = z & (sig > (0.15 * T) ** 2) & (sig < (0.65 * T) ** 2)
        out[name] = dict(derivative=t1, rows=rows, corr=float(np.corrcoef(L[u], Q[u])[0, 1]), slope=float((L[u] * Q[u]).sum() / (Q[u] ** 2).sum()))
        print(name, "corr %.4f slope %.3f" % (out[name]["corr"], out[name]["slope"]), "\n  ms", np.round(t1["ms"], 1), "\n  dG/exact", np.round(np.array(t1["dG"]) * T, 3), np.round(exG * T, 3), "\n  dF/exact", np.round(t1["dF"], 4), np.round(exF, 4), "\n  two steps / wave (slow, middle, fast)", [[(round(x[0] / x[1], 3)) for x in y] for y in rows], "size", [round(y[0][1] / T**2, 5) for y in rows], flush=True)
    json.dump(out, open(f"data/toe_pass13136_wave_{side}_{seed}.json", "w"), indent=1)


if __name__ == "__main__":
    study(*map(int, sys.argv[1:4]))
