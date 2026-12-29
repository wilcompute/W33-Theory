"""Pass 13133b2: the slices of 13132 in perfectly smooth space, no dice at all.
Space: one direction of length 1 (closed), d-2 directions closed at .6; field without mass.  Only waves with
wave number below K exist ('sharp'), or waves fade out near K ('soft', weight exp(-(k/K)^2) on both the field
and its bracket).  Records between slab |x|<l/2 and the rest, field and momentum at one moment.
K is set by the number of waves n, the same n as the dice worlds use.  Sideways waves split the problem into chains."""
import json

import numpy as np
from numpy.linalg import eigh, eigvals

R = 0.6


def slab(m, K, l, soft, eps):
    """one sideways wave number m: entropy of the slab"""
    kk = 2 * np.pi * np.arange(-4000, 4001)
    w = np.sqrt(kk**2 + m**2)
    w = np.where(w == 0, 1.0, w)  # the constant wave: take unit frequency (as good as absent, checked)
    g = np.exp(-((w / K) ** 2)) if soft else (w <= K).astype(float)
    use = g > 1e-6
    kk, w, g = kk[use], w[use], g[use]
    if len(kk) == 0:
        return 0.0
    n = int(np.clip(8 * l * K / np.pi, 60, 500))
    z, wt = np.polynomial.legendre.leggauss(n)
    x, wt = z * l / 2, wt * l / 2
    F = np.exp(1j * np.outer(x, kk)) * np.sqrt(wt)[:, None]
    C = ((F * g) @ F.conj().T).real
    X = ((F * (g / (2 * w))) @ F.conj().T).real
    P = ((F * (g * w / 2)) @ F.conj().T).real
    c, U = eigh(C)
    q = c > eps
    U = U[:, q] / np.sqrt(c[q])
    nu = np.sqrt(np.maximum(eigvals((U.T @ X @ U) @ (U.T @ P @ U)).real, 0.25 + 1e-12))
    return float(((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)).sum())


def total(d, n, l, soft, eps):
    # number of waves with |k|<K in this box = n
    a = np.arange(-60, 61)
    side = np.sort((2 * np.pi / R * a) ** 2) if d == 3 else np.sort(((2 * np.pi / R) ** 2 * (a[:, None] ** 2 + a[None] ** 2)).ravel())
    long = (2 * np.pi * np.arange(-200, 201)) ** 2
    allk = np.sqrt(np.sort((side[side < 4e5][:, None] + long[None]).ravel()))
    K = allk[n - 1 : n + 1].mean()
    m2, mult = np.unique(np.round(side, 6), return_counts=True)
    top = K * (3 if soft else 1)
    return float(K), sum(c * slab(np.sqrt(m), K, l, soft, eps) for m, c in zip(m2, mult) if np.sqrt(m) <= top)


if __name__ == "__main__":
    out = []
    for d, ns in ((3, (65, 103, 163, 259, 412, 822, 1640)), (4, (117, 198, 333, 560, 942, 2240))):
        for soft in (False, True):
            for eps in (0.1, 0.01):
                row = [total(d, n, 0.4, soft, eps) for n in ns]
                S = np.array([r[1] for r in row])
                step = np.diff(np.log(S)) / np.diff(np.log(ns))
                per = 2 ** (step * (1 - 1 / d))
                out.append(dict(d=d, soft=soft, eps=eps, waves=ns, K=[r[0] for r in row], S=S.tolist(), per_doubling=per.tolist(), edge=2 ** ((d - 2) / d)))
                print(d, "soft" if soft else "sharp", eps, "S", np.round(S, 2), "x per doubling of events", np.round(per, 2), "edge", round(2 ** ((d - 2) / d), 2), flush=True)
    json.dump(out, open("data/toe_pass13133_smooth.json", "w"), indent=1)
