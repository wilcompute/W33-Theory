"""Pass 13150c: light round the block hole.  A field without mass on the texts of the block hole (13149), calm across the edge (state of least energy for an
even clock).  Whoever stays outside sees only the texts with N > 0.  Added energy E there, counted with the clocks N, raises the entropy by dS; heat
means dS = E / T.  Hawking: T = 1/(8 pi m).  usage: glow.py (needs _hole.npz from the hole run)"""
import json

import numpy as np

if __name__ == "__main__":
    q = np.load("_hole.npz")
    X, T, psi, clock, b = (q[k] for k in ("X", "T", "psi", "N", "b"))
    n = len(X)
    r = np.linalg.norm(X, axis=1)
    a = X[T[:, 1:]] - X[T[:, :1]]
    vol = abs(np.linalg.det(a)) / 6
    g = np.linalg.inv(a).transpose(0, 2, 1)
    g = np.concatenate([-g.sum(1, keepdims=True), g], 1)
    keep = r < r.max() - 1e-6
    p = psi[T].mean(1)
    c = clock[T].mean(1)

    def stiff(w):
        K = np.zeros((n, n))
        k = np.einsum("t,tax,tbx->tab", vol * p**2 * w, g, g)
        np.add.at(K, (T[:, :, None], T[:, None, :]), k)
        return K

    V = np.bincount(T.ravel(), np.repeat(vol * p**6 / 4, 4), n)
    inside = r < r.max() - 0.4  # field zero at the outer wall
    ix = np.where(inside)[0]
    K, KN = (stiff(w)[np.ix_(ix, ix)] for w in (1.0, c))
    V, N, r = V[ix], clock[ix], r[ix]
    s = V**-0.5
    w2, U = np.linalg.eigh(s[:, None] * K * s)
    w = np.sqrt(w2)
    o = np.where(N > 0)[0]
    A, B = (U[o] * (0.5 / w)) @ U[o].T, (U[o] * (0.5 * w)) @ U[o].T
    KN = (s[:, None] * KN * s)[np.ix_(o, o)]
    N, r = N[o], r[o]
    ea, ua = np.linalg.eigh(A)
    h = (ua * np.sqrt(ea)) @ ua.T
    hi = (ua / np.sqrt(ea)) @ ua.T
    nu, W = np.linalg.eigh(h @ B @ h)
    nu = np.sqrt(np.maximum(nu, 0.25))
    print("texts", n, "outside", len(o), "largest nu", nu.max())
    # S = sum s(nu), K = p' G p / 2 ... : dS = tr(HX dX) + tr(HP dP), eps(nu) = log((nu+1/2)/(nu-1/2))
    eps = np.log((nu + 0.5) / np.maximum(nu - 0.5, 1e-13))
    P1 = h @ W  # momentum side
    X1 = hi @ W
    out = dict(mass=2 * float(b), texts=int(n), outside=len(o), rows=[])
    beta = 8 * np.pi * 2 * float(b)
    for c0 in (0.3, 0.6, 1.0, 1.5, 2.0):
        for wd in (0.6, 0.9):
            f = np.exp(-((r - b - c0) ** 2) / 2 / wd**2) * V[o] ** 0.5
            f /= np.linalg.norm(f)
            # state displaced in place (dX = f f') and in motion (dP = f f')
            dsx = 0.5 * ((X1.T @ f) ** 2 * eps * nu).sum()
            dsp = 0.5 * ((P1.T @ f) ** 2 * eps / nu).sum()
            ex, ep = 0.5 * f @ KN @ f, 0.5 * (N * f * f).sum()
            out["rows"].append(dict(place=c0, width=wd, still=float(dsx / ex / beta), moving=float(dsp / ep / beta)))
            print(out["rows"][-1])
    json.dump(out, open("../data/toe_pass13150_glow.json", "w"), indent=1)
