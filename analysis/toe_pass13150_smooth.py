"""Pass 13150a3: control for sum.py: the same balls, same way to measure distance, but in the smooth bumpy space (surface = growth of volume per distance).
How far is the simple law 1 - R r^2/30 from the exact surface for balls of this size?  usage: smooth.py AMP"""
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
sizes = [60, 120, 240, 480, 900]
C = rng.random((240, 3))
res = np.zeros((len(C), 5, 2))
g = (np.arange(-24, 25) + 0.0) / 24
Y0 = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
Y0 = Y0[np.linalg.norm(Y0, axis=1) < 1]
for c, x in enumerate(C):
    for z, n in enumerate(sizes):
        r = (3 * n / 4 / np.pi) ** (1 / 3) * s
        W = 1.45 * r / ps(x) ** 2
        y = Y0 * W + rng.random(3) * W / 24
        D = np.linalg.norm(y, axis=1) * (ps(x) ** 2 + 4 * ps(x + y / 2) ** 2 + ps(x + y) ** 2) / 6
        o = np.argsort(D)
        v = np.cumsum(ps(x + y[o]) ** 6) * (W / 24) ** 3 / s**3
        a, b = np.searchsorted(v, [0.8 * n, 1.2 * n])
        # distance as a smooth function of volume^(1/3) near n
        k = slice(a, b, 5)
        f = np.polyfit(v[k] - n, D[o][k] / s, 3)
        res[c, z] = 1 / f[2], cur(x + y[o][: np.searchsorted(v, n)]).mean() * s * s
out = dict(amp=amp, rows=[])
for z, n in enumerate(sizes):
    r = (3 * n / 4 / np.pi) ** (1 / 3)
    f = np.linalg.lstsq(np.stack([np.ones(len(C)), res[:, z, 1] * r * r / 30], 1), res[:, z, 0], rcond=None)[0]
    out["rows"].append(dict(texts=n, surface=float(f[0] / 4 / np.pi / r**2), slope=float(-f[1] / f[0])))
    print(out["rows"][-1])
json.dump(out, open(f"../data/toe_pass13150_smooth_{amp}.json", "w"), indent=1)
