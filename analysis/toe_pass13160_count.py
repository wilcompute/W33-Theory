"""Pass 13160d: how much edge entanglement belongs to one kind of wave?  Flat cut through a cubic grid of texts, spacing 1.  Along the cut everything is periodic, so every wave number k along the cut gives one chain with 'mass' m(k):
  scalar         w^2 = 4 sin^2(q/2) + m^2,  m^2 = 4 sin^2(k1/2) + 4 sin^2(k2/2)
  light          two ways to swing; on the grid of links each is such a chain (one lives on texts, its partner between them): twice the scalar, plus a disputed edge term which is left out
  electron       Wilson's lattice form of Dirac's equation (no copies): H = s1 sin q + (rest), two equal halves
Also: the same scalar on this cubic grid with the program of 13159 (check), and the counting table for the known particles."""
import json

import numpy as np
from toe_pass13159_size import entropy


def scalar(m2, n=200):
    q = 2 * np.pi * (np.arange(n) + 0.5) / n  # changes sign once round: no wave without pitch
    w = np.sqrt(4 * np.sin(q / 2) ** 2 + m2)
    d = np.arange(n // 2)
    X = np.array([(np.cos(q * r) / w).mean() / 2 for r in d])
    P = np.array([(np.cos(q * r) * w).mean() / 2 for r in d])
    i = abs(d[:, None] - d[None])
    v = np.sqrt(np.maximum(np.linalg.eigvals(X[i] @ P[i]).real, 0.25 + 1e-13))
    return float(((v + 0.5) * np.log(v + 0.5) - (v - 0.5) * np.log(v - 0.5)).sum()) / 2  # two cuts


sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.diag([1.0 + 0j, -1])
al = [np.kron(sx, s) for s in (sx, sy, sz)]
be = np.kron(sz, np.eye(2))


def dirac(k1, k2, n=100):
    q = 2 * np.pi * (np.arange(n) + 0.5) / n
    H = np.sin(q)[:, None, None] * al[0] + np.sin(k1) * al[1] + np.sin(k2) * al[2] + (3 - np.cos(q) - np.cos(k1) - np.cos(k2))[:, None, None] * be
    e, v = np.linalg.eigh(H)
    C = np.einsum("qar,qbr->qab", v[:, :, :2], v[:, :, :2].conj())
    d = np.arange(n // 2)
    g = np.array([np.einsum("q,qab->ab", np.exp(1j * q * r) / n, C) for r in range(-n // 2, n // 2)])
    M = g[(d[:, None] - d[None]) + n // 2].transpose(0, 2, 1, 3).reshape(2 * n, 2 * n)
    w = np.clip(np.linalg.eigvalsh(M), 1e-15, 1 - 1e-15)
    return float(-(w * np.log(w) + (1 - w) * np.log(1 - w)).sum()) / 2


def grid(f, L):
    k = 2 * np.pi * (np.arange(L) + 0.5) / L
    k = k[: L // 2]
    return float(np.mean([f(a, b) for a in k for b in k]))


if __name__ == "__main__":
    out = dict(scalar=[], electron=[])
    for L in (12, 20, 32):
        out["scalar"].append([L, grid(lambda a, b: scalar(4 * np.sin(a / 2) ** 2 + 4 * np.sin(b / 2) ** 2), L)])
    for L in (8, 12, 16):
        out["electron"].append([L, grid(dirac, L)])
    print(out, flush=True)
    n = 10  # check with the program for untidy worlds
    K = np.zeros((n**3, n**3))
    ix = lambda a, b, c: (a % n) * n * n + (b % n) * n + c % n
    for a, b, c in np.ndindex(n, n, n):
        i = ix(a, b, c)
        for j, sgn in ((ix(a + 1, b, c), 1), (ix(a, b + 1, c), -1 if b == n - 1 else 1), (ix(a, b, c + 1), -1 if c == n - 1 else 1)):
            K[i, i] += 1
            K[j, j] += 1
            K[i, j] -= sgn
            K[j, i] -= sgn
    out["scalar_other_program"] = entropy(K, np.arange(n**3 // 2)) / (2 * n * n)
    s, e = out["scalar"][-1][1], out["electron"][-1][1]
    out["electron_over_four_scalars"] = e / (4 * s)
    known = dict(scalars=4 * s, light_like=12 * 2 * s, matter=45 / 2 * e, gravity=2 * s)
    total = sum(known.values())
    out.update(known=known, share_of_matter=known["matter"] / total, spacing=(4 * total) ** 0.5, spacing_gravity_alone=(8 * s) ** 0.5)
    print(json.dumps(out, indent=1))
    json.dump(out, open("../data/toe_pass13160_count.json", "w"), indent=1)
