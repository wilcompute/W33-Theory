"""Pass 13138a: hide the floor in 3+1.
A) four lots: a record is later if it is later in FOUR light directions (corners of a tetrahedron), each with its own lot.  Then the order
   is exactly a random scatter in the product of four lines: floor hidden, but own time is (u1 u2 u3 u4)^(1/4), not round.
B) odometer: every message counts its hops in each direction (no address), records carry lots for the place inside the cell, and
   'earlier' is decided from hops + lots by the round rule.  Then the order is exactly that of a random scatter with a round cone.
C) K light directions: how far from round is the cone 'later in all K directions'?
Checks: events between two records at the same own time, for speeds along an axis and along a diagonal, floor cells of size 1,
against a floor without lots (records at the cell corners)."""
import json

import numpy as np

T4 = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / np.sqrt(3)


def between(v, tau, lots, density, r, n):
    """events in the double cone between 0 and tau*(gamma, gamma v), floor of unit cells with a random common offset"""
    g = 1 / np.sqrt(1 - v @ v)
    b = tau * g * np.r_[1, v]
    # box around the double cone, whole cells
    lo, hi = np.zeros(4), np.zeros(4)
    hi[0] = b[0]
    for k in range(3):  # extent of the double cone along axis k
        c, h = b[1 + k] / 2, np.sqrt(b[0] ** 2 - (b[1:] @ b[1:]) + b[1 + k] ** 2) / 2
        lo[1 + k], hi[1 + k] = c - h, c + h
    out = []
    for _ in range(n):
        off = r.random(4)  # where the first record sits in its cell
        a = np.floor(lo + off).astype(int)
        m = np.floor(hi + off).astype(int) - a + 1
        k = r.poisson(density, m) if lots else (r.random(m) < density).astype(int)
        x = np.repeat(np.argwhere(k), k[k > 0], 0) + a  # hops
        x = x + (r.random(x.shape) if lots else 0.5) - off
        y = b - x
        ok = (x[:, 0] > 0) & (y[:, 0] > 0) & (x[:, 0] ** 2 > (x[:, 1:] ** 2).sum(1)) & (y[:, 0] ** 2 > (y[:, 1:] ** 2).sum(1))
        out.append(ok.sum())
    return np.array(out)


def directions(K, r):
    i = np.arange(K) + 0.5
    z, f = 1 - 2 * i / K, np.pi * (1 + 5**0.5) * i
    return np.stack([np.sqrt(1 - z * z) * np.cos(f), np.sqrt(1 - z * z) * np.sin(f), z], 1)


if __name__ == "__main__":
    r = np.random.default_rng(38)
    out = dict(odometer=[], four=[], cone=[])
    tau = 5.0
    ex = np.pi / 24 * tau**4
    for sp in (0, 0.6, 0.9, 0.97):
        for nm, d in (("axis", np.array([1.0, 0, 0])), ("diagonal", np.ones(3) / np.sqrt(3))):
            for lots in (False, True):
                c = between(sp * d, tau, lots, 1.0 if lots else 0.999999, r, 300)
                out["odometer"].append(dict(speed=sp, direction=nm, lots=lots, mean=float(c.mean() / ex), var_over_mean=float(c.var() / c.mean()), err=float(c.std() / np.sqrt(len(c)) / ex)))
                print("lots" if lots else "bare", nm, sp, "events/exact %.3f +- %.3f" % (c.mean() / ex, c.std() / 17.3 / ex), "variance/mean %.3f" % (c.var() / c.mean()), flush=True)
    # A: volume of the four-lot double cone, own time from counts, two speeds, two directions; and longest chains hidden from floor
    for sp in (0, 0.3, 0.6):
        for nm, d in (("corner", T4[0]), ("anticorner", -T4[0]), ("axis", np.array([1.0, 0, 0]))):
            u = 1 - sp * (T4 @ d)
            own = float(np.prod(u) ** 0.25)
            out["four"].append(dict(speed=sp, direction=nm, own_time=own, round=float(np.sqrt(1 - sp * sp))))
    print([(x["speed"], x["direction"], round(x["own_time"], 3), round(x["round"], 3)) for x in out["four"]])
    q = r.normal(size=(200000, 3))
    q /= np.linalg.norm(q, axis=1)[:, None]
    for K in (4, 6, 12, 20, 100, 1000):
        n = {4: T4, 6: np.concatenate([np.eye(3), -np.eye(3)])}.get(K, directions(K, r))
        s = np.concatenate([1 / (p @ n.T).max(1) for p in np.array_split(q, 20)])  # largest speed allowed in each direction
        out["cone"].append(dict(K=K, fastest=float(s.max()), mean=float(s.mean())))
        print("K", K, "top speed: least 1, mean %.4f, most %.4f" % (s.mean(), s.max()), flush=True)
    json.dump(out, open("../data/toe_pass13138_floor4.json", "w"), indent=1)
