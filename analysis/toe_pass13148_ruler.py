"""Pass 13148b2: can lengths be read from entanglement?  Shared information I(i,j) = S(i) + S(j) - S(ij) of two texts in the filled sea of the single
electron, against their distance.  Smooth massless electron: I ~ 1/r^6.  1) A15, box 12.  2) random (evened) flat floor of 700 texts, where the
electron gets the weights wall area / distance.  Then turn the rule round: distance = (c / I)^(1/6)."""
import json

import numpy as np
from toe_pass13144_twin import F, K, al, be, bloch


def S(c):
    q = np.clip(np.linalg.eigvalsh(c), 1e-14, 1 - 1e-14)
    return -(q * np.log(q) + (1 - q) * np.log(1 - q)).sum(-1)


def law(r, I, a, b):
    s = (r > a) & (r < b) & (I > 0)
    p = np.polyfit(np.log(r[s]), np.log(I[s]), 1)
    c = np.exp(np.mean(np.log(I[s]) + 6 * np.log(r[s])))
    rr = (c / I[s]) ** (1 / 6)
    return dict(power=float(p[0]), pairs=int(s.sum()), spread=float(np.std(rr / r[s])), corr=float(np.corrcoef(rr, r[s])[0, 1]), c=float(c))


def tidy(n, wil):
    G = np.array(list(np.ndindex(n, n, n)))
    ks = 2 * np.pi * (G + 0.5) / n
    P = np.zeros((n**3, 4 * K, 4 * K), complex)
    for i, k in enumerate(ks):
        e, v = np.linalg.eigh(bloch(k, 0, wil)[0])
        v = v[:, e < 0]
        P[i] = v @ v.conj().T
    X = (G[:, None] + F[None]).reshape(-1, 3)
    out = []
    for a in (0, 2):
        d = X - F[a]
        d -= n * np.round(d / n)
        R = np.linalg.norm(d, axis=1)
        s0 = P.mean(0)[4 * a : 4 * a + 4, 4 * a : 4 * a + 4]
        for j in np.where((R > 0.1) & (R < 4))[0]:
            b, g = j % K, G[j // K]
            y = F[b] + g - F[a]
            c = np.einsum("k,kxy->xy", np.exp(-1j * ks @ y), P[:, 4 * a : 4 * a + 4, 4 * b : 4 * b + 4]) / n**3
            q = P.mean(0)[4 * b : 4 * b + 4, 4 * b : 4 * b + 4]
            out.append((R[j], S(s0) + S(q) - S(np.block([[s0, c], [c.conj().T, q]]))))
    return np.array(out)


def untidy(N, seed, wil):
    from itertools import combinations

    from toe_pass13147_clock import random_floor

    T, X = random_floor(N, 1.0, seed, 6)
    PR = list(combinations(range(4), 2))
    E = np.unique(np.concatenate([T[:, p] for p in PR]), axis=0)
    # wall areas from circumcentres (dual areas) by the volume rule: 2 * family Laplacian
    W = np.zeros((N, N))
    V = np.zeros(N)
    x = X[T[:, :1]] + (lambda q: q - np.round(q))(X[T] - X[T[:, :1]])
    a = x[:, 1:] - x[:, :1]
    vol = abs(np.linalg.det(a)) / 6
    for t, y, v in zip(T, x, vol):
        c = np.linalg.solve(2 * (y[1:] - y[0]), ((y[1:] ** 2).sum(1) - (y[0] ** 2).sum()))
        for i, j in PR:
            k, m = [z for z in range(4) if z not in (i, j)]
            e = y[j] - y[i]
            le = np.linalg.norm(e)
            ar = 0
            for g, h in ((k, m), (m, k)):
                f = y[[i, j, g]]
                nn = np.cross(f[1] - f[0], f[2] - f[0])
                fc = c - nn * (nn @ (c - f[0])) / (nn @ nn)
                sg = np.sign(np.cross(e, y[g] - y[i]) @ (y[h] - y[i]))
                ar += sg * (np.cross(fc - (y[i] + y[j]) / 2, c - (y[i] + y[j]) / 2) @ e) / le / 2
            W[t[i], t[j]] += ar
            W[t[j], t[i]] += ar
            V[t[i]] += ar * le / 6
            V[t[j]] += ar * le / 6
    H = np.zeros((4 * N, 4 * N), complex)
    for i, j in E:
        e = X[j] - X[i]
        e -= np.round(e)
        le = np.linalg.norm(e)
        w = max(W[i, j], 0) / 2
        h = w * (-1j * np.tensordot(e / le, al, 1) - wil * be) / np.sqrt(V[i] * V[j])
        H[4 * i : 4 * i + 4, 4 * j : 4 * j + 4] = h
        H[4 * j : 4 * j + 4, 4 * i : 4 * i + 4] = h.conj().T
        H[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] += wil * w * be / V[i]
        H[4 * j : 4 * j + 4, 4 * j : 4 * j + 4] += wil * w * be / V[j]
    ev, v = np.linalg.eigh(H)
    v = v[:, : 2 * N]
    C = (v @ v.conj().T).conj()
    out = []
    for i in range(0, N, 7):
        d = X - X[i]
        d -= np.round(d)
        R = np.linalg.norm(d, axis=1) * N ** (1 / 3) / 2  # same unit as A15: 8 texts per unit cube
        for j in np.where((R > 0.1) & (R < 2.2))[0]:
            q = np.r_[4 * i : 4 * i + 4, 4 * j : 4 * j + 4]
            c = C[np.ix_(q, q)]
            out.append((R[j], S(c[:4, :4]) + S(c[4:, 4:]) - S(c)))
    print("volume", V.sum(), "negative walls", int((W < -1e-12).sum()))
    return np.array(out)


if __name__ == "__main__":
    res = {}
    for w in (1.0, 0.5):
        q = tidy(12, w)
        res[f"tidy_{w}"] = dict(near=law(*q.T, 0.1, 1.3), far=law(*q.T, 1.3, 3), all=law(*q.T, 0.1, 3))
        print(w, res[f"tidy_{w}"], flush=True)
        q = untidy(700, 1, w)
        res[f"untidy_{w}"] = dict(near=law(*q.T, 0.1, 1.0), far=law(*q.T, 1.0, 1.8), all=law(*q.T, 0.1, 1.8))
        print(w, res[f"untidy_{w}"], flush=True)
    json.dump(res, open("../data/toe_pass13148_ruler.json", "w"), indent=1)
