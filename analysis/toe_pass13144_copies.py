"""Pass 13144e: are the two copies like proton and neutron?  Long waves of the A15 floor: the four equal levels split a little; how fast does the
split vanish for long waves?  (relative split ~ k^p)"""
import json

import numpy as np
from toe_pass13140_spin import build

if __name__ == "__main__":
    w = [1 / 0.8660254037844, None, None]
    out = {}
    from toe_pass13140_spin import speeds

    a, b, _, c = speeds("A15")
    w = [1 / a, 1 / b, 1 / c]
    for u in ((1, 0, 0), (1, 1, 1), (1, 2, 3)):
        v = np.array(u) / np.linalg.norm(u)
        rows = []
        for k in (0.8, 0.4, 0.2, 0.1):
            d, _ = build("A15", (1, 1, 1), k=k * v)
            g = [w[i] * d[i].toarray() for i in range(3)]
            n = [g[0].shape[1], g[0].shape[0], g[1].shape[0], g[2].shape[0]]
            o = np.cumsum([0, *n])
            H = np.zeros((o[4], o[4]), complex)
            for i in range(3):
                H[o[i + 1] : o[i + 2], o[i] : o[i + 1]] = g[i]
            e = np.linalg.eigvalsh(H + H.conj().T)
            e = np.sort(e[e > 0])[:4]
            rows.append([k, float((e.max() - e.min()) / e.mean()), (e / k).tolist()])
        p = [float(np.log(rows[i][1] / rows[i + 1][1]) / np.log(2)) for i in range(3)]
        out[str(u)] = dict(rows=rows, power=p)
        print(u, [(r[0], round(r[1], 6)) for r in rows], "power", np.round(p, 2))
    json.dump(out, open("../data/toe_pass13144_copies.json", "w"), indent=1)
