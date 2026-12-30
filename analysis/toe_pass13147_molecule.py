"""Pass 13147d: two atoms on a list of partners.  Slow electrons (Schroedinger) on the A15 torus; the same weights of the partner list give the waves
and the electric field (solved by Fourier sums over cells, 8 kinds of text).  One electron and two nuclei (H2+); two electrons (H2: all pairs mixed
from a set of orbitals on both nuclei, so the energy is an upper bound for the grid).  Nuclei only on the two like kinds 0 and 1 (body-centred places).
A nucleus on one single text pulls too hard (grain), so it is a small cloud exp(-t Laplacian); t is set ONCE, so that the single atom has its known
energy; the molecule is then calculated without any further choice.  All energies minus those of separate atoms in the same box; unit: Hartree, a0 = S cells.  usage: molecule.py N S"""
import json
import sys

import numpy as np
from scipy.sparse.linalg import LinearOperator, lobpcg
from toe_pass13142_flight import bonds

if __name__ == "__main__":
    n, S = int(sys.argv[1]), float(sys.argv[2])
    B, K, f, A = bonds("A15")
    G = np.array(list(np.ndindex(n, n, n)))
    E = np.array([f[b] + np.array(q) - f[a] for a, b, *q in B])
    w = 6 * K / (E**2).sum()
    X = (G[:, None] + f[None]).astype(float)
    N = n**3 * K
    k = 2 * np.pi * G / n
    Lk = np.zeros((n**3, K, K), complex)
    for a, b, *q in B:
        Lk[:, a, b] -= w * np.exp(1j * k @ np.array(q, float))
        Lk[:, a, a] += w
    assert abs(Lk - Lk.conj().transpose(0, 2, 1)).max() < 1e-12
    ev, V = np.linalg.eigh(Lk)

    def func(g):
        """g(Laplacian) acting on columns"""
        M = np.einsum("kab,kb,kcb->kac", V, g(ev), V.conj())

        def go(y):
            y = np.asarray(y)
            z = np.fft.fftn(y.reshape(n, n, n, K, -1), axes=(0, 1, 2)).reshape(n**3, K, -1)
            z = (M @ z).reshape(n, n, n, K, -1)
            return np.fft.ifftn(z, axes=(0, 1, 2)).real.reshape(y.shape)

        return go

    kin = func(lambda e: e * S**2 / 2)
    pre = func(lambda e: 1 / (e * S**2 / 2 + 0.7))
    inv = func(lambda e: np.where(e > 1e-9, 4 * np.pi * K * S / np.maximum(e, 1e-9), 0))
    num = lambda g, p: ((g[0] % n * n + g[1] % n) * n + g[2] % n) * K + p
    X = X.reshape(-1, 3)
    vec = lambda i: ((X - X[i] + n / 2) % n - n / 2) / S

    def point(i, t):
        q = np.zeros(N)
        q[i] = 1
        return func(lambda e: np.where(e > 1e-9, np.exp(-t * e) * 4 * np.pi * K * S / np.maximum(e, 1e-9), 0))(q)

    def shapes(i):
        v = vec(i)
        r = np.linalg.norm(v, axis=1)
        out = [np.exp(-z * r) for z in (0.7, 1.0, 1.4, 2.2)]
        return out + [v[:, c] * np.exp(-z * r) for z in (1.2, 2.2) for c in range(3)]

    def low(pot, guess):
        op = LinearOperator((N, N), matvec=lambda y: kin(y) - pot * y.ravel() if y.ndim == 1 else kin(y) - pot[:, None] * y, matmat=lambda y: kin(y) - pot[:, None] * y, dtype=float)
        pr = LinearOperator((N, N), matvec=pre, matmat=pre, dtype=float)
        v, U = lobpcg(op, guess, M=pr, largest=False, tol=1e-6, maxiter=80)
        return v, U, float(np.linalg.norm(kin(U) - pot[:, None] * U - U * v, axis=0)[0])

    c = num([n // 2] * 3, 0)
    s = np.array(shapes(c)).T
    xi = -2.837297 / (n / S)
    goal = -0.5 - 2 * np.pi / (n / S) ** 3 - xi
    raw = float(low(point(c, 0), s[:, :4])[0][0])
    t0, t1 = 0.03, 0.08
    y0 = low(point(c, t0), s[:, :4])[0][0] - goal
    for _ in range(6):
        pc = point(c, t1)
        v, U, res = low(pc, s[:, :4])
        y1 = v[0] - goal
        if abs(y1) < 1e-5:
            break
        t0, t1, y0 = t1, t1 - y1 * (t1 - t0) / (y1 - y0), y1
    e1 = float(v[0])
    r = np.linalg.norm(vec(c), axis=1)
    # check of the field: r times potential, after removing the constant of the box
    ok = (r > 0.9) & (r < 1.6)
    out = dict(n=n, S=S, box=n / S, texts=N, atom=e1, atom_box=e1 + xi, raw_atom=raw + xi, cloud=float((6 * t1) ** 0.5 / S), residual=res, field=float((r * (pc - xi))[ok].mean()), rows=[])
    print({a: b for a, b in out.items() if a != "rows"}, flush=True)
    seen = {}
    for kind in (0, 1):
        for g in np.ndindex(4, 4, 4):
            i = num(np.array(g) + n // 2, kind)
            R = r[i]
            if 0.75 < R < 4.2:
                seen.setdefault(round(R, 4), i)
    want = [1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.6, 3.2, 4.0]
    pick = sorted({seen[min(seen, key=lambda x: abs(x - z))] for z in want}, key=lambda i: r[i])
    for j in pick:
        pj = point(j, t1)
        pot = pc + pj
        Z = np.array(shapes(c) + shapes(j)).T
        v, U, res = low(pot, np.stack([Z[:, 1] + Z[:, 11], Z[:, 1] - Z[:, 11], Z[:, 2] + Z[:, 12]], 1))
        nn = float(pc[j])
        plus = float(v[0] + nn - e1)
        W = np.column_stack([U, Z])
        W /= np.linalg.norm(W, axis=0)
        o, C = np.linalg.eigh(W.T @ W)
        W = W @ C[:, o > 1e-6] / np.sqrt(o[o > 1e-6])
        h = W.T @ (kin(W) - pot[:, None] * W)
        M = W.shape[1]
        a, b = np.triu_indices(M)
        D = W[:, a] * W[:, b]
        I = np.concatenate([D.T @ inv(D[:, q : q + 40]) for q in range(0, D.shape[1], 40)], 1)
        ix = np.zeros((M, M), int)
        ix[a, b] = ix[b, a] = np.arange(len(a))
        # spin-zero pairs: symmetric 2-electron functions |ab>+|ba>
        nr = np.where(a == b, 0.5**0.5, 1.0)
        H = nr[:, None] * nr[None] * (I[ix[a[:, None], a[None]], ix[b[:, None], b[None]]] + I[ix[a[:, None], b[None]], ix[b[:, None], a[None]]])
        d = np.eye(M)
        H1 = lambda p, q, x, y: h[p[:, None], x[None]] * d[q[:, None], y[None]] + d[p[:, None], x[None]] * h[q[:, None], y[None]]
        H = H + nr[:, None] * nr[None] * (H1(a, b, a, b) + H1(a, b, b, a))
        two = float(np.linalg.eigvalsh((H + H.T) / 2)[0] + nn - 2 * e1)
        out["rows"].append([float(r[j]), plus, two, res])
        print("distance %.3f a0   one electron %.4f   two electrons %.4f  (residual %.1e, orbitals %d)" % (r[j], plus, two, res, M), flush=True)
        json.dump(out, open(f"../data/toe_pass13147_molecule_{n}_{S}.json", "w"), indent=1)
