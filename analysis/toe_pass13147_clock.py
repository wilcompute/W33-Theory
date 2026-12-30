"""Pass 13147a3: the law of lengths solved by hand, and tested on tidy and untidy flat floors.
First order around ANY flat floor: K = M Q x (K_i change of curvature at text i, x_e change of length, Q_ef = change of missing angle e for length f,
M_ie = l_e/2 if e ends at i).  Law: Q x + (MQ)^T u = 0 and M Q x = 8 pi m.  Q is symmetric (Schlaefli) so (MQ)^T u = Q M^T u, and
  x = - M^T u,  that is  dl/l = - mean of u at the two ends  (exactly: space stretches as much as clocks slow; light bends twice)
solves the first for every floor.  Left over:  - (M Q M^T) u = 8 pi m.   M Q M^T joins only partners, and kills constants (scaling changes no
angle): it is a walk on the partner list.  Its weight for a pair is compared with (dual area)/(length), the weight of the ordinary wave equation.
usage: clock.py  -> A15 boxes 4, 6, 10 and random floors"""
import json
from itertools import combinations

import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import splu
from scipy.spatial import Delaunay
from scipy.special import erfc
from toe_pass13140_cell import torus
from toe_pass13147_lengths import angles

PR = list(combinations(range(4), 2))


def random_floor(N, n, seed, relax=0):
    """N random texts in a box of side n that closes on itself; the untidiest flat floor"""
    P = np.random.default_rng(seed).random((N, 3)) * n
    s = np.array(list(np.ndindex(3, 3, 3))) - 1
    from scipy.spatial import cKDTree

    for _ in range(relax):  # push close texts apart a little
        t = cKDTree(P % n, boxsize=n)
        d, i = t.query(P % n, 9)
        v = P[:, None] - P[i[:, 1:]]
        v -= n * np.round(v / n)
        P = (P + 0.15 * (v / np.linalg.norm(v, axis=2)[:, :, None] ** 2).sum(1) * (n**3 / N) ** (2 / 3) * 0.3) % n
    s = s[np.lexsort((np.abs(s).sum(1),))]
    A = (P[None] + n * s[:, None]).reshape(-1, 3)
    keep = np.where(((A > -0.45 * n) & (A < 1.45 * n)).all(1))[0]
    T = keep[Delaunay(A[keep]).simplices]
    c = A[T].mean(1)
    T = T[((c >= 0) & (c < n)).all(1)]
    # offsets are recovered by nearest copies (texts are close compared with the box)
    return np.sort(T % N, 1), P


def solve(T, P, n, src=0):
    N = len(P)
    E = np.unique(np.concatenate([T[:, list(p)] for p in PR]), axis=0)
    key = E[:, 0] * N + E[:, 1]
    ie = np.stack([np.searchsorted(key, T[:, a] * N + T[:, b]) for a, b in PR], 1)
    d = P[E[:, 1]] - P[E[:, 0]]
    d -= n * np.round(d / n)
    l0 = np.linalg.norm(d, axis=1)
    L = l0[ie]
    flat = abs(2 * np.pi - np.bincount(ie.ravel(), angles(L).ravel(), len(E))).max()
    I, J, V = [], [], []
    for f in range(6):
        p = np.zeros((1, 6), complex)
        p[0, f] = 1e-40j
        D = -angles(L + p).imag / 1e-40  # derivative without rounding (complex step)
        for e in range(6):
            I.append(ie[:, e]), J.append(ie[:, f]), V.append(D[:, e])
    Q = coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(len(E),) * 2).tocsr()
    R = np.arange(len(E))
    M = coo_matrix((np.r_[l0, l0] / 2, (np.r_[E[:, 0], E[:, 1]], np.r_[R, R])), shape=(N, len(E))).tocsr()
    W = (M @ Q @ M.T).tocsr()  # acts on u
    w = np.asarray(W[E[:, 0], E[:, 1]]).ravel()
    # dual area / length from circumcentres
    x = P[T[:, 0]][:, None] + np.stack([(lambda q: q - n * np.round(q / n))(P[T[:, k]] - P[T[:, 0]]) for k in range(4)], 1)
    a = x[:, 1:] - x[:, :1]
    cc = x[:, 0] + np.linalg.solve(a, (a**2).sum(2)[..., None] / 2)[..., 0]
    vol = np.linalg.det(a)
    ar = np.zeros((len(T), 6))
    for k, (i, j) in enumerate(PR):
        o = [q for q in range(4) if q not in (i, j)]
        mid = (x[:, i] + x[:, j]) / 2
        t = x[:, j] - x[:, i]
        for g, h in (o, o[::-1]):
            q = x[:, [i, j, g]]
            u1, u2 = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]
            nn = np.cross(u1, u2)
            fc = q[:, 0] + (np.cross(nn, u1) * (u2**2).sum(1)[:, None] + np.cross(u2, nn) * (u1**2).sum(1)[:, None]) / (2 * (nn**2).sum(1)[:, None])
            sg = np.sign((np.cross(t, x[:, g] - x[:, i]) * (x[:, h] - x[:, i])).sum(1))
            ar[:, k] += sg * (np.cross(fc - mid, cc - mid) * t).sum(1) / np.linalg.norm(t, axis=1) / 2
    dual = np.bincount(ie.ravel(), ar.ravel(), len(E)) / l0
    ratio = float((w @ dual) / (dual @ dual))
    fit = float(np.linalg.norm(w - ratio * dual) / np.linalg.norm(w))
    m = np.full(N, -1 / N)
    m[src] += 1
    u = np.zeros(N)
    S = -W
    u[1:] = splu(S[1:, 1:].tocsc()).solve(8 * np.pi * m[1:])
    u -= u.mean()
    lengths_law = float(abs(Q @ (-(M.T @ u)) + (M @ Q).T @ u).max() / abs((M @ Q).T @ u).max())
    r = P - P[src]
    r -= n * np.round(r / n)
    dist = np.linalg.norm(r, axis=1)
    k = np.array(list(np.ndindex(13, 13, 13))) - 6
    k = k[(k != 0).any(1)]
    q = 2 * np.pi * k / n
    q2 = (q**2).sum(1)
    al = 5 / n
    f = np.exp(-q2 / 4 / al**2) / q2
    G = 4 * np.pi / n**3 * np.concatenate([np.cos(r[c : c + 1000] @ q.T) @ f for c in range(0, N, 1000)])
    for s in np.array(list(np.ndindex(3, 3, 3))) - 1:
        y = np.linalg.norm(r + n * s, axis=1)
        G += np.where(y > 1e-9, erfc(al * y) / np.maximum(y, 1e-9), 0)
    ok = dist > 2.5 * (n**3 / N) ** (1 / 3)
    c = np.polyfit(G[ok], u[ok], 1)
    s = ok
    return dict(texts=N, pairs=len(E), flat=float(flat), beyond_partners=float(abs(W - W.T).max()), constants=float(abs(W @ np.ones(N)).max()), law_of_lengths=lengths_law, weight_ratio=ratio, weight_misfit=fit, slope=float(c[0]), corr=float(np.corrcoef(G[ok], u[ok])[0, 1]), worst=float(abs(np.polyval(c, G[ok]) - u[ok]).max() / np.ptp(u[ok])))


if __name__ == "__main__":
    out = []
    for n in (4, 6, 10):
        T, X, A = torus("A15", n)
        T = np.sort(np.array(T, int), 1)
        out.append(dict(floor="A15", box=n, **solve(T, X, n, 2)))
        print(out[-1], flush=True)
    for relax, seed in ((0, 1), (0, 2), (6, 1), (6, 2)):
        T, P = random_floor(3000, 1.0, seed, relax)
        out.append(dict(floor="random" if not relax else "random, evened", box=1, **solve(T, P, 1.0)))
        print(out[-1], flush=True)
    json.dump(out, open("../data/toe_pass13147_clock.json", "w"), indent=1)
