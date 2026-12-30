"""Pass 13148d: a dent in a round world.  600-cell: 120 texts, 720 pairs, 600 families, drawn exactly on the unit three-sphere (round families: angles
from spherical geometry, so nothing is missing at any pair).  Moving law as in waves.py; the matter is spread evenly and rests, as in Einstein's world
of 1917.  Smooth answer for dents (two directions of vibration): w^2 = n^2 - 1 = 8, 15, 24, ... with 2 (n^2 - 4) = 10, 24, 42 kinds each."""
import json
from itertools import combinations, product, permutations

import numpy as np
from scipy.linalg import eig, null_space

PR = list(combinations(range(4), 2))


def cell600():
    g = (1 + 5**0.5) / 2
    v = [np.eye(4)[i] * s for i in range(4) for s in (1, -1)] + [np.array(s) / 2 for s in product((1, -1), repeat=4)]
    ev = [p for p in permutations(range(4)) if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0]
    for p in ev:
        for s in product((1, -1), repeat=3):
            q = np.array([s[0] * g, s[1], s[2] / g, 0]) / 2
            v.append(q[list(p)])
    v = np.array(v)
    N = abs(v @ v.T - g / 2) < 1e-9
    t = [(a, b, c, d) for a in range(120) for b in np.where(N[a])[0] if b > a for c in np.where(N[a] & N[b])[0] if c > b for d in np.where(N[a] & N[b] & N[c])[0] if d > c]
    return v, np.array(t)


def sphere_angles(L):
    G = np.ones((len(L), 4, 4), complex)
    for k, (i, j) in enumerate(PR):
        G[:, i, j] = G[:, j, i] = np.cos(L[:, k])
    C = np.linalg.inv(G)
    out = []
    for i, j in PR:
        k, m = [x for x in range(4) if x not in (i, j)]
        out.append(np.arccos(-C[:, k, m] / np.sqrt(C[:, k, k] * C[:, m, m])))
    return np.stack(out, 1)


if __name__ == "__main__":
    v, T = cell600()
    assert len(v) == 120 and len(T) == 600
    E = sorted({(int(t[i]), int(t[j])) for t in T for i, j in PR})
    ix = {e: k for k, e in enumerate(E)}
    ie = np.array([[ix[int(t[i]), int(t[j])] for i, j in PR] for t in T])
    E = np.array(E)
    l = np.arccos((v[E[:, 0]] * v[E[:, 1]]).sum(1))
    m = len(E)
    dA = np.stack([sphere_angles(l[ie] + 1e-40j * np.eye(6)[k]).imag / 1e-40 for k in range(6)], 2)
    flat = abs(2 * np.pi - np.bincount(ie.ravel(), sphere_angles(l[ie] + 0j).real.ravel(), m)).max()
    # flat family with the same lengths gives the change of metric; its volume scaled to the round one
    a = l[0]
    p = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) * a / 8**0.5
    d = np.array([p[j] - p[i] for i, j in PR])
    S = np.array([[q[0] ** 2, q[1] ** 2, q[2] ** 2, 2 * q[0] * q[1], 2 * q[0] * q[2], 2 * q[1] * q[2]] for q in d])
    H = np.linalg.solve(S, np.eye(6) * 2 * a)
    t = H[:3].sum(0)
    Ts = 2 * np.pi**2 / 600 / 4 * (sum(np.outer(H[q], H[q]) * (1 if q < 3 else 2) for q in range(6)) - np.outer(t, t))
    Q, K = np.zeros((m, m)), np.zeros((m, m))
    for r, x in zip(ie, dA):
        Q[np.ix_(r, r)] -= x
        K[np.ix_(r, r)] += Ts
    M = np.zeros((120, m))
    D = np.zeros((m, 480))
    for k, (i, j) in enumerate(E):
        M[i, k] = M[j, k] = l[k] / 2
        c = v[i] @ v[j]
        D[k, 4 * i : 4 * i + 4] = -(v[j] - c * v[i]) / np.sin(l[k])
        D[k, 4 * j : 4 * j + 4] = -(v[i] - c * v[j]) / np.sin(l[k])
    U, s, _ = np.linalg.svd(D, full_matrices=False)
    U = U[:, s > 1e-9]
    print("flat", flat, "movement", U.shape[1], "Q on movement", abs(Q @ U).max(), "zero of Q", int((abs(np.linalg.eigvalsh(Q)) < 1e-9).sum()))
    Z = null_space(M @ Q, rcond=1e-10)
    Te = K - K @ U @ np.linalg.pinv(U.T @ K @ U, rcond=1e-10) @ U.T @ K
    Y = Z - U @ (U.T @ Z)
    u, s, _ = np.linalg.svd(Y, full_matrices=False)
    W = u[:, s > 1e-8]
    w2, V = eig(-W.T @ Q @ W, W.T @ Te @ W)
    o = np.argsort(w2.real)
    w2 = w2[o]
    kin = np.einsum("ij,ij->j", V[:, o].conj(), W.T @ Te @ W @ V[:, o]).real
    lev, cnt, sg = [], [], []
    for x, g in zip(w2, kin):
        if lev and abs(x.real - lev[-1]) < 1e-5 * max(1, abs(x)):
            cnt[-1] += 1
        else:
            lev.append(float(x.real)), cnt.append(1), sg.append(int(np.sign(g)))
    cost = np.linalg.eigvalsh(U.T @ K @ U)
    print("left", len(w2), "imag", abs(w2.imag).max(), "kinetic signs of movement +/-", int((cost > 1e-9).sum()), int((cost < -1e-9).sum()))
    print([(round(a, 3), b, c) for a, b, c in zip(lev, cnt, sg)][:14])
    json.dump(dict(flat=float(flat), left=len(w2), imag=float(abs(w2.imag).max()), levels=[list(q) for q in zip(lev, cnt, sg)]), open("../data/toe_pass13148_dent.json", "w"), indent=1)
