"""Pass 13127b: the balance rule for matter with mass.  Massive fermions in a ball (radial lattice of 13126b, mass +m on one component, -m on the other).
dS = 2 pi sum w [kinetic energy + c * mass energy].  Is c one number, the same for cold (at rest) and warm particles?  The mass energy density is a scalar (minus the trace of the stress), and by Jacobson's argument a scalar
addition only changes the constant that energy conservation then fixes; so any c that depends on ball and mass only leaves Einstein's equation intact."""
import json, numpy as np
from multiprocessing import Pool


def one(j):
    k, N, Rs, Ts, m = j; y = 1 + np.arange(2 * N) / 2; H = np.diag(m * (1. - 2 * (np.arange(2 * N) % 2)))
    for a in range(2 * N - 1): H[a, a + 1] = H[a + 1, a] = (1. if a % 2 else -1.) + k / (2 * (y[a] + .25))
    w, V = np.linalg.eigh(H); out = {}; S = lambda C: (lambda n: float(-(n * np.log(n) + (1 - n) * np.log(1 - n)).sum()))(np.clip(np.linalg.eigvalsh(C), 1e-15, 1 - 1e-15)); g = 2 * abs(k); C0 = (V * (w < 0)) @ V.T
    for T in Ts:
        C = (V / (np.exp(np.clip(w / T, -700, 700)) + 1)) @ V.T; dC = C - C0
        for R in Rs: n = 2 * R; Q = y[n - 1] + .25; W = lambda x: np.maximum(Q * Q - x * x, 0) / (2 * Q); out[R, T] = g * np.array([S(C[:n, :n]) - S(C0[:n, :n]), 2 * np.pi * 2 * (W(y[:n - 1] + .25) * np.diag(H, 1)[:n - 1] * np.diag(dC, 1)[:n - 1]).sum(), 2 * np.pi * (W(y[:n]) * np.diag(H)[:n] * np.diag(dC)[:n]).sum()])
    return out


if __name__ == "__main__":
    Rs, Ts, Ms = (6, 12), (.006, .01, .015), (.01, .02, .04, .08); res = []
    with Pool(4) as p:
        for m in Ms:
            q = p.map(one, [(s * k, 260, Rs, Ts, m * z) for k in range(1, 16) for s, z in ((-1, 1), (-1, -1))], chunksize=1)
            for R in Rs:
                for T in Ts: a = sum(o[R, T] for o in q); res.append(dict(m=m, R=R, mR=m * (R + .5), T=T, dS=float(a[0]), kinetic=float(a[1]), mass=float(a[2]), c=float((a[0] - a[1]) / a[2]), plain_ratio=float(a[0] / (a[1] + a[2])))); print({b: round(v, 5) for b, v in res[-1].items()})
    json.dump(res, open("data/toe_pass13127_mass.json", "w"), indent=1)
