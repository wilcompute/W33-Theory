"""Pass 13141d: copies of the electron and light.  A15 floor, wave on texts, pairs, trios, families (13140), Bloch waves.
1) eight slow forms: do the copies stay together?  splitting ~ k^2.  2) any weights that respect the floor split the resting wave into
1+3+3+1, never into two electrons with different mass (2+2+2+2).  3) make texts and families heavy: what is left is light."""
import json

import numpy as np
from toe_pass13140_cell import cell
from toe_pass13140_spin import build

if __name__ == "__main__":
    a, b, c = 0.8660254, 0.31839, 0.18905
    w = [1 / a, 1 / b, 1 / c]
    out = dict(copies=[], light=[])
    u = np.array([1, 2, 3]) / 14**0.5

    def ham(k, mass=(0, 0, 0, 0), extra=None):
        d, mid = build("A15", (1, 1, 1), k=k)
        d = [w[i] * x.toarray() for i, x in enumerate(d)]
        n = [d[0].shape[1], *(x.shape[0] for x in d)]
        o = np.cumsum([0, *n])
        H = np.zeros((o[4], o[4]), complex)
        for i in range(3):
            H[o[i + 1] : o[i + 2], o[i] : o[i + 1]] = d[i]
            H[o[i] : o[i + 1], o[i + 1] : o[i + 2]] = d[i].conj().T
        for i in range(4):
            H[range(o[i], o[i + 1]), range(o[i], o[i + 1])] = mass[i]
        return H, n

    for k in (0.4, 0.2, 0.1, 0.05):
        e = np.linalg.eigvalsh(ham(k * u, (0.3, -0.3, 0.3, -0.3))[0])
        s = np.sort(e[np.argsort(abs(abs(e) - (0.09 + k * k) ** 0.5))[:8]])
        x = dict(k=k, levels=s.tolist(), expected=(0.09 + k * k) ** 0.5, split=float(np.ptp(s[4:]) / k), pairs=[float(s[5] - s[4]), float(s[7] - s[6])])
        out["copies"].append(x)
        print(k, s.round(5).tolist(), "expected", round(x["expected"], 5), "split/k %.5f" % x["split"])
    r = np.random.default_rng(1)
    H, n = ham(0 * u)
    from collections import Counter

    for t in range(3):
        m = r.uniform(-0.2, 0.2, 4)
        e = np.linalg.eigvalsh(ham(0 * u, m)[0])
        g = Counter(np.round(e, 7))
        slow = {float(k): v for k, v in g.items() if min(abs(k - m)) < 1e-6}
        print("masses", m.round(3), "resting forms", {round(k, 3): v for k, v in slow.items()})
        out.setdefault("rest", []).append(dict(masses=m.tolist(), forms=[[k, v] for k, v in slow.items()]))
    for M in (0.0, 1.0, 10.0, 1000.0):
        k = 0.05
        e = np.linalg.eigvalsh(ham(k * u, (M, 0, 0, -M))[0])
        s = np.sort(e[np.argsort(abs(e))[:8]]) / k
        out["light"].append(dict(M=M, speed_levels=s.tolist()))
        print("texts and families heavy", M, "levels / k", s.round(4).tolist())
    json.dump(out, open("../data/toe_pass13141_copies.json", "w"), indent=1)
