"""Pass 13160e: is light dark exactly where the parallel track's curved star with matter (Life L1336) is a solution?
Star: five texts at mutual distance 1, one text inside, joined to all five (squared lengths s_i); four fields without mass, value at the five texts = their places.
Written again from the angles alone (not their code).  Phase of light around everything = sigma x (sum of area x missing angle, with outer angles) + k x field energy;  brightness of a loop i = d(phase)/d(s_i);  darkness wanted: all zero.
Then: how much matter can the star carry (largest k), and are there places where the TOTAL brightness is least but not zero (false darkness, cf. L1141)?"""
import itertools as it
import json

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import brentq, least_squares, minimize

P = null_space(np.ones((1, 5))) / np.sqrt(2)
H = 1e-24


def phase(s, k, sigma=-1):
    """complex-safe: total phase; blocks = inner text 5 + four of the outer ones"""
    L = np.ones((6, 6), dtype=np.result_type(s, float)) - np.eye(6)
    L[5, :5] = L[:5, 5] = s
    ang, energy, stiff, pull = {}, 0, 0, 0
    parts = []
    for w in range(5):
        v = [i for i in range(5) if i != w] + [5]
        d = L[np.ix_(v, v)]
        G = (d[:4, 4:5] + d[4:5, :4] - d[:4, :4]) / 2
        vol = np.sqrt(np.linalg.det(G)) / 24
        g = np.zeros((5, 5), dtype=G.dtype)  # gradients of the five corner functions
        g[:4, :4] = np.linalg.inv(G)
        g[4, :4] = -g[:4, :4].sum(0)
        g[:, 4] = -g[:, :4].sum(1)
        for a, b in it.combinations(range(5), 2):
            tri = tuple(sorted(v[c] for c in range(5) if c not in (a, b)))
            ang.setdefault(tri, []).append(np.arccos(-g[a, b] / np.sqrt(g[a, a] * g[b, b])))
        u = P[v[:4]]
        parts.append((g * vol, u))
        stiff = stiff + g[4, 4] * vol
        pull = pull + (g[4, :4] * vol) @ u
    phi = -pull / stiff
    for q, u in parts:
        z = np.concatenate([u.astype(q.dtype), phi[None]])
        energy = energy + (z * (q @ z)).sum() / 2
    S = 0
    for (a, b, c), t in ang.items():
        x, y, z = L[a, b], L[a, c], L[b, c]
        area = np.sqrt(2 * x * y + 2 * y * z + 2 * x * z - x * x - y * y - z * z) / 4
        S = S + area * ((2 if c == 5 else 1) * np.pi - sum(t))
    return sigma * S + k * energy


def bright(s, k, sigma=-1):
    return np.array([phase(s + 1j * H * e, k, sigma).imag / H for e in np.eye(5)])


if __name__ == "__main__":
    out = {}
    c1 = 0.00172875755
    out["their_solution"] = [float(abs(bright(np.full(5, 0.4 + c1), 1.0)).max()), float(abs(bright(np.full(5, 0.4), 1.0)).max()), float(abs(bright(np.full(5, 0.4 + 2 * c1), 1.0)).max())]
    f = lambda c, k: bright(np.full(5, 0.4 + c), k).sum()
    out["own_c_at_1"] = brentq(f, -0.005, 0.02, args=(1.0,), xtol=1e-15)
    # largest load: k(c) on symmetric solutions
    cs = np.r_[np.linspace(1e-4, 0.1, 20), np.geomspace(0.12, 1e3, 40)]
    ks = [-bright(np.full(5, 0.4 + c), 0.0).sum() / (bright(np.full(5, 0.4 + c), 1.0) - bright(np.full(5, 0.4 + c), 0.0)).sum() for c in cs]
    z = int(np.argmax(ks))
    out["load"] = [[float(cs[i]), float(ks[i])] for i in range(60)]
    out["largest_load"] = [float(cs[z]), float(ks[z])]
    # false darkness
    rng, found = np.random.default_rng(1), []
    for n in range(12):
        s0 = 0.4 + rng.uniform(0, 0.5) + rng.uniform(-0.1, 0.1, 5) * rng.uniform()
        try:
            r = least_squares(lambda s: bright(s, 1.0), s0, xtol=1e-14, ftol=1e-13, gtol=1e-13, max_nfev=60, bounds=(0.2, 5))
        except Exception:
            continue
        if np.isfinite(r.cost):
            found.append([float(np.sqrt(2 * r.cost)), float(r.optimality), *np.sort(r.x).round(5).tolist()])
    found.sort()
    out["ends"] = found
    print(json.dumps({k: v for k, v in out.items() if k != "ends"}))
    for q in found[:: max(1, len(found) // 12)]:
        print(q)
    json.dump(out, open("../data/toe_pass13160_star.json", "w"), indent=1)
