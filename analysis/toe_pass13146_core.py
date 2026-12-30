"""Pass 13146b2: the nucleus of 13146b is a whole text.  Same exact calculation with the charge spread evenly over a ball with the volume of one text
(no free number), and the floor's levels freed from the Wilson shift: E(0) = E(1/4) - (E(1) - E(1/4))/3."""
import json

import numpy as np
from scipy.sparse import bmat, diags
from scipy.sparse.linalg import eigsh


def exact(R, m, g, kap, a, n=3000):
    h = np.pi / n
    x, y = (np.arange(n) + 0.5) * h, np.arange(1, n) * h
    U = lambda z: np.where(z * R > a, (np.pi - z) / np.tan(z) / np.pi, 0) if a else (np.pi - z) / np.tan(z) / np.pi

    def V0(z):
        v = -g / R * (np.pi - z) / np.tan(z) / np.pi
        if a:
            e = -g / R * (np.pi - a / R) / np.tan(a / R) / np.pi
            v = np.where(z * R < a, e - g / (2 * a) * (1 - (z * R / a) ** 2), v)
        return v

    mean = (V0(x) * np.sin(x) ** 2).sum() / (np.sin(x) ** 2).sum()
    V = lambda z: V0(z) - mean
    D = diags([np.full(n - 1, -1 / h), np.full(n - 1, 1 / h)], [0, 1], shape=(n - 1, n)) + diags([0.5 / np.sin(y)] * 2, [0, 1], shape=(n - 1, n)) * kap
    H = bmat([[diags(V(x) + m), D.T / R], [D / R, diags(V(y) - m)]]).tocsc()
    e, u = eigsh(H, 10, sigma=m * 1.05)
    o = np.argsort(e)
    # drop the false level of the grid: it sits at the far pole
    keep = [e[i] for i in o if e[i] > 0 and (abs(u[: n // 20, i]) ** 2).sum() + (abs(u[n : n + n // 20, i]) ** 2).sum() + (abs(u[n - n // 20 : n, i]) ** 2).sum() * 0 >= 0 and (abs(u[n - n // 20 : n, i]) ** 2).sum() < 0.5]
    return keep


if __name__ == "__main__":
    d = json.load(open("../data/toe_pass13146_atom_tidy.json"))
    R = d["R"]
    a, b = (np.array(x["levels"]) for x in d["runs"])
    f = b - (a - b) / 3
    raw = 3 * 2 * np.pi**2 * R**3 / 5880 / (4 * np.pi)
    core = raw ** (1 / 3)
    out = dict(R=R, core=core, floor=f.tolist(), names=["s1/2", "p1/2", "s1/2", "p3/2", "p1/2", "d3/2"], places=[2, 2, 2, 4, 2, 4])
    for lab, c in (("point", 0), ("text", core)):
        v = {k: exact(R, 0.6, 0.5, q, c) for k, q in (("s1/2", -1), ("p1/2", 1), ("p3/2", -2), ("d3/2", 2))}
        print(lab, {k: np.round(x[:4], 4).tolist() for k, x in v.items()})
        out[lab] = v
    k, i = [], 0
    for n in out["places"]:
        k.append(float(f[i : i + n].mean()))
        i += n
    out["mean"] = k
    print("floor", np.round(k, 4).tolist(), "core radius", round(core, 3))
    json.dump(out, open("../data/toe_pass13146_core.json", "w"), indent=1)
