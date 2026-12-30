"""Pass 13140c: one speed for all.  N kinds of waves with different speeds c_i on the same floor, that keep changing into each other
(a constant mixing matrix M).  Long waves: kind a = eigenvector U_a of M with rest energy m_a and speed^2 = sum_i |U_ai|^2 c_i^2.
All speeds equal <=> every rest state contains all kinds evenly.  Even mixing (Fourier), random mixing, weak mixing; the change with k."""
import json

import numpy as np


def bands(c, M, k):
    return np.linalg.eigvalsh(M + np.diag(c**2 * k * k))


def slope(c, M, k=1e-3):
    return np.sqrt((bands(c, M, k) - bands(c, M, 0)) / k**2)


if __name__ == "__main__":
    r = np.random.default_rng(40)
    out = []
    for N in (2, 3, 4, 8, 32):
        c = r.uniform(0.7, 1.3, N)
        F = np.exp(2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N) / np.sqrt(N)
        m2 = np.arange(N) + r.uniform(0, 0.5, N)
        Q = np.linalg.qr(r.normal(size=(N, N)))[0]
        W = np.diag(np.arange(N) * 1.0) + 0.1 * (lambda x: x + x.T)(r.normal(size=(N, N)))
        x = dict(N=N, kinds=c.tolist())
        for nm, M in (("even", F @ np.diag(m2) @ F.conj().T), ("random", Q @ np.diag(m2) @ Q.T), ("weak", W)):
            s = slope(c, M)
            x[nm] = float(np.ptp(s) / s.mean())
            x[nm + "_k"] = [float(np.ptp(np.sqrt(np.maximum(bands(c, M, k) - bands(c, M, 0), 0) / k**2)) / s.mean()) for k in (0.03, 0.1, 0.3)]
        x["before"] = float(np.ptp(c) / c.mean())
        out.append(x)
        print({k: (np.round(v, 7).tolist() if k != "kinds" else 0) for k, v in x.items()}, flush=True)
    json.dump(out, open("../data/toe_pass13140_speed.json", "w"), indent=1)
