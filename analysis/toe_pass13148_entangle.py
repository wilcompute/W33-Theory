"""Pass 13148b: does entanglement supply Einstein's law?  Jacobson (2015): if (1) the entropy of a ball grows with its surface, S = eta * area, and (2) a
small change of state obeys dS = d<K> with K = 2 pi * sum (R^2 - r^2)/(2R) * energy density, then "entropy of small balls is at its maximum" IS
Einstein's equation, with G = 1/(4 eta).  Test (1) and (2) for the filled sea of the single electron (massless) on the A15 floor.
usage: entangle.py CELLS WILSON"""
import json
import sys

import numpy as np
from toe_pass13144_twin import AB, B, C, E, F, K, L, al, be, bloch

if __name__ == "__main__":
    n, r = int(sys.argv[1]), float(sys.argv[2])
    G = np.array(list(np.ndindex(n, n, n)))
    ks = 2 * np.pi * (G + 0.5) / n  # half shifted: no state at zero energy
    P = np.zeros((n**3, 4 * K, 4 * K), complex)
    ev = np.zeros((n**3, 4 * K))
    Vs = np.zeros((n**3, 4 * K, 4 * K), complex)
    for i, k in enumerate(ks):
        H = bloch(k, 0, r)[0]
        ev[i], Vs[i] = np.linalg.eigh(H)
        v = Vs[i][:, ev[i] < 0]
        P[i] = v @ v.conj().T
    c0 = np.full(3, n / 2)
    X = (G[:, None] + F[None]).reshape(-1, 3)
    kind = np.tile(np.arange(K), n**3)
    cellno = np.repeat(np.arange(n**3), K)
    out = dict(n=n, wilson=r, rows=[])
    # excitations: one slow electron added, sums of a few lowest waves gathered near the middle
    low = [(i, b) for i in range(n**3) for b in range(4 * K) if 0 < ev[i, b] < 1.01 * ev[ev > 0].min()]
    # weight of the pairs' energy
    for R in (1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5):
        d = X - c0
        reg = np.where(np.linalg.norm(d, axis=1) < R)[0]
        N = len(reg)
        x = X[reg]
        Ph = np.exp(1j * (x @ ks.T))  # texts x k
        cor = np.zeros((4 * N, 4 * N), complex)
        kd = kind[reg]
        for a in range(K):
            for b in range(K):
                ia, ib = np.where(kd == a)[0], np.where(kd == b)[0]
                Q = P[:, 4 * a : 4 * a + 4, 4 * b : 4 * b + 4]
                g = np.einsum("ik,jk,kxy->ixjy", Ph[ia], Ph[ib].conj(), Q, optimize=True) / n**3
                ii = (4 * ia[:, None] + np.arange(4)).ravel()
                jj = (4 * ib[:, None] + np.arange(4)).ravel()
                cor[np.ix_(ii, jj)] = g.reshape(4 * len(ia), 4 * len(ib))
        c, U = np.linalg.eigh(cor)
        S = lambda q: float(-(q[(q > 1e-14) & (q < 1 - 1e-14)] * np.log(q[(q > 1e-14) & (q < 1 - 1e-14)])).sum() - ((1 - q[(q > 1e-14) & (q < 1 - 1e-14)]) * np.log(1 - q[(q > 1e-14) & (q < 1 - 1e-14)])).sum())
        s0 = S(c)
        # local rule: pairs inside the ball, weight at the middle of the pair, radius from the volume actually held
        Re = (3 * N / K / (4 * np.pi)) ** (1 / 3)
        pos = {tuple(np.round(y * 4).astype(int)): i for i, y in enumerate(x)}
        KL = np.zeros((4 * N, 4 * N), complex)
        for (a, b), e, w, l in zip(AB, E, C, L):
            h = w * (-1j * np.tensordot(e, al, 1) - r * l * be) / 2
            for i in np.where(kd == a)[0]:
                m2 = ((x[i] + e / 2 - c0) ** 2).sum()
                f = 2 * np.pi * max(Re**2 - m2, 0) / (2 * Re)
                KL[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] += r * w * l * be / 2 * f
                j = pos.get(tuple(np.round((x[i] + e) * 4).astype(int)))
                if j is not None:
                    KL[4 * i : 4 * i + 4, 4 * j : 4 * j + 4] += h * f
        # change of state: a small share p of one extra slow electron (mean over the lowest waves; both ways of moving)
        dC = np.zeros_like(cor)
        for i, b in low:
            v = (Ph[:, i][:, None] * Vs[i][:, b].reshape(K, 4)[kd]).ravel() / n**1.5
            dC += np.outer(v, v.conj()) / len(low)
        p = 1e-3
        dS = (S(np.clip(np.linalg.eigvalsh(cor + p * dC), 0, 1)) - s0) / p
        c1 = np.clip(c, 1e-13, 1 - 1e-13)
        first = float(((np.log((1 - c1) / c1)) * np.einsum("ij,ik,kj->j", U.conj(), dC, U, optimize=True).real).sum())
        local = float(np.trace(KL @ dC).real)
        smooth = 2 * np.pi * float(ev[ev > 0].min()) / n**3 * (4 * np.pi * Re**4 / 15)
        out["rows"].append(dict(R=R, texts=N, Re=float(Re), S=s0, per_area=s0 / (4 * np.pi * Re**2), dS=dS, first_law=first, local=local, smooth=smooth))
        print({a: round(b, 5) for a, b in out["rows"][-1].items()}, flush=True)
    q = out["rows"]
    A = np.array([[x["Re"] ** 2 * 4 * np.pi, 1] for x in q])
    z = np.linalg.lstsq(A, np.array([x["S"] for x in q]), rcond=None)[0]
    out.update(eta=float(z[0]), const=float(z[1]), G=float(1 / 4 / z[0]))
    print({a: out[a] for a in ("eta", "const", "G")})
    json.dump(out, open(f"../data/toe_pass13148_entangle_{n}_{r}.json", "w"), indent=1)
