"""Pass 13146b: hydrogen on a self-made compass.  World of 5880 texts, nothing but the partner list (frames of 13145).  A fixed charge sits on one text;
its field solves the world's own Gauss law (same weights, even background).  Electron with rest energy m in this field.  Compared with Dirac's
equation on a perfect three-sphere of the same radius, V = -g/(pi R) (pi - x) cot(x) + constant (one charge
and an even background; mean zero), solved in one dimension.   usage: atom.py PAIRFILE RADIUS LABEL"""
import json
import sys

import numpy as np
import toe_pass13145_frames as F
from scipy.sparse import bmat, coo_matrix, diags, eye
from scipy.sparse.linalg import eigsh, spsolve


def exact(R, m, g, kap, k, n=3000):
    """radial Dirac on the sphere: staggered grid"""
    h = np.pi / n
    x = (np.arange(n) + 0.5) * h
    y = np.arange(1, n) * h
    U = lambda z: (np.pi - z) / np.tan(z) / np.pi
    mean = (U(x) * np.sin(x) ** 2).sum() / (np.sin(x) ** 2).sum()
    V = lambda z: -g / R * (U(z) - mean)
    # f on x, q on y:  (d/dx + kap/sin) f and its adjoint
    D = diags([np.full(n - 1, -1 / h), np.full(n - 1, 1 / h)], [0, 1], shape=(n - 1, n)) + diags([0.5 / np.sin(y), 0.5 / np.sin(y)], [0, 1], shape=(n - 1, n)) * kap
    H = bmat([[diags(V(x) + m), D.T / R], [D / R, diags(V(y) - m)]]).tocsc()
    e = np.sort(eigsh(H, k + 6, sigma=m * 0.9, return_eigenvectors=False))
    return e[(e > 0)][:k].tolist()


if __name__ == "__main__":
    w = F.world(sys.argv[1], int(sys.argv[2]))
    box = {}
    keep = F.splu
    F.splu = lambda M, **k: box.setdefault("M", M) is None or (_ for _ in ()).throw(StopIteration)
    try:
        F.electron(w, True)
    except StopIteration:
        pass
    F.splu = keep
    M = box["M"]
    n = w["n"]
    D, W = (M + M.getH()) / 2, (M - M.getH()) / 2j
    i, j = w["e"].T
    d = (w["vi"] - np.einsum("pab,pb->pa", w["R"], w["vj"])) / 2
    t2 = (d**2).sum(1)
    c = 6 * n / (2 * t2.sum())
    A = coo_matrix((np.full(len(i), c), (i, j)), shape=(n, n))
    A = (A + A.T).tocsc()
    L = diags(np.asarray(A.sum(1)).ravel()) - A
    s = np.sort(eigsh(L, 5, sigma=-1e-4, return_eigenvectors=False))
    R = float(np.sqrt(3 / s[1:5].mean()))
    vol = 2 * np.pi**2 * R**3 / n
    q = np.full(n, -1 / n)
    q[0] += 1
    phi = spsolve(L + 1e-9 * eye(n, format="csc"), q) / vol * 4 * np.pi
    phi -= phi.mean()
    out = dict(label=sys.argv[3], R=R, runs=[])
    for m, g, r in ((0.6, 0.5, 1.0), (0.6, 0.5, 0.25)):
        V = np.repeat(-g * phi, 2)
        H = bmat([[diags(V) + r * W + m * eye(2 * n), D], [D, diags(V) - r * W - m * eye(2 * n)]]).tocsc()
        assert abs(H - H.getH()).max() < 1e-9
        ex = {k: exact(R, m, g, x, 3) for k, x in (("s1/2", -1), ("p1/2", 1), ("p3/2", -2), ("d3/2", 2))}
        e = np.sort(eigsh(H, 16, sigma=ex["s1/2"][0] + 0.02, return_eigenvectors=False))
        out["runs"].append(dict(m=m, g=g, wilson=r, levels=e.tolist(), exact=ex))
        print(sys.argv[3], "R", round(R, 3), "levels", e.round(4).tolist(), "exact", {a: np.round(b, 4).tolist() for a, b in ex.items()}, flush=True)
    json.dump(out, open(f"../data/toe_pass13146_atom_{sys.argv[3]}.json", "w"), indent=1)
