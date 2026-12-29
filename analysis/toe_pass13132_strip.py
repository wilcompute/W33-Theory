"""Pass 13132d: records of space in 3+1 with a region that shows the law earlier.  Balls of 13131 change edge and inside together.  Strip: |x|<l/2, the other directions closed in rings of length RING; its edge is two planes of fixed size whatever l.  Edge law: records stop growing with l.  Inside law: they grow like l (space) or l^2 (space-time).
Same single limit on waves as in 13130/13131.  argument: d N seeds"""
import json, sys, time, numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from toe_pass13127_confirm import ent
RING = .6; LS = (.15, .2, .25, .3, .4, .5, .6, .7)


def depth(X, C): h = np.ones(len(X), int); [h.__setitem__(i, 1 + (h[:i][C[:i, i] > 0].max() if (C[:i, i] > 0).any() else 0)) for i in range(1, len(X))]; return int(h.max())


def one(d, N, s):
    r = np.random.default_rng([d, N, s, 41]); q = r.random((3 * N, 2)) - .5; q = q[abs(q).sum(1) < .5][:N]; X = np.column_stack([q, r.random((N, d - 2)) * RING]); X = X[np.argsort(X[:, 0])]; rho = N / (.5 * RING**(d - 2)); C = np.zeros((N, N), np.float32)
    for i in range(N): D = abs(X[i + 1:] - X[i]); D[:, 2:] = np.minimum(D[:, 2:], RING - D[:, 2:]); C[i, i + 1:] = D[:, 0]**2 >= (D[:, 1:]**2).sum(1)
    if d == 3: m = C @ C + 2 * C; K = np.where(C > 0, (np.pi * rho / (12 * np.maximum(m, 1)))**(1 / 3) / (2 * np.pi), 0).astype(np.float32)
    else: K = np.where((C @ C) > .5, 0, C) * np.float32(np.sqrt(rho) / (2 * np.pi * 6**.5))
    A = K - K.T; h0 = depth(X, C); k = round(N / h0) + 1; w, V = eigsh(LinearOperator((N, N), matvec=lambda v: 1j * (A @ v.real.astype(np.float32) + 1j * (A @ v.imag.astype(np.float32))), dtype=np.complex64), k=k, which="LA", tol=1e-4); o = np.argsort(-w); w, V = w[o], V[:, o]; cut = float(w[k - 2:k].mean()); w, V = w[:k - 1], V[:, :k - 1]; H = 2 * (abs(X[:, 0]) + abs(X[:, 1])); out = []
    for l in LS:
        i = np.nonzero(H < l)[0]
        if len(i) > 2600: break
        W = (V[i] * w) @ V[i].conj().T; S, m = ent(W - W.conj(), W, cut * l); out.append(dict(l=l, events=len(i), S=S, waves=m // 2))
    return dict(d=d, N=N, seed=s, ticks=h0, limit_waves=k - 1, rows=out)


if __name__ == "__main__":
    d, N, a, b = map(int, sys.argv[1:]); R = []
    for s in range(a, b): t = time.time(); R.append(one(d, N, s)); json.dump(R, open(f"data/toe_pass13132_strip_{d}_{N}_{a}.json", "w"), indent=1); print(d, N, s, round(time.time() - t), "s", [(x["l"], round(x["S"], 2), x["waves"]) for x in R[-1]["rows"]], flush=True)
