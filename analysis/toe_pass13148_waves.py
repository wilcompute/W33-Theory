"""Pass 13148a: the law of lengths in motion.  Lengths x_e(t) on a flat floor.  To second order the action (times 16 pi) is
  x' T x' + x Q x,   Q = change of missing angle with length (as 13147),
  T = sum over families V/4 (tr h'^2 - (tr h')^2), h = the change of metric inside the family, given exactly by its six lengths (Einstein's kinetic term).
Clocks (one per text) force M Q x = 0, moving the texts about is no change.  What is left is solved for each wave number k:
w^2 T x = - Q x.  Expected in smooth space: two waves with w = |k|.  Floors: A15, and cubes cut into six (Kuhn).  usage: waves.py"""
import json
from itertools import combinations, permutations

import numpy as np
from scipy.linalg import eig, null_space
from toe_pass13140_cell import cell
from toe_pass13147_lengths import angles

PR = list(combinations(range(4), 2))


def kuhn():
    out = []
    for p in permutations(range(3)):
        v = np.zeros(3, int)
        t = [(0, 0, 0, 0)]
        for i in p:
            v[i] += 1
            t.append((*map(int, v), 0))
        out.append(tuple(t))
    return out, np.zeros((1, 3)), np.eye(3)


def build(C, f, A):
    ed, rows = {}, []
    for t in C:
        r = []
        for i, j in PR:
            a, b = t[i], t[j]
            if (a[3], *a[:3]) > (b[3], *b[:3]):
                a, b = b, a
            key = (a[3], b[3], *(np.subtract(b[:3], a[:3]).tolist()))
            r.append((ed.setdefault(key, len(ed)), np.array(a[:3])))
        rows.append(r)
    P = np.array([[f[v[3]] + v[:3] for v in t] for t in C]) @ A
    return ed, rows, P


def parts(P):
    """for each family: d angle/d length, and kinetic form in its six lengths"""
    L = np.stack([np.linalg.norm(P[:, j] - P[:, i], axis=1) for i, j in PR], 1)
    dA = np.stack([angles(L + 1e-40j * np.eye(6)[k][None]).imag / 1e-40 for k in range(6)], 2)
    vol = abs(np.linalg.det(P[:, 1:] - P[:, :1])) / 6
    Ts = []
    for p, l, v in zip(P, L, vol):
        d = np.array([p[j] - p[i] for i, j in PR])
        S = np.array([[q[0] ** 2, q[1] ** 2, q[2] ** 2, 2 * q[0] * q[1], 2 * q[0] * q[2], 2 * q[1] * q[2]] for q in d])
        H = np.linalg.solve(S, np.diag(2 * l))
        t = H[0] + H[1] + H[2]
        G = sum(np.outer(H[a], H[a]) * (1 if a < 3 else 2) for a in range(6)) - np.outer(t, t)
        Ts.append(v / 4 * G)
    return L, dA, np.array(Ts)


def reduce(Q, T, M, D):
    """waves left after clocks and movement: list of w^2"""
    Z = null_space(M @ Q, rcond=1e-9)
    TD = T @ D
    Te = T - TD @ np.linalg.pinv(D.conj().T @ TD, rcond=1e-10) @ TD.conj().T
    # drop movement directions from Z
    U = np.linalg.qr(D)[0]
    Y = Z - U @ (U.conj().T @ Z)
    u, s, _ = np.linalg.svd(Y, full_matrices=False)
    W = u[:, s > 1e-7]
    a, b = W.conj().T @ Q @ W, W.conj().T @ Te @ W
    w2, V = eig(-(a + a.conj().T) / 2, (b + b.conj().T) / 2)
    o = np.argsort(abs(w2))
    return w2[o], (W @ V)[:, o], np.linalg.eigvalsh((b + b.conj().T) / 2)


def spectrum(name, k):
    C, f, A = kuhn() if name == "Kuhn" else cell(name)
    if (name) not in CACHE:
        ed, rows, P = build(C, f, A)
        CACHE[name] = (ed, rows, P, *parts(P))
    ed, rows, P, L, dA, Ts = CACHE[name]
    n = len(ed)
    Q, T = np.zeros((n, n), complex), np.zeros((n, n), complex)
    for r, a, t in zip(rows, dA, Ts):
        i = [q[0] for q in r]
        z = np.array([np.exp(1j * k @ (q[1] @ A)) for q in r])
        ph = z.conj()[:, None] * z[None]
        Q[np.ix_(i, i)] -= a * ph
        T[np.ix_(i, i)] += t * ph
    K = len(f)
    M, D = np.zeros((K, n), complex), np.zeros((n, 3 * K), complex)
    for (a, b, *g), e in ed.items():
        d = (f[b] + g - f[a]) @ A
        l = np.linalg.norm(d)
        z = np.exp(1j * k @ (np.array(g) @ A))
        M[a, e] += l / 2
        M[b, e] += l / 2 * z.conj()
        D[e, 3 * a : 3 * a + 3] -= d / l
        D[e, 3 * b : 3 * b + 3] += d / l * z
    assert abs(Q - Q.conj().T).max() < 1e-10 and abs(Q @ D).max() < 1e-9
    return reduce(Q, T, M, D), n, K


CACHE = {}
if __name__ == "__main__":
    out = []
    dirs = {"100": [1, 0, 0], "110": [1, 1, 0], "111": [1, 1, 1], "skew": [1, 2, 0.6]}
    for name in ("A15", "Kuhn"):
        for dn, d in dirs.items():
            d = np.array(d) / np.linalg.norm(d)
            for k in (0.1, 0.2, 0.4, 0.8):
                (w2, V, tv), n, K = spectrum(name, k * d)
                sp = np.sqrt(w2.astype(complex)) / k
                fast = w2[2:]
                out.append(dict(floor=name, direction=dn, k=k, speeds=[float(x.real) for x in sp[:2]], imag=float(abs(sp[:2].imag).max()), lengths=n, waves=len(w2), others=[float(abs(fast).min()) if len(fast) else None, int((abs(fast.imag) > 1e-6 * abs(fast)).sum()), int((fast.real < -1e-6).sum())], negative_kinetic=int((tv < -1e-9).sum())))
                print(out[-1], flush=True)
    json.dump(out, open("../data/toe_pass13148_waves.json", "w"), indent=1)
