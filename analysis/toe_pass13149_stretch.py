"""Pass 13149b: two side tests for "entanglement follows the surface", exact on the A15 floor (4^3 cells, 512 texts), sea of the single electron.
1) Stretch only the lengths, not the list: l = l0 exp(phi), phi a smooth bump; the pull between texts goes like exp(-(phi_i + phi_j)/2).  The surface in
metres changes; does the entropy?  2) Is the empty sea the state of largest entropy for given K?  For any change of state S - S0 - (<K> - <K0>) <= 0 is
a theorem (positive relative entropy); K = log(1/C - 1).  Tried on random changes, warm states and added electrons.  usage: stretch.py"""
import json

import numpy as np
from toe_pass13144_twin import F, K, bloch

if __name__ == "__main__":
    n = 4
    G = np.array(list(np.ndindex(n, n, n)))
    ks = 2 * np.pi * (G + 0.5) / n
    X = (G[:, None] + F[None]).reshape(-1, 3)
    H = np.zeros((n**3, 4 * K, n**3, 4 * K), np.complex64)
    ph = np.exp(1j * G @ ks.T)
    B = np.array([bloch(k, 0, 0.5)[0] for k in ks])
    # the phase in bloch may use true places: exp(i k x)
    fr = np.exp(1j * np.repeat(X, 4, 0).reshape(n**3, 4 * K, 3) @ ks.T)
    H = np.einsum("axk,byk,kxy->axby", fr, fr.conj(), B, optimize=True).reshape(4 * len(X), -1) / n**3
    assert abs(H - H.conj().T).max() < 1e-9
    reach = np.linalg.norm((lambda q: q - n * np.round(q / n))(X[:, None] - X[None]), axis=2)
    far = abs(H).reshape(len(X), 4, len(X), 4).max((1, 3))
    print("longest pull", reach[far > 1e-6].max())
    half = lambda x: np.where((x > 1e-12) & (x < 1 - 1e-12), -(x * np.log(np.clip(x, 1e-300, 1)) + (1 - x) * np.log(np.clip(1 - x, 1e-300, 1))), 0).sum()
    d = X - 2.0
    r = np.linalg.norm(d, axis=1)
    out = dict(stretch=[], change=[])

    def sea(phi):
        s = np.repeat(np.exp(-phi / 2), 4)
        e, v = np.linalg.eigh(s[:, None] * H * s[None])
        v = v[:, e < 0]
        return v @ v.conj().T

    C0 = sea(0 * r)
    a = far > 1e-6
    np.fill_diagonal(a, False)
    for amp in (0.2, 0.4, -0.4):
        phi = amp * np.exp(-(r**2) / 2 / 1.2**2)
        C1 = sea(phi)
        for R in (1.0, 1.25, 1.5):
            q = np.where(r < R)[0]
            ix = (4 * q[:, None] + np.arange(4)).ravel()
            s0, s1 = (float(half(np.linalg.eigvalsh(C[np.ix_(ix, ix)]))) for C in (C0, C1))
            area = float(np.exp(2 * amp * np.exp(-(R**2) / 2 / 1.2**2)))
            out["stretch"].append(dict(amp=amp, R=R, texts=len(q), S=s0, S_ratio=s1 / s0, area_ratio=area))
            print(out["stretch"][-1])
    q = np.where(r < 1.25)[0]
    ix = (4 * q[:, None] + np.arange(4)).ravel()
    c, U = np.linalg.eigh(C0[np.ix_(ix, ix)])
    c = np.clip(c, 1e-9, 1 - 1e-9)
    k = np.log(1 / c - 1)
    s0 = half(c)
    rng = np.random.default_rng(1)
    e, v = np.linalg.eigh(H)
    for kind in ("random", "warm", "electron", "curved list of pulls"):
        for z in (0.05, 0.2, 0.5):
            if kind == "random":
                m = rng.normal(size=(len(c), 200)) + 1j * rng.normal(size=(len(c), 200))
                m, _ = np.linalg.qr(m)
                w = (1 - z) * U @ np.diag(c) @ U.conj().T + z * m @ m.conj().T
            else:
                if kind == "warm":
                    f = 1 / (np.exp(np.clip(e / z, -200, 200)) + 1)
                elif kind == "electron":
                    f = np.where(e < 0, 1.0, 0)
                    f[np.argsort(np.where(e > 0, e, 9e9))[:8]] = z
                if kind == "curved list of pulls":
                    w = sea(z * np.cos(2 * np.pi * X[:, 0] / n + 1))[np.ix_(ix, ix)]
                else:
                    w = ((v[ix] * f) @ v[ix].conj().T)
            ds = half(np.clip(np.linalg.eigvalsh(w), 0, 1)) - s0
            dk = float(((np.einsum("ji,jk,ki->i", U.conj(), w, U, optimize=True).real - c) * k).sum())
            out["change"].append(dict(kind=kind, size=z, dS=float(ds), dK=dk, balance=float(ds - dk)))
            print(out["change"][-1], flush=True)
    json.dump(out, open("../data/toe_pass13149_stretch.json", "w"), indent=1, default=float)
