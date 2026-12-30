"""Pass 13151d2: the yardstick of 13150 checked.  smooth.py took surface = growth of content per distance; that is right only if the distance is exact,
but balls are chosen with a straight-path distance.  Here the surface of the same balls is measured directly: edge of the ball in 1200 directions, area
from metric psi^4, slope of the edge included.   usage: area.py AMP SIZES"""
import json
import sys

import numpy as np

amp = float(sys.argv[1])
rng = np.random.default_rng(5)
q = 2 * np.pi
ps = lambda x: 1 + amp * np.cos(q * x).sum(-1) / 3
cur = lambda x: 8 * q * q * amp * np.cos(q * x).sum(-1) / 3 / ps(x) ** 5
M = 16000
s = (np.mean(ps(rng.random((400000, 3))) ** 6) / M) ** (1 / 3)
xi, wi = np.polynomial.legendre.leggauss(14)
nf = 28
phi = 2 * np.pi * np.arange(nf) / nf
ct, ph = np.repeat(xi, nf), np.tile(phi, 14)
om = np.repeat(wi, nf) * 2 * np.pi / nf
st = np.sqrt(1 - ct**2)
U = np.stack([st * np.cos(ph), st * np.sin(ph), ct], 1)
gx, gw = np.polynomial.legendre.leggauss(12)
gx, gw = (gx + 1) / 2, gw / 2


def dist(x, y):
    return np.linalg.norm(y, axis=-1) * (ps(x) ** 2 + 4 * ps(x + y / 2) ** 2 + ps(x + y) ** 2) / 6


def edge(x, r, u):
    t = r / ps(x) ** 2 * np.ones(u.shape[:-1])
    for _ in range(30):
        t = t * r / dist(x, t[..., None] * u)
    return t


def ball(x, r):
    t = edge(x, r, U)
    h = 1e-4
    a = np.stack([ct * np.cos(ph), ct * np.sin(ph), -st], 1)
    b = np.stack([-np.sin(ph), np.cos(ph), 0 * ph], 1)
    g = 0
    for v in (a, b):
        p, m = (U + z * v for z in (h, -h))
        p, m = p / np.linalg.norm(p, axis=1)[:, None], m / np.linalg.norm(m, axis=1)[:, None]
        g = g + ((edge(x, r, p) - edge(x, r, m)) / 2 / h) ** 2
    A = (om * ps(x + t[:, None] * U) ** 4 * t**2 * np.sqrt(1 + g / t**2)).sum()
    Y = x + (t[:, None] * gx)[..., None] * U[:, None]
    w = om[:, None] * gw * t[:, None] ** 3 * gx**2 * ps(Y) ** 6
    return A, w.sum(), (w * cur(Y)).sum() / w.sum()


C = rng.random((160, 3))
out = dict(amp=amp, rows=[])
for n in [int(v) for v in sys.argv[2].split(",")]:
    res = []
    for x in C:
        r0 = (3 * n / 4 / np.pi) ** (1 / 3) * s
        a, b = 0.8 * r0, 1.25 * r0
        for _ in range(9):  # content n s^3
            c = (a + b) / 2 if _ == 0 else c * (n * s**3 / V) ** (1 / 3)
            A, V, R = ball(x, c)
        res.append((A / s**2, R * s * s, V / s**3))
    res = np.array(res)
    r = (3 * n / 4 / np.pi) ** (1 / 3)
    assert abs(res[:, 2] - n).max() < 1e-3 * n
    f = np.linalg.lstsq(np.stack([np.ones(len(C)), res[:, 1] * r * r / 30], 1), res[:, 0], rcond=None)[0]
    out["rows"].append(dict(texts=n, surface=float(f[0] / 4 / np.pi / r**2), slope=float(-f[1] / f[0])))
    print(out["rows"][-1], flush=True)
json.dump(out, open(f"../data/toe_pass13151_area_{amp}_{sys.argv[2]}.json", "w"), indent=1)
