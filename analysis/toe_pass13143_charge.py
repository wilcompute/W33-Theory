"""Pass 13143b: what sets the strength of charge?  Suppose light has NO energy of its own.  Then a field costs energy only because it bends the
filled sea of electron waves (Zeldovich 1967).  A15 floor, simplex wave with rest energy m:
  1/e^2 = 2 * integral over the cell of wave numbers of  sum_{empty c, full v} |<c| dH/dk_x |v>|^2 / (E_c - E_v)^3.
Smooth space with two copies of the electron: 1/e^2 = 2 (1/6 pi^2) ln(1/m) + constant.  The constant belongs to the floor.
Controls: the same formula with plain Dirac matrices in a ball; all eight sign octants compared at a random wave number.
usage: charge.py POINTS PART PARTS | charge.py sum POINTS PARTS"""
import json
import sys
from itertools import combinations

import numpy as np
from toe_pass13140_cell import cell

MS = np.array([0.4, 0.2, 0.1, 0.05, 0.025, 0.0125])
TH = 1 / (3 * np.pi**2)


def blocks():
    w = [1 / 0.8660254, 1 / 0.31839, 1 / 0.18905]
    C, f, A = cell("A15")
    S = [dict() for _ in range(4)]
    key = lambda t: tuple((x[0] - t[0][0], x[1] - t[0][1], x[2] - t[0][2], x[3]) for x in t)
    for t in C:
        for q in range(1, 5):
            for x in combinations(sorted(t), q):
                S[q - 1].setdefault(key(x), len(S[q - 1]))
    N = [len(s) for s in S]
    o = np.cumsum([0, *N])
    mid = lambda x: np.mean([np.array(a[:3]) + f[a[3]] for a in x], axis=0)
    I, J, V, R = [], [], [], []
    for q in range(1, 4):
        for x, i in S[q].items():
            for m in range(q + 1):
                y = x[:m] + x[m + 1 :]
                I.append(o[q] + i)
                J.append(o[q - 1] + S[q - 1][key(y)])
                V.append((-1) ** m * w[q - 1])
                R.append(mid(y) - mid(x))
    par = np.concatenate([np.full(N[i], 1.0 if i % 2 == 0 else -1.0) for i in range(4)])
    return np.array(I), np.array(J), np.array(V), np.array(R), par


def bend(H0, dH, par, ms=MS):
    """sum |<c|dH|v>|^2/(Ec-Ev)^3 for H = H0 + m par, from one diagonalisation of H0 (H0 anticommutes with par)"""
    n = len(par)
    e, U = np.linalg.eigh(H0)
    e, P = e[n // 2 :], U[:, n // 2 :]
    Q = par[:, None] * P
    a, b, c, d = P.conj().T @ dH @ P, P.conj().T @ dH @ Q, Q.conj().T @ dH @ P, Q.conj().T @ dH @ Q
    out = []
    for m in ms:
        E = np.hypot(e, m)
        t = np.arctan2(m, e) / 2
        s, k = np.sin(t), np.cos(t)
        M = -k[:, None] * a * s + k[:, None] * b * k - s[:, None] * c * s + s[:, None] * d * k
        out.append((abs(M) ** 2 / (E[:, None] + E[None, :]) ** 3).sum())
    return np.array(out)


def floor_at(k, B):
    I, J, V, R, par = B
    n = len(par)
    z = V * np.exp(1j * (R @ k))
    D, dD = np.zeros((n, n), complex), np.zeros((n, n), complex)
    np.add.at(D, (I, J), z)
    np.add.at(dD, (I, J), 1j * R[:, 0] * z)
    return bend(D + D.conj().T, dD + dD.conj().T, par)


def grid(g, p=3):
    x, wx = np.polynomial.legendre.leggauss(g)
    s = (x + 1) / 2
    return np.pi * s**p, np.pi * p * s ** (p - 1) * wx / 2


if __name__ == "__main__":
    if sys.argv[1] == "sum":
        g, parts = int(sys.argv[2]), int(sys.argv[3])
        tot = sum(np.array(json.load(open(f"../data/_tmp_charge_{g}_{i}.json"))) for i in range(parts))
        inv = 2 * tot / (2 * np.pi) ** 3
        # control: plain Dirac, two copies, ball of radius pi
        sx = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
        al = [np.kron(np.array([[0, 1], [1, 0]]), q) for q in sx]
        bt = np.diag([1.0, 1, -1, -1])
        x, wx = np.polynomial.legendre.leggauss(60)
        s = (x + 1) / 2
        r, wr = np.pi * s**4, np.pi * 4 * s**3 * wx / 2
        c, wc = np.polynomial.legendre.leggauss(6)
        ctl = np.zeros(len(MS))
        for a, wa in zip(r, wr):
            for u, wu in zip(c, wc):
                ctl += wa * a * a * wu * 2 * np.pi * bend(a * (u * al[0] + np.sqrt(1 - u * u) * al[1]), al[0], np.diag(bt))
        ctl = 2 * 2 * ctl / (2 * np.pi) ** 3
        L = np.log(MS[:-1] / MS[1:])
        const = inv - TH * np.log(1 / MS)
        me = 4.185e-23
        low = const[-2:].mean() + TH * np.log(1 / me)
        r = np.random.default_rng(1)
        k, B = r.uniform(0.3, 2.5, 3), blocks()
        oc = [floor_at(k * np.array(q), B)[2] for q in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))] + [floor_at(k[[0, 2, 1]], B)[2]]
        res = dict(points=g, m=MS.tolist(), inv=inv.tolist(), slope=(np.diff(inv) / L).tolist(), theory=TH, dirac=ctl.tolist(), dirac_slope=(np.diff(ctl) / L).tolist(), constant=const.tolist(), one_over_alpha=float(4 * np.pi * low), copies_needed=float(2 * 137.036 / (4 * np.pi * low)), octants=[float(x) for x in oc])
        for a, b in res.items():
            print(a, np.round(b, 5).tolist())
        json.dump(res, open(f"../data/toe_pass13143_charge_{g}.json", "w"), indent=1)
        sys.exit()
    g, part, parts = map(int, sys.argv[1:4])
    B = blocks()
    kk, wk = grid(g)
    tot = np.zeros(len(MS))
    todo = [(i, j, l) for i in range(g) for j in range(g) for l in range(j + 1)][part::parts]
    for i, j, l in todo:
        tot += 8 * (1 if l == j else 2) * wk[i] * wk[j] * wk[l] * floor_at(np.array([kk[i], kk[j], kk[l]]), B)
    json.dump(tot.tolist(), open(f"../data/_tmp_charge_{g}_{part}.json", "w"))
