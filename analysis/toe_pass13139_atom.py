"""Pass 13139b: a hydrogen atom in the five-letter space.  Nothing but places and neighbours (A15 graph).
ticks : the charge at one place ticks; every place passes its ticks on evenly to its neighbours.  Their mean stock phi: L phi = source.
electron: hops evenly to neighbours (kinetic t L) and turns its phase by q phi per step:  H = t L - q phi.
Continuum expectation: L = -D nabla^2, phi = 1/(4 pi D n r) + const (n = 8 places per cell), Q = q/(4 pi D n), a0 = 2 t D/Q,
E_j = -Q^2/(4 t D j^2) + const.   Tested against smooth space in the same ball: 1s, 2s (feel the charge's own place) and 2p (does not)."""
import json
import sys

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import cg, eigsh
from toe_pass13139_round import A15, band, bonds


def ball(R):
    m = int(R) + 2
    G = np.stack(np.meshgrid(*[np.arange(-m, m + 1)] * 3, indexing="ij"), -1).reshape(-1, 3)
    n = 2 * m + 1
    P = (G[:, None] + A15[None]).reshape(-1, 3)
    ok = (P**2).sum(1) < R * R
    ix = np.full(len(P), -1)
    ix[ok] = np.arange(ok.sum())
    I, J = [], []
    for i, j, d in bonds():
        h = np.rint(d + A15[i] - A15[j]).astype(int)
        a = np.arange(len(G)) * 8 + i
        g = G + h
        c = (np.abs(g) <= m).all(1)
        b = (((g[:, 0] + m) * n + g[:, 1] + m) * n + g[:, 2] + m) * 8 + j
        a, b = a[c], b[c]
        z = ok[a] & ok[b]
        I.append(ix[a[z]])
        J.append(ix[b[z]])
    I, J = np.concatenate(I), np.concatenate(J)
    N = ok.sum()
    deg = np.tile([12, 12] + [14] * 6, len(G))[ok]
    return P[ok], (diags(deg.astype(float)) - coo_matrix((np.ones(len(I)), (I, J)), shape=(N, N))).tocsr()


def atom(a):
    a0, f = a
    D = band(np.array([1e-3, 0, 0]), bonds()) / 1e-6
    P, L = ball(f * a0)
    r = np.linalg.norm(P, axis=1)
    s = np.zeros(len(P))
    s[np.argmin(r)] = 1
    phi, info = cg(L, s, rtol=1e-9, maxiter=20000)
    z = (r > 1.5) & (r < f * a0 / 2)
    slope = np.polyfit(1 / r[z], phi[z], 1)[0] * 4 * np.pi * D * 8  # 1 if the ticks thin out as 1/(4 pi D n r)
    Q = 2 * D / a0  # t = 1
    H = L - diags(Q * 4 * np.pi * D * 8 * phi)
    Ry = Q * Q / (4 * D)
    out = {}
    for nm, l, v0, k in (("s", 0, np.exp(-r / a0) + 0.1 * np.exp(-r / (2 * a0)), 2), ("p", 1, P[:, 0] * np.exp(-r / (2 * a0)), 1)):
        E = np.sort(eigsh(H, k, which="SA", tol=1e-6, ncv=40, v0=v0, maxiter=4000, return_eigenvectors=False))
        out[nm] = (E / Ry).tolist()
        out[nm + "_smooth"] = radial(l, f)[:k].tolist()
    return dict(a0=a0, radius=f * a0, places=len(P), cg=int(info), tick_law=float(slope), **out)


def radial(l, f, n=20000):
    """smooth space, same ball: -u'' + l(l+1)/r^2 u - 2 (1/r - 1/f) u = E u  (units a0, Ry)"""
    h = f / (n + 1)
    x = h * np.arange(1, n + 1)
    return eigh_tridiagonal(2 / h**2 + l * (l + 1) / x**2 - 2 * (1 / x - 1 / f), -np.ones(n - 1) / h**2, select="i", select_range=(0, 2), eigvals_only=True)


if __name__ == "__main__":
    out = []
    for a in [(1.0, 11), (1.5, 11), (2.0, 11), (3.0, 11), (4.0, 10)][: int(sys.argv[1])]:
        x = atom(a)
        out.append(x)
        print({k: np.round(v, 4).tolist() if k != "places" else v for k, v in x.items()}, flush=True)
        json.dump(out, open("../data/toe_pass13139_atom.json", "w"), indent=1)
