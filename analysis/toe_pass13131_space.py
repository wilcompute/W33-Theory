"""Pass 13131b: records of space in larger worlds.  Same rule as 13130 (one limit: no wave faster than events happen), but only the waves above the limit are computed (Lanczos), so 5-8 thousand events are possible.  argument: d"""
import json, sys, time, numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from toe_pass13130_size import LS
from toe_pass13129_witness import layers, VOL
from toe_pass13127_confirm import events, height, ent
PLAN = {2: ((3000, 2), (6000, 2)), 3: ((3200, 4), (6000, 2)), 4: ((3600, 4), (7000, 3))}


def kernel(X, d, rho):
    """real antisymmetric part A, iD = iA (as in 13127/13128, single precision)"""
    X = X[np.argsort(X[:, 0])]; n = len(X); C = np.zeros((n, n), np.float32)
    for i in range(n): D = X[i + 1:] - X[i]; C[i, i + 1:] = D[:, 0]**2 >= (D[:, 1:]**2).sum(1)
    if d == 2: K = C / 2
    elif d == 3: m = C @ C + 2 * C; K = np.where(C > 0, (np.pi * rho / (12 * np.maximum(m, 1)))**(1 / 3) / (2 * np.pi), 0).astype(np.float32)
    else: K = np.where((C @ C) > .5, 0, C) * np.float32(np.sqrt(rho) / (2 * np.pi * 6**.5))
    return X, K - K.T


def one(d, N, s):
    r = np.random.default_rng([d, N, s, 21]); X, A = kernel(events(d, N, r), d, N * VOL[d]); h0 = layers(X).max(); k = round(N / h0) + 1; op = LinearOperator((N, N), matvec=lambda v: 1j * (A @ v.real.astype(np.float32) + 1j * (A @ v.imag.astype(np.float32))), dtype=np.complex64); w, V = eigsh(op, k=k, which="LA", tol=1e-4); o = np.argsort(-w); w, V = w[o], V[:, o]; L = float(w[k - 2:k].mean()); w, V = w[:k - 1], V[:, :k - 1]; out = []
    for l in LS:
        i = np.nonzero(height(X) < l)[0]; Vi = V[i]; W1 = (Vi * w) @ Vi.conj().T; D1 = W1 - W1.conj(); h = layers(X[i]).max(); q = dict(l=l, events=len(i), ticks=int(h))
        for n, c in (("tick", L * h / h0), ("cube", L * (len(i) / N)**(1 / d))): S, m = ent(D1, W1, c); q[n] = S; q["waves_" + n] = m // 2
        out.append(q)
        if len(i) > 2200: break
    return dict(d=d, N=N, seed=s, ticks=int(h0), rows=out)


if __name__ == "__main__":
    d = int(sys.argv[1]); R = []
    for N, k in PLAN[d]:
        for s in range(k): t = time.time(); R.append(one(d, N, s)); json.dump(R, open(f"data/toe_pass13131_space{d}.json", "w"), indent=1); print(d, N, s, round(time.time() - t), "s", [(x["l"], round(x["tick"], 2), round(x["cube"], 2), x["waves_tick"]) for x in R[-1]["rows"]], flush=True)
