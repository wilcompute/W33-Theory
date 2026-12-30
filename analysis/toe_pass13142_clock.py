"""Pass 13142e: which clock?  1) three letters with one step forward (amplitude b exp(i x)) and one back: rest energies a + 2 b cos(x + 120 k).
With x = 0 two are equal; three different masses need the arrow.  The three charged leptons: sqrt(m) of this form (Koide, Brannen; known).
2) equal shares against measured shares: neutrinos and quarks.  3) groups: which finite groups give equal shares for ALL resting forms of a
wave on the group's letters?  Regular mixing by group multiplication with random numbers, spread of long wave speeds."""
import json
from itertools import permutations

import numpy as np


def shares(M):
    e, U = np.linalg.eigh(M)
    return e, abs(U) ** 2


if __name__ == "__main__":
    out = {}
    m = np.array([0.51099895, 105.6583755, 1776.93])  # MeV
    s = np.sqrt(m)
    out["koide"] = float(m.sum() / s.sum() ** 2)
    a = s.mean()
    z = (s * np.exp(2j * np.pi * np.arange(3) / 3)).sum() / 3  # tone on the clock
    out["ratio"], out["arrow_angle"] = float(2 * abs(z) / a), float(np.angle(z))
    x = min((abs(((np.angle((s[list(p)] * np.exp(2j * np.pi * np.arange(3) / 3)).sum())) + np.pi / 3) % (2 * np.pi / 3) - np.pi / 3) for p in permutations(range(3))))
    out["arrow"] = float(x)
    print("leptons: sum m / (sum sqrt m)^2 = %.6f (2/3), step/rest %.5f (sqrt2 = 1.41421), arrow angle %.4f" % (out["koide"], out["ratio"], x))
    s12, s13, s23 = 0.307, 0.0220, 0.55  # sin^2, NuFIT / PDG central values (rounded)
    c12, c13 = 1 - s12, 1 - s13
    ue = [c12 * c13, s12 * c13, s13]
    out["neutrino_e_row"] = ue
    out["quark_u_row"] = [0.97435**2, 0.22501**2, 0.00373**2]
    print("shares of the electron kind in the three neutrinos", np.round(ue, 3), " quarks", np.round(out["quark_u_row"], 4), " equal shares would be .333 each")
    r = np.random.default_rng(42)
    groups = {}
    cyc = lambda n: ([(i,) for i in range(n)], lambda g, h: ((g[0] + h[0]) % n,))
    groups["Z3"], groups["Z6"], groups["Z7"] = cyc(3), cyc(6), cyc(7)
    S3 = list(permutations(range(3)))
    groups["S3"] = (S3, lambda g, h: tuple(g[i] for i in h))
    # quaternion group and Heisenberg group of one three-letter clock (order 27)
    q = [(s, i) for s in (1, -1) for i in range(4)]
    tab = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2), (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}

    def qm(g, h):
        s = g[0] * h[0]
        if g[1] == 0 or h[1] == 0:
            return (s, g[1] + h[1])
        if g[1] == h[1]:
            return (-s, 0)
        t = tab[(g[1], h[1])]
        return (s * t[0], t[1])

    groups["Q8"] = (q, qm)
    H = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    groups["Heisenberg27"] = (H, lambda g, h: ((g[0] + h[0]) % 3, (g[1] + h[1]) % 3, (g[2] + h[2] + g[0] * h[1]) % 3))
    out["groups"] = []
    from toe_pass13141_shares import spread

    for nm, (G, mul) in groups.items():
        n = len(G)
        ix = {g: i for i, g in enumerate(G)}
        L = []
        for g in G:
            P = np.zeros((n, n))
            for h in G:
                P[ix[mul(g, h)], ix[h]] = 1
            L.append(P)
        res, inside = [], []
        for t in range(5):
            z = r.normal(size=n) + 1j * r.normal(size=n)
            M = sum(a * P for a, P in zip(z, L))
            M = M + M.conj().T
            c = r.uniform(0.7, 1.3, n)
            res.append(spread(c, M))
            e = np.linalg.eigvalsh(M)
            inside.append(len(set(np.round(e, 7))))
        ab = all(mul(g, h) == mul(h, g) for g in G for h in G)
        out["groups"].append(dict(group=nm, order=n, abelian=ab, spread=[float(x) for x in res], levels=inside[0]))
        print(nm, n, "order does not matter" if ab else "order matters", "speed spread", np.round(res, 4), "different rest energies", inside[0])
    json.dump(out, open("../data/toe_pass13142_clock.json", "w"), indent=1)
