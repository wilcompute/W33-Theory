"""Pass 13133b: why do records in a slice grow too fast when events get denser?  Slices of 13132, but
only a share f of the allowed waves is kept (each time the cleanest = largest ones), same reader.
If waves next to the limit are mostly dice noise, the growth per doubling must fall to the edge law
(2+1: 1.26, 3+1: 1.41) once they are left out.
exact: the largest waves against the smooth-space rule, value of wave number n ~ n^-1 (mass 0: rho/(2 pi^..)).
args: d N seeds"""
import json
import sys
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
from toe_pass13127_confirm import ent
from toe_pass13132_strip import RING, depth

LS = (0.3, 0.4, 0.5)
FS = (1.0, 0.5, 0.25, 0.125)


def one(d, N, s):
    r = np.random.default_rng([d, N, s, 41])
    q = r.random((3 * N, 2)) - 0.5
    q = q[abs(q).sum(1) < 0.5][:N]
    X = np.column_stack([q, r.random((N, d - 2)) * RING])
    X = X[np.argsort(X[:, 0])]
    rho = N / (0.5 * RING ** (d - 2))
    C = np.zeros((N, N), np.float32)
    for i in range(N):
        D = abs(X[i + 1 :] - X[i])
        D[:, 2:] = np.minimum(D[:, 2:], RING - D[:, 2:])
        C[i, i + 1 :] = D[:, 0] ** 2 >= (D[:, 1:] ** 2).sum(1)
    if d == 3:
        m = C @ C + 2 * C
        K = np.where(C > 0, (np.pi * rho / (12 * np.maximum(m, 1))) ** (1 / 3) / (2 * np.pi), 0).astype(np.float32)
    else:
        K = np.where((C @ C) > 0.5, 0, C) * np.float32(np.sqrt(rho) / (2 * np.pi * 6**0.5))
    A = K - K.T
    h0 = depth(X, C)
    k = round(N / h0) + 1
    w, V = eigsh(LinearOperator((N, N), matvec=lambda v: 1j * (A @ v.real.astype(np.float32) + 1j * (A @ v.imag.astype(np.float32))), dtype=np.complex64), k=k, which="LA", tol=1e-4)
    o = np.argsort(-w)
    w, V = w[o], V[:, o]
    H = 2 * (abs(X[:, 0]) + abs(X[:, 1]))
    rows = []
    for f in FS:
        n = max(2, round(f * (k - 1)))
        cut = float(w[n - 1 : n + 1].mean())
        for l in LS:
            i = np.nonzero(H < l)[0]
            if len(i) > 2700:
                continue
            Y = V[i, :n]
            W = (Y * w[:n]) @ Y.conj().T
            S, m = ent(W - W.conj(), W, cut * l)
            rows.append(dict(f=f, l=l, S=float(S), waves=n))
    return dict(d=d, N=N, seed=s, ticks=h0, spectrum=(w / N).tolist()[:: max(1, k // 40)], rows=rows)


if __name__ == "__main__":
    d, N, a, b = map(int, sys.argv[1:])
    R = []
    for s in range(a, b):
        t = time.time()
        R.append(one(d, N, s))
        json.dump(R, open(f"data/toe_pass13133_waves_{d}_{N}_{a}.json", "w"), indent=1)
        print(d, N, s, "ticks", R[-1]["ticks"], round(time.time() - t), "s", [(x["f"], x["l"], round(x["S"], 1)) for x in R[-1]["rows"] if x["l"] == 0.4], flush=True)
