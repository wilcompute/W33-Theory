"""Pass 13139a: why is light round?  Two ways a message can spread over a floor.
crowd: the first copy counts (random waiting time per step).  Fronts on a cube floor and among random neighbours (Delaunay).
wave : amplitudes of all ways add.  Waves on the five-letter space (A15 graph: neighbours share evenly), lowest band w(k) along the
three kinds of directions.  A cube symmetric floor has only one symmetric tensor of rank two, so w^2 = D k^2 (1 + O((ka)^2)): round."""
import json

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import Delaunay

A15 = np.array([(0, 0, 0), (2, 2, 2), (1, 2, 0), (3, 2, 0), (0, 1, 2), (0, 3, 2), (2, 0, 1), (2, 0, 3)]) / 4
DIR = {"edge": (1, 0, 0), "face": (1, 1, 0), "corner": (1, 1, 1)}


def bonds():
    out = []
    for i in range(8):
        for j in range(8):
            for g in np.ndindex(3, 3, 3):
                d = A15[j] + np.array(g) - 1 - A15[i]
                if 0 < d @ d < 0.65**2:
                    out.append((i, j, d))
    return out


def band(k, B):
    H = np.zeros((8, 8), complex)
    for i, j, d in B:
        H[i, i] += 1
        H[i, j] -= np.exp(1j * (k @ d))
    return np.linalg.eigvalsh(H)[0]


def crowd(kind, n, r):
    if kind == "cube":
        P = np.argwhere(np.ones((n, n, n))) - n // 2.0
        ix = np.arange(n**3).reshape(n, n, n)
        e = np.concatenate([np.stack([ix[:-1].ravel(), ix[1:].ravel()], 1), np.stack([ix[:, :-1].ravel(), ix[:, 1:].ravel()], 1), np.stack([ix[:, :, :-1].ravel(), ix[:, :, 1:].ravel()], 1)])
    else:
        P = (r.random((n**3, 3)) - 0.5) * n
        T = Delaunay(P).simplices
        e = np.unique(np.sort(np.concatenate([T[:, [a, b]] for a in range(4) for b in range(a + 1, 4)]), 1), axis=0)
    w = r.exponential(size=len(e))
    G = csr_matrix((w, e.T), shape=(len(P),) * 2)
    src = np.argsort((P**2).sum(1))[:6]
    out = np.zeros(3)
    for s, t in zip(src, dijkstra(G, directed=False, indices=src)):
        d = P - P[s]
        R = np.linalg.norm(d, axis=1)
        sh = (R > 0.38 * n) & (R < 0.45 * n)
        u = np.sort(np.abs(d[sh]) / R[sh][:, None], 1)[:, ::-1]
        for a, v in enumerate(DIR.values()):
            c = u @ (np.array(v) / np.linalg.norm(v)) > 0.985
            out[a] += (R[sh][c] / t[sh][c]).mean() / len(src)
    return out


if __name__ == "__main__":
    B = bonds()
    out = dict(neighbours=np.bincount([b[0] for b in B]).tolist(), wave=[], crowd=[])
    print("neighbours", out["neighbours"])
    for k in (0.05, 0.1, 0.2, 0.4, 0.8, 1.6):
        w = {n: float(np.sqrt(band(k * np.array(v) / np.linalg.norm(v), B)) / k) for n, v in DIR.items()}
        s = (max(w.values()) - min(w.values())) / w["edge"]
        out["wave"].append(dict(k=k, speed=w, spread=s))
        print("k", k, {n: round(x, 7) for n, x in w.items()}, "spread %.2e" % s, "spread/k^2 %.2e" % (s / k**2), flush=True)
    r = np.random.default_rng(39)
    for kind, n, m in (("cube", 60, 6), ("random", 40, 6)):
        v = np.array([crowd(kind, n, r) for _ in range(m)])
        q = v / v.mean(1)[:, None]
        out["crowd"].append(dict(kind=kind, n=n, speed=q.mean(0).tolist(), err=(q.std(0) / np.sqrt(m - 1)).tolist()))
        print(kind, "front speed edge/face/corner", np.round(q.mean(0), 4), "+-", np.round(q.std(0) / np.sqrt(m - 1), 4), flush=True)
    json.dump(out, open("../data/toe_pass13139_round.json", "w"), indent=1)
