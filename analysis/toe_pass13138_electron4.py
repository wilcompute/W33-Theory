"""Pass 13138b: the electron's wave in 3+1 from the number of events between, without links.
K = wave of mass m = R2 - m^2 R4 + h,  R2, R4: on/at the border of light (plain light waves);  h = sum_{k>=2} (-m^2)^k R_{2k+2},
R_{2j} = sigma^(j-2) / (2^(2j-1) pi (j-1)! (j-2)!),  sigma = c sqrt(V),  V = mean number of events.
For integer s, N!/Gamma(N+1-s) is unbiased; for noninteger s its expectation is
V^s [1-Gamma(-s,V)/Gamma(-s)], with exponentially small large-V bias.
The supplied count table is therefore an asymptotic approximation for fractional
powers, not exactly unbiased at finite V (see analysis/rocky_toe_replays/reciprocal_constraints_20261229/poisson_fractional.md).
The interior table and spin step remain functions of N alone.
Test 1: mean of h(N) at given own time against the exact Bessel function.
Test 2 (law of motion): two spin steps on h make -m^2 g*h with g = h - m^2 R4, known in closed form as a series in R."""
import json
from multiprocessing import Pool

import numpy as np
from scipy.special import gammaln, jv, poch  # noqa: F401
from toe_pass13137_dirac4 import sprinkle

J = 34


def lnR(j):
    return -((2 * j - 1) * np.log(2) + np.log(np.pi) + gammaln(j) + gammaln(j - 1))


def rg(x):  # 1/Gamma with zeros at poles
    from scipy.special import rgamma

    return rgamma(x)


def table(coef, c, top):
    """Gamma-ratio count approximation: exact mean for integer p/2 only."""
    n = np.arange(top + 1)
    out = np.zeros(top + 1)
    for p, a in coef.items():
        s = p / 2
        x = n + 1 - s
        w = np.where(x > 0, np.exp(gammaln(n + 1.0) - gammaln(np.where(x > 0, x, 1))), np.exp(gammaln(n + 1.0)) * rg(np.where(x > 0, 1, x)) if (x <= 0).any() else 0)
        out += a * c**p * w
    return out


def series(m, T):
    """powers of sigma: h, h', and the target -m^2 g*h"""
    h = {k - 1: (-m * m) ** k * np.exp(lnR(k + 1)) for k in range(2, J)}
    dh = {p - 1: p * a for p, a in h.items() if p > 0}
    q = {}
    for k in range(1, J):
        for l in range(2, J):
            j = k + l + 2  # R_{2k+2} * R_{2l+2} = R_{2(k+l+2)}
            if j < J:
                q[j - 2] = q.get(j - 2, 0) - m * m * (-m * m) ** (k + l) * np.exp(lnR(j))
    return h, dh, q


ev = lambda c, s: sum(a * s**p for p, a in c.items())
B = ((0.3, 0.4), (0.45, 0.55), (0.6, 0.75))


def one(a):
    M, seed, m = a
    P = sprinkle(M, np.random.default_rng([M, seed, 38]))
    d = P[None] - P[:, None]
    s = d[..., 0] ** 2 - (d[..., 1:] ** 2).sum(-1)
    C = np.triu(s > 0, 1)
    s = np.where(C, s, 0)
    rho = M * 24 / np.pi
    c = np.sqrt(24 / (np.pi * rho))
    N = np.rint(C.astype(np.float32) @ C.astype(np.float32)).astype(int)
    h, dh, q = series(m, 1)
    top = N.max()
    H = np.where(C, table(h, c, top)[N], 0)
    a1 = np.where(C, table(dh, c, top)[N], 0)
    b1 = np.where(C, table({p + 1: x for p, x in dh.items()}, c, top)[N], 0)
    S = np.where(C, table({1: 1.0}, c, top)[N], 0)
    L = 2 / rho * (S * (a1 @ a1) - b1 @ a1 - a1 @ b1)
    X = np.where(C, ev(q, s), 0)
    Y = np.where(C, ev(h, s), 0)
    t = np.sqrt(s)
    return M, [[float(z[(t > lo) & (t < hi)].sum()) for z in (H, Y, L, X)] for lo, hi in B]


if __name__ == "__main__":
    m = 5.0
    h, dh, q = series(m, 1)
    t = np.array([0.35, 0.5, 0.7, 1.0])
    print("series against Bessel:", ev(h, t * t), -m * jv(1, m * t) / (4 * np.pi * t) + m * m / (8 * np.pi))
    A = [(M, sd, m) for M, n in ((750, 24), (1500, 12), (3000, 6)) for sd in range(n)]
    with Pool(3) as p:
        R = p.map(one, A, chunksize=1)
    res = []
    for M in (750, 1500, 3000):
        Z = np.array([x for k, x in R if k == M])
        S = Z.sum(0)
        f = lambda i, j: (S[:, i] / S[:, j], (Z[..., i] / Z[..., j]).std(0) / np.sqrt(len(Z) - 1))
        w, e = f(0, 1), f(2, 3)
        res.append(dict(M=M, mass_times_time=[m * (a + b) / 2 for a, b in B], wave=w[0].tolist(), wave_err=w[1].tolist(), two_steps=e[0].tolist(), two_err=e[1].tolist()))
        print(M, "wave/exact", np.round(w[0], 3), "+-", np.round(w[1], 3), "two spin steps/exact", np.round(e[0], 3), "+-", np.round(e[1], 3), flush=True)
    json.dump(res, open("../data/toe_pass13138_electron4.json", "w"), indent=1)
