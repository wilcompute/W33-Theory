"""Pass 13161c: how many grains does a closed world need before anything can happen?
Each grain: place Z, momentum P (six numbers).  Ten balances sum Z^P = 0; and ten motions of the whole world are mere names.   true freedom = 6 n - 2 x rank."""
import json

import numpy as np
from scipy.optimize import least_squares

E = np.diag([-1.0, 1, 1, 1, 1])
up = np.triu_indices(5, 1)


def unpack(q, m):
    n = len(m)
    q = q.reshape(n, 10)
    Z, P = q[:, :5], q[:, 5:]
    rules = [((Z @ E) * Z).sum(1) - 1, ((Z @ E) * P).sum(1), ((P @ E) * P).sum(1) + m**2]
    J = np.einsum("ia,ib->ab", Z, P)
    return np.concatenate(rules), (J - J.T)[up]


def jac(f, q, h=1e-6):
    return np.array([(f(q + h * e) - f(q - h * e)) / (2 * h) for e in np.eye(len(q))]).T


rng, out = np.random.default_rng(1), []
for n in range(1, 8):
    seen = []
    for trial in range(12):
        m = rng.uniform(1, 1.6, n) if n != 2 else np.full(2, 1.0)  # two grains: only equal weights can balance
        Y = rng.normal(size=(n, 4))
        Y /= np.linalg.norm(Y, axis=1)[:, None]
        t, k = rng.normal(size=n) * 0.3, rng.normal(size=(n, 4)) * 0.3
        k -= (k * Y).sum(1)[:, None] * Y
        Z = np.c_[np.sinh(t), np.cosh(t)[:, None] * Y]
        N = np.c_[np.cosh(t), np.sinh(t)[:, None] * Y]
        P = N * np.sqrt(m**2 + (k**2).sum(1))[:, None] + np.c_[np.zeros(n), k]
        f = lambda q: np.concatenate(unpack(q, m))
        r = least_squares(f, np.c_[Z, P].ravel(), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=300)
        q = r.x.reshape(n, 10)
        if np.linalg.norm(r.fun) > 1e-9 or abs(q).max() > 30:
            continue
        A = jac(lambda q: unpack(q, m)[0], r.x)
        u, s, vt = np.linalg.svd(A)
        tang = vt[int((s > 1e-7 * s[0]).sum()) :]
        C = jac(lambda q: unpack(q, m)[1], r.x) @ tang.T
        s = np.linalg.svd(C)[1]
        rank = int((s > 1e-4 * s[0]).sum())
        fut = int((q[:, 5] > 0).sum())
        seen.append((len(tang), rank, len(tang) - n - 2 * rank, fut))
    out.append(dict(grains=n, balanced_worlds_found=len(seen), rank=sorted({s[1] for s in seen}), freedom=sorted({s[2] for s in seen}), future=sorted({s[3] for s in seen})))
    print(out[-1], flush=True)
json.dump(out, open("../data/toe_pass13161_freedom.json", "w"), indent=1)
