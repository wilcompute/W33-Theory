"""Pass 13150d: a round world of blocks (600-cell, 120 texts, 600 families) that grows, law of angles in four dimensions, resting matter M on the texts and
an even push L.  Between two ticks each family is a frustum.  Changing the tick height only (Schlaefli: angle changes drop out) gives per tick
  720 l d / sqrt(1 - m'^2) = 8 pi M / sqrt(1 - R'^2) + L 600 V,   d = 2 pi - 5 th,   cos th = (1/3 + r'^2) / (1 - r'^2),
r, m, R = radius to face, edge middle, corner of a family, V = its volume.  (Collins, Williams 1973 did this first.)  Smooth: a'^2 = 8 pi rho a^2 / 3 +
L a^2 / 3 - 1 with 2 pi^2 a^3 = 600 V.  usage: grow.py"""
import json

import numpy as np
from scipy.optimize import brentq

r, m, R, V = 1 / (2 * 6**0.5), 1 / (2 * 2**0.5), 6**0.5 / 4, 1 / (6 * 2**0.5)
A = (600 * V / 2 / np.pi**2) ** (1 / 3)  # smooth size for edge 1


def left(v):
    d = 2 * np.pi - 5 * np.arccos((1 / 3 + (r * v) ** 2) / (1 - (r * v) ** 2))
    return 720 * d / np.sqrt(1 - (m * v) ** 2)


if __name__ == "__main__":
    out = dict(rows=[])
    # push and matter such that the smooth world rests at size 1: 8 pi rho = 2, L = 1
    for name, L, M8 in (("matter and push", 1.0, 2 * 2 * np.pi**2), ("push only", 3.0, 0.0), ("matter only", 0.0, 3 * 2 * np.pi**2 * 10)):
        for a in (1.05, 1.2, 1.5, 2, 3, 4, 6, 8):
            l = a / A
            f = lambda v: l * left(v) - M8 / np.sqrt(1 - (R * v) ** 2) - L * 600 * V * l**3
            s2 = M8 / (2 * np.pi**2 * a) / 3 + L * a * a / 3 - 1
            vm = min((1 - 1e-12) / R, np.sqrt((2 / 3) / 2) / r)  # corners slower than light
            x = np.linspace(0, vm, 4001)
            y = np.array([f(q) for q in x])
            k = np.where(np.sign(y[1:]) != np.sign(y[:-1]))[0]
            v = brentq(f, x[k[0]], x[k[0] + 1]) if len(k) else None
            out["rows"].append(dict(world=name, size=a, edge=l, speed=None if v is None else v * A, smooth=float(np.sqrt(s2)) if s2 > 0 else None, corner_speed=None if v is None else v * R, corner_speed_smooth=float(np.sqrt(max(s2, 0)) / A * R)))
            print(out["rows"][-1])
    json.dump(out, open("../data/toe_pass13150_grow.json", "w"), indent=1)
