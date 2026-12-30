"""Pass 13142c: does light push electrons?  A15 floor, n1 x n2 x n2 cells, closed on itself.  Electron = wave on texts, pairs, trios, families
(13140); light = E and A on pairs with the magnetic part d A on trios (13141).  Each text may choose its own zero of phase; to compare the
phases of two texts a number on the pair is needed: A.  That alone fixes the coupling.  Energy
  sum_j psi_j* D(q_j A) psi_j + E^2/2 + (w d1 A)^2/2,  Gauss: what leaves a text through its pairs = its charge (minus the even background).
Two lumps at rest at distance R: opposite and equal charges; acceleration against the law of the still field on the same floor."""
import json
import sys

import numpy as np
from scipy.sparse import bmat, diags
from scipy.sparse.linalg import cg
from toe_pass13140_spin import build

if __name__ == "__main__":
    n = (10, 5, 5)
    a, b, c = 0.8660254, 0.31839, 0.18905
    w = [1 / a, 1 / b, 1 / c]
    d, mid = build("A15", n)
    d = [x.tocsr() for x in d]
    N = [d[0].shape[1], *(x.shape[0] for x in d)]
    o = np.cumsum([0, *N])
    # first text of every carrier and the pair (first text of x -> first text of its part) used for the phase
    first = [np.arange(N[0])]
    d0 = d[0].tocoo()
    tail = np.zeros(N[1], int)
    head = np.zeros(N[1], int)
    tail[d0.row[d0.data < 0]] = d0.col[d0.data < 0]
    head[d0.row[d0.data > 0]] = d0.col[d0.data > 0]
    from toe_pass13140_spin import cell

    # rebuild the lists of carriers to know their first texts
    from itertools import combinations

    C, f, A3 = cell("A15")
    nn = np.array(n)
    S = [dict() for _ in range(4)]

    def key(t):
        s = np.floor_divide(t[0][:3], nn) * nn
        return tuple((x[0] - s[0], x[1] - s[1], x[2] - s[2], x[3]) for x in t)

    for t in C:
        for g in np.ndindex(*n):
            u = sorted((x[0] + g[0], x[1] + g[1], x[2] + g[2], x[3]) for x in t)
            for q in range(1, 5):
                for x in combinations(u, q):
                    S[q - 1].setdefault(key(x), len(S[q - 1]))
    num = lambda v: S[0][key((v,))]
    own = np.concatenate([[num(x[0]) for x in s] for s in S])  # text that carries the charge of each carrier
    I, J, V, L = [], [], [], []  # D entries upper part and the pair whose phase they carry (-1 none)
    for q in range(1, 4):
        for x, i in S[q].items():
            for m in range(q + 1):
                y = x[:m] + x[m + 1 :]
                I.append(o[q] + i)
                J.append(o[q - 1] + S[q - 1][key(y)])
                V.append((-1) ** m * w[q - 1])
                L.append(S[1][key((x[0], x[1]))] if m == 0 else -1)
    I, J, V, L = map(np.array, (I, J, V, L))
    lk = np.where(L >= 0)[0]
    M0 = 3.0
    mass = np.concatenate([np.full(N[i], M0 if i % 2 == 0 else -M0) for i in range(4)])
    from scipy.sparse import coo_matrix

    # fixed pattern of the wave operator; only the numbers change with the phases
    nz = len(V)
    rows, cols = np.concatenate([I, J, np.arange(o[4])]), np.concatenate([J, I, np.arange(o[4])])
    pat = coo_matrix((np.arange(1, len(rows) + 1), (rows, cols)), shape=(o[4],) * 2).tocsr()
    assert pat.nnz == len(rows)
    order = pat.data - 1
    H0 = pat.astype(complex)

    def ham(phi):
        z = V.astype(complex)
        z[lk] *= np.exp(1j * phi[L[lk]])  # value of the part at its first text = x[1], brought to x[0]
        H = H0.copy()
        H.data = np.concatenate([z, z.conj(), mass])[order]
        return H

    def current(psi, phi):
        """d energy / d phi on each pair"""
        z = 1j * V[lk] * np.exp(1j * phi[L[lk]]) * psi[I[lk]].conj() * psi[J[lk]]
        return np.bincount(L[lk], 2 * z.real, minlength=N[1])

    X = mid[0]
    Lp = (d[0].T @ d[0]).tocsr()
    curl2 = (w[1] ** 2 * d[1].T @ d[1]).tocsr()
    w0 = w[0]
    dens = lambda psi: np.bincount(own, abs(psi) ** 2, minlength=N[0])
    far = lambda x, c: (lambda z: z - nn * np.round(z / nn))(x - c)

    def lump(ctr, s=1.2):
        psi = np.zeros(o[4], complex)
        psi[: N[0]] = np.exp(-(far(X, ctr) ** 2).sum(1) / (4 * s * s))
        H = ham(np.zeros(N[1]))
        for _ in range(2):  # (H + M) removes most of the lower side of the energies without adding short waves
            psi = H @ psi + M0 * psi
            psi /= np.linalg.norm(psi)
        return psi

    def field(rho):
        u, _ = cg(Lp, rho - rho.mean(), rtol=1e-10)
        return u

    def centre(psi, ctr):
        p = dens(psi)
        return (p @ far(X, ctr)) / p.sum()

    out = []
    R = 3.2
    c1, c2 = np.array([5 - R / 2, 2.6, 2.4]), np.array([5 + R / 2, 2.6, 2.4])
    dt, steps = 0.03, int(sys.argv[1]) if len(sys.argv) > 1 else 200
    e2 = 90.0
    for q1, q2 in ((1, -1), (1, 1), (0, 0)):
        p1, p2 = lump(c1), lump(c2)
        q = np.array([q1, q2]) * np.sqrt(e2)
        phi = np.zeros(N[1])
        E = -(d[0] @ field(q[0] * dens(p1) + q[1] * dens(p2)))
        gauss = lambda: float(abs(d[0].T @ E + (lambda r: r - r.mean())(q[0] * dens(p1) + q[1] * dens(p2))).max())
        energy = lambda: float((p1.conj() @ (ham(q[0] * phi) @ p1)).real + (p2.conj() @ (ham(q[1] * phi) @ p2)).real + 0.5 * E @ E + 0.5 * phi @ (curl2 @ phi))
        g0, e0 = gauss(), energy()
        x0 = centre(p1, c1), centre(p2, c2)
        # expected push from the still field of the partner on the same floor
        u = field(q[1] * dens(p2))
        r1 = dens(p1)
        h = 0.25
        shift = lambda s: dens(lump(c1 + np.array([s, 0, 0]))) @ u
        push = -(shift(h) - shift(-h)) / (2 * h) * q[0] if q1 else 0.0
        tr = []
        H1, H2 = ham(q[0] * phi), ham(q[1] * phi)
        for k in range(steps):  # split step: half field, wave by Taylor series, half field
            def fieldstep(h):
                j = q[0] * current(p1, q[0] * phi) + q[1] * current(p2, q[1] * phi)
                return E - h * (curl2 @ phi + j)

            E = fieldstep(dt / 2)
            phi = phi + dt / 2 * E
            if q1:
                H1, H2 = ham(q[0] * phi), ham(q[1] * phi)
            for j, H in ((0, H1), (1, H2)):
                p = p1 if j == 0 else p2
                t, s = p, p
                for m in range(1, 9):
                    t = -1j * dt / m * (H @ t)
                    s = s + t
                if j == 0:
                    p1 = s
                else:
                    p2 = s
            phi = phi + dt / 2 * E
            E = fieldstep(dt / 2)
            if k % 10 == 9:
                tr.append([(k + 1) * dt, float(centre(p1, c1)[0] - x0[0][0]), float(centre(p2, c2)[0] - x0[1][0])])
        t = np.array(tr)
        m = t[:, 0] < 4.6
        acc = [float(2 * (t[m, 0] ** 2 @ t[m, i]) / (t[m, 0] ** 4).sum()) for i in (1, 2)]
        out.append(dict(charges=[q1, q2], acc=acc, push=float(push) / M0, track=tr, gauss=[g0, gauss()], energy=[e0, energy()], alone=[float((lump(c1).conj() @ (ham(0 * phi) @ lump(c1))).real), M0], norm=[float(np.linalg.norm(p1)), float(np.linalg.norm(p2))]))
        print("charges", q1, q2, "acceleration %.4f %.4f" % tuple(acc), "still field predicts %.4f" % (push / M0), "moves", np.round(tr[-1], 3), "Gauss error %.1e -> %.1e" % (g0, gauss()), "energy %.4f -> %.4f" % (e0, energy()), flush=True)
        json.dump(out, open("../data/toe_pass13142_push.json", "w"), indent=1)
