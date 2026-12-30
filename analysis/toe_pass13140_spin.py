"""Pass 13140b: spin without spin.  A wave living on texts, pairs, trios and families at once; one step goes up or down by one parent
(D = d + d*, d = signed sum over the parts; Dirac-Kaehler).  Long waves have 1+3+3+1 = 8 slow kinds.  Three speeds a (text-pair),
b (pair-trio), c (trio-family), read off exactly at small k.  One weight per number of parents makes them equal.
Test 1: magnetic field through a slab n x n x 1 (phase per pair): no spin: lowest E^2/B = 1; spin with g = 2: 4 x flux levels at 0,
next group at E^2/2B = 1.   Test 2: atom in the slab, V = -g/r, mass +m on texts and trios, -m on pairs and families:
levels must be Dirac's flat hydrogen E/m = [1+(g/(k+s))^2]^(-1/2), s^2 = j^2-g^2, j = 1/2, 3/2."""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import bmat, coo_matrix, diags
from scipy.sparse.linalg import eigsh
from toe_pass13140_cell import cell


def build(name, n, flux=0, k=(0, 0, 0)):
    """d0, d1, d2 on the torus n[0] x n[1] x n[2]; field along z; k = twist per cell"""
    C, f, A = cell(name)
    n = np.array(n)
    S = [dict() for _ in range(4)]
    B = 2 * np.pi * flux / (n[0] * n[1])
    pos = lambda v: np.array(v[:3]) + f[v[3]]

    def key(t):
        s = np.floor_divide(t[0][:3], n) * n
        return tuple((a - s[0], b - s[1], c - s[2], p) for a, b, c, p in t), s

    for t in C:
        for g in np.ndindex(*n):
            u = sorted((a + g[0], b + g[1], c + g[2], p) for a, b, c, p in t)
            for q in range(1, 5):
                for x in combinations(u, q):
                    S[q - 1].setdefault(key(x)[0], len(S[q - 1]))
    d = []
    for q in range(1, 4):
        I, J, V = [], [], []
        for x, i in S[q].items():
            for m in range(q + 1):
                y = x[:m] + x[m + 1 :]
                ky, s = key(y)
                x0, y0 = pos(x[0]), pos(y[0])
                ph = B * s[0] * y0[1] + np.dot(k, s) - (B * (x0[0] + y0[0]) / 2 * (y0[1] - x0[1]))
                I.append(i)
                J.append(S[q - 1][ky])
                V.append((-1) ** m * np.exp(1j * ph))
        V = np.array(V)
        d.append(coo_matrix((V if flux or np.any(k) else V.real, (I, J)), shape=(len(S[q]), len(S[q - 1]))).tocsr())
    mid = [np.array([np.mean([pos(v) for v in x], 0) for x in s]) for s in S]
    return d, mid


def speeds(name, k=1e-3, u=(1, 0, 0)):
    u = np.array(u) / np.linalg.norm(u)
    d, _ = build(name, (1, 1, 1), k=k * u)
    s = [np.linalg.svd(x.toarray(), compute_uv=False) for x in d]
    s = [np.sort(x[x > 1e-9]) / k for x in s]
    return [float(s[0][0]), float(s[1][0]), float(s[1][1]), float(s[2][0])]


def dirac(d, w):
    g = [w[i] * d[i] for i in range(3)]
    return bmat([[None, g[0].getH(), None, None], [g[0], None, g[1].getH(), None], [None, g[1], None, g[2].getH()], [None, None, g[2], None]]).tocsc()


def flat_dirac(n, m, pot, N=26):
    """Dirac's own equation in the same box, plane waves, both signs of the turning sense (each level below is expected 4 times)"""
    x = np.array(list(np.ndindex(N, N))) * n / N
    k = np.fft.fftfreq(N, 1 / N) * 2 * np.pi / n
    F = np.exp(1j * np.outer(k, np.arange(N) * n / N)) / np.sqrt(N)
    p = F.conj().T @ np.diag(k) @ F
    p = p.conj()
    px, py = np.kron(p, np.eye(N)), np.kron(np.eye(N), p)
    V = np.diag(pot(x))
    I = np.eye(N * N)
    e = np.linalg.eigvalsh(np.block([[V + m * I, px - 1j * py], [px + 1j * py, V - m * I]]))
    return e[e > -0.3 * m][:7].tolist()


if __name__ == "__main__":
    nm = "A15"
    sp = {str(u): speeds(nm, u=u) for u in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 3))}
    for u, v in sp.items():
        print("speeds a,b,b,c along", u, np.round(v, 5))
    a, b, _, c = sp["(1, 0, 0)"]
    tuned, equal = [1 / a, 1 / b, 1 / c], [1 / a] * 3
    out = dict(speeds=sp, field=[], atom=[])
    if "field" in sys.argv:
        for n, fl in ((5, (1, 2)), (7, (1, 2))):
            for flux in fl:
                d, _ = build(nm, (n, n, 1), flux)
                B = 2 * np.pi * flux / n**2
                L = (d[0].getH() @ d[0] / a**2).tocsc()
                e0 = np.sort(eigsh(L, flux + 1, sigma=-1e-3, return_eigenvectors=False)) / B
                for lab, w in (("tuned", tuned), ("equal", equal)):
                    D = dirac(d, w)
                    e = np.sort(np.abs(eigsh(D, 4 * flux + 8, sigma=1e-5, return_eigenvectors=False)) ** 2)[: 4 * flux + 4] / (2 * B)
                    out["field"].append(dict(n=n, flux=flux, B=B, weights=lab, no_spin=e0.tolist(), spin=e.tolist()))
                    print("n", n, "flux", flux, lab, "no spin E^2/B", e0.round(4)[:flux], "spin E^2/2B", e.round(4).tolist(), flush=True)
    if "atom" in sys.argv:
        g, r0, m = 1.2, 1.5, 1.3
        for n in (8, 10, 12):
            d, mid = build(nm, (n, n, 1))
            pot = lambda x: -g / np.sqrt((lambda z: ((z - n * np.round(z / n)) ** 2).sum(1))(x[:, :2] - n / 2 - 0.13) + r0**2)
            H = dirac(d, tuned) + diags(np.concatenate([pot(mid[i]) + (m if i % 2 == 0 else -m) for i in range(4)]))
            lev = flat_dirac(n, m, pot)
            e = np.sort(eigsh(H.tocsc(), 24, sigma=lev[0] + 0.12, return_eigenvectors=False))
            out["atom"].append(dict(n=n, m=m, g=g, r0=r0, levels=e.tolist(), dirac=lev))
            print("n", n, "Dirac", np.round(lev, 4).tolist(), "mistake wave", e.round(4).tolist(), flush=True)
    json.dump(out, open("../data/toe_pass13140_spin%s.json" % ("_atom" if "atom" in sys.argv else ""), "w"), indent=1)
