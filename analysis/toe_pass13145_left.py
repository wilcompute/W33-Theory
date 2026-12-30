"""Pass 13145e: left without right.  A stack of LS layers of the A15 floor (Kaplan 1992): the single electron of 13144 with a negative rest energy
inside the stack.  Slow waves live only on the two faces: left-handed on one, right-handed on the other."""
import json

import numpy as np
from toe_pass13144_twin import AB, C, E, K, L, al, be, s

g5, G = np.kron(s[0], np.eye(2)), np.kron(s[1], np.eye(2))


def H(k, LS, M0):
    P, W = np.zeros((4 * K, 4 * K), complex), np.zeros((K, K), complex)
    for (a, b), e, w, l in zip(AB, E, C, L):
        z = np.exp(1j * (e @ k))
        P[4 * a : 4 * a + 4, 4 * b : 4 * b + 4] += -0.5j * w * z * np.tensordot(e, al, 1)
        W[a, b] -= w * l * z / 2
        W[a, a] += w * l / 2
    S = np.diag(np.ones(LS - 1), 1)
    one = np.eye(LS)
    return np.kron(one, P) + np.kron(one, np.kron(W - M0 * np.eye(K), be)) + np.kron(one - (S + S.T) / 2, np.kron(np.eye(K), be)) + np.kron((S - S.T) / 2j, np.kron(np.eye(K), G))


if __name__ == "__main__":
    out = dict(gap=[], faces=[], cell=[])
    for LS in (2, 4, 6, 8, 10):
        e = np.sort(abs(np.linalg.eigvalsh(H(np.zeros(3), LS, 0.8))))
        out["gap"].append([LS, float(e[0]), float(e[3]), float(e[4])])
    print("layers, mixing of left and right, next level", np.round(out["gap"], 6).tolist())
    LS = 10
    for u in ((1, 0, 0), (1, 1, 1), (1, 2, 3)):
        k = 0.1 * np.array(u) / np.linalg.norm(u)
        e, v = np.linalg.eigh(H(k, LS, 0.8))
        o = np.argsort(abs(e))[:4]
        rows = []
        for i in o:
            x = v[:, i].reshape(LS, K, 4)
            p = (abs(x) ** 2).sum((1, 2))
            h = np.einsum("lka,ab,lkb->", x.conj(), g5, x).real
            rows.append([float(e[i] / 0.1), float((p * np.arange(LS)).sum()), float(h), float(p[:3].sum())])
        out["faces"].append(rows)
        print(u, "speed, mean layer, handedness, weight in first three layers", np.round(rows, 4).tolist())
    q = np.linspace(-np.pi, np.pi, 7)[:-1]
    z = sorted((float(np.sort(abs(np.linalg.eigvalsh(H(np.array([a, b, c]), 6, 0.8))))[0]), a, b, c) for a in q for b in q for c in q if a >= 0)
    out["cell"] = [list(map(float, x)) for x in z[:3]]
    print("lowest over the cell", np.round(z[:3], 3).tolist())
    # one family of the Standard Model, all written as left-handed: (colours x weak states, hypercharge)
    fam = [(6, 1 / 6), (3, -2 / 3), (3, 1 / 3), (2, -1 / 2), (1, 1), (1, 0)]
    out["family"] = dict(states=sum(a for a, _ in fam), sum_Y=sum(a * y for a, y in fam), sum_Y3=sum(a * y**3 for a, y in fam))
    print(out["family"])
    json.dump(out, open("../data/toe_pass13145_left.json", "w"), indent=1)
