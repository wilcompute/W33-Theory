"""Pass 13143d2: exact levels of a hollow in smooth space (Dirac; rest energy 0 inside radius R, m outside), to compare with the floor."""
import json

import numpy as np
from scipy.optimize import brentq
from scipy.special import spherical_jn as j
from scipy.special import spherical_kn as k


def level(l, up, m, R):
    """l = turning of the large part, up: j = l + 1/2"""
    q = l + 1 if up else l - 1

    def F(E):
        c = np.sqrt(m * m - E * E)
        s = 1 if up else -1
        return j(q, E * R) * k(l, c * R) - s * c / (E + m) * k(q, c * R) * j(l, E * R)

    E = np.linspace(0.05, m * 0.999, 4000)
    v = [F(x) for x in E]
    i = next(i for i in range(len(E) - 1) if v[i] * v[i + 1] < 0)
    return brentq(F, E[i], E[i + 1])


if __name__ == "__main__":
    out = []
    for n, R, m in ((4, 1.55, 3.1), (5, 1.95, 2.46), (6, 2.35, 2.04)):
        r = {a: level(l, u, m, R) * R for a, l, u in (("s1/2", 0, 1), ("p3/2", 1, 1), ("p1/2", 1, 0), ("d5/2", 2, 1))}
        out.append(dict(n=n, **r))
        print(n, {a: round(b, 3) for a, b in r.items()})
    json.dump(out, open("../data/toe_pass13143_shells.json", "w"), indent=1)
