"""Pass 13137b: the spin step in 3+1.  N ~ tau^D, so for every wave F that depends on own time only:
   d-slash F = 2 x-slash dF/dsigma = D * (x-slash/sigma) * N dF/dN      (D = 2 gives 13136; here D = 4)
Waves from links only (Johnston): R2 = a L, a = sqrt(rho)/(2 pi sqrt 6);  R2k = R2^k / rho^(k-1).  They converge slowly.
Improved: R2 = sum_i a_i (pairs with exactly i events between), i < n, a_i chosen so that the smear of the light cone has the right
weight and vanishing moments 1..n-1 in sigma:  sum_i a_i Gamma(i+(k+1)/2)/i! = 0 for k = 1..n-1 (n = 1 is Johnston's wave).
Test 0 (whole counts only): F = R8 = C C/(64 pi^2 rho) = N/(64 pi^2 rho); two spin steps on it make R14 = sigma^5/(2^13 pi 6! 5!).
Test 1 (square root law): two spin steps on R6 make R10:  (1/rho) sum_z 4 F'F' z.(x-z) = R10.  Exact: s^3/(73728 pi).
Test 2: the massive wave's inside part, change per event, against the Dirac equation:  g = -m J1(m tau)/(4 pi tau).
args: M SEED LAYERS"""
import json
import sys
import time

import numpy as np
from scipy.linalg import solve_triangular
from scipy.special import jv


def sprinkle(M, r):
    P = np.zeros((0, 4))
    while len(P) < M:
        x = r.random((8 * M, 4)) * [1, 1, 1, 1] - [0, 0.5, 0.5, 0.5]
        R = np.linalg.norm(x[:, 1:], axis=1)
        P = np.concatenate([P, x[(R < x[:, 0]) & (R < 1 - x[:, 0])]])
    P = P[:M]
    return P[np.argsort(P[:, 0])]


def weights(n, rho):
    from scipy.special import gamma

    A = np.array([[gamma(i + (k + 1) / 2) / gamma(i + 1) for i in range(n)] for k in range(n)])
    return np.linalg.solve(A, np.eye(n)[0]) * np.sqrt(rho / 24) / np.sqrt(np.pi) * 1.0 * np.sqrt(np.pi) * np.sqrt(np.pi) / np.pi


def study(M, seed, layers=1, m=7.0):
    t0 = time.time()
    r = np.random.default_rng([M, seed])
    P = sprinkle(M, r).astype(np.float32)
    s = sum((1 if k == 0 else -1) * (P[None, :, k] - P[:, None, k]) ** 2 for k in range(4))
    C = np.triu(s > 0, 1).astype(np.float32)
    rho = M * 24 / np.pi
    N = np.rint(C @ C) * C
    A = np.zeros((M, M), np.float32)
    for i, a in enumerate(weights(layers, rho)):
        A[(C > 0) & (N == i)] = a
    A2 = A @ A / rho
    F = A2 @ A / rho
    R10 = F @ A2 / rho
    K = solve_triangular((np.eye(M, dtype=np.float32) + m * m / rho * A).T, A.T, lower=True, check_finite=False).T - A
    z = (C > 0) & (N > 0)
    n = N[z].astype(int)
    top = int(np.quantile(n, 0.997))
    w = np.bincount(n, minlength=top + 1)[: top + 1]
    k = np.arange(top + 1)
    q = np.sqrt(k)  # sigma ~ sqrt(N)

    def curve(B, deg):
        y = np.bincount(n, B[z], minlength=top + 1)[: top + 1] / np.maximum(w, 1)
        p = np.polynomial.Chebyshev.fit(q, y, deg, w=np.sqrt(w))
        c = p(np.sqrt(np.arange(top + 2)))
        return c[:-1], np.diff(c)  # value and change per ONE more event

    sg = lambda N: np.sqrt(24 * N / (np.pi * rho))
    f, df = curve(F, 4)
    kk = np.maximum(k, 1)
    # F'(sigma) = 2 N dF/dN / sigma
    fp = 2 * kk * df / sg(kk)
    S = sg(N) * z
    e8 = np.where(z, 2 * N / np.maximum(S, 1e-9), 0).astype(np.float32) / np.float32(64 * np.pi**2 * rho)  # F' = 2 N (dF/dN) / sigma, dF/dN = 1/(64 pi^2 rho)
    b8 = e8 * S.astype(np.float32)
    L8 = 2 / rho * (S * (e8 @ e8) - b8 @ e8 - e8 @ b8)
    R14 = (N / (64 * np.pi**2 * rho)).astype(np.float32) @ (C / np.float32(8 * np.pi)) @ A / rho**2
    a = np.where(z, fp[np.minimum(N, top).astype(int)], 0).astype(np.float32)
    b = a * S.astype(np.float32)
    L = 2 / rho * (S * (a @ a) - b @ a - a @ b)
    rows = []
    for lo, hi in ((0.3, 0.4), (0.45, 0.55), (0.6, 0.75)):
        u = z & (S > lo**2) & (S < hi**2)
        ex = float((s[u] ** 3).mean() / (73728 * np.pi))
        x14 = float((s[u].astype(float) ** 5).mean() / (2**13 * np.pi * 86400))
        v = np.sqrt(np.maximum(0, 1 - s[u] / np.maximum((P[None, :, 0] - P[:, None, 0])[u] ** 2, 1e-12)))
        sp = [float(L8[u][g].mean() / ((s[u][g].astype(float) ** 5).mean() / (2**13 * np.pi * 86400))) for g in (v < 0.35, (v >= 0.35) & (v < 0.55), v >= 0.55)]
        rows.append(dict(counts_two_steps=float(L8[u].mean()) / x14, by_speed=sp, counts_wave=float(R14[u].mean()) / x14, corr=float(np.corrcoef(L8[u], R14[u])[0, 1]), tau=[lo, hi], pairs=int(u.sum()), two_steps=float(L[u].mean()), wave=float(R10[u].mean()), exact=ex))
    g, dg = curve(K, 6)
    i = np.clip((np.linspace(0.12, 0.85, 7) ** 2 * top).astype(int), 1, top)
    tau = np.sqrt(sg(i))
    D = dict(m_tau=(m * tau).tolist(), g=g[i].tolist(), g_exact=(-m * jv(1, m * tau) / (4 * np.pi * tau)).tolist(), dg=(2 * i * dg[i] / sg(i)).tolist(), dg_exact=(m * m * jv(2, m * tau) / (8 * np.pi * tau**2)).tolist())
    out = dict(M=M, layers=layers, seed=seed, m=m, F_slope=float((fp[top // 4 : top // 2]).mean() * 64 * np.pi), rows=rows, wave=D)
    json.dump(out, open(f"../data/toe_pass13137_dirac4_{M}_{seed}_{layers}.json", "w"), indent=1)
    print(M, seed, "layers", layers, "%.0fs" % (time.time() - t0), "F' x 64 pi (1)", round(out["F_slope"], 3), "| COUNTS two steps/exact", [round(x["counts_two_steps"], 3) for x in rows], "by speed", np.round([x["by_speed"] for x in rows], 3).tolist(), "wave/exact", [round(x["counts_wave"], 3) for x in rows], "corr", [round(x["corr"], 4) for x in rows], "| two steps/wave", [round(x["two_steps"] / x["wave"], 3) for x in rows], "two steps/exact", [round(x["two_steps"] / x["exact"], 3) for x in rows], "wave/exact", [round(x["wave"] / x["exact"], 3) for x in rows])
    for x, y in D.items():
        print("   ", x, np.round(y, 3))


if __name__ == "__main__":
    study(*map(int, sys.argv[1:4]))
