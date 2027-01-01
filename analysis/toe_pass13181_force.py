"""Pass 13181 A: why families repel.  Exchange of the 78 E6 force carriers between two carriers in the 27: W = sum_a T_a x T_a.  (other track, e6351: 12 W = 2 + 6 Swap - 6 D^T D, D = cubic table.)
 The carriers are bosons with a family label, so Swap of the 27 labels = Swap of the family labels.  Like charges repel: energy +g2 * W = g2/6 + (g2/2) S_F - (g2/2) D^T D.  With the cubic cost l2 * D^T D:  E = g2/6 + (g2/2) S_F + (l2 - g2/2) D^T D.
 checks: identity from my own algebra; minimum over one-carrier states X (27 x 3) for l2/g2 around 1/2; free amplitude with masses m_i^2 = -1 + de*i."""
import json
import numpy as np
from scipy.optimize import minimize
import toe_pass13180_law as L
d = L.d; D2 = d.reshape(27, 729)
def W_matrix():
    X = L.compact(L.algebra()); H = -1j * X; G = np.einsum("aij,bji->ab", H, H).real; w, v = np.linalg.eigh(G); H = np.einsum("ab,bij->aij", (v / np.sqrt(w)).T * np.sqrt(3), H); return np.einsum("aij,akl->ikjl", H, H).reshape(729, 729), H
def merge(X): J = np.einsum("ijk,if,jg->kfg", d, X, X, optimize=True); return (abs(J) ** 2).sum()
def energy(X, l2, m=None):                                                # g2 = 1 ; E counts all ordered pairs of an N -> infinity condensate of weight n = |X|^2
    F = X.conj().T @ X; n = np.trace(F).real; return n * n / 6 + (abs(F) ** 2).sum() / 2 + (l2 - .5) * merge(X) + (0 if m is None else 2 * (np.diag(F).real @ m))
def grad(X, l2, m):
    Y = np.einsum("ijk,if->kjf", d, X, optimize=True); J = np.einsum("kjf,jg->kfg", Y, X); F = X.conj().T @ X; n = np.trace(F).real; g = 4 * (l2 - .5) * np.einsum("kjf,kfg->jg", Y.conj(), J) + 2 * X @ F + 2 * n / 3 * X; return g + (0 if m is None else 4 * X * m)
def lowest(l2, m=None, tries=6):
    best = None
    for s in range(tries):
        r = np.random.default_rng(s); x = r.normal(size=162) * .15; U = lambda z: (z[:81] + 1j * z[81:]).reshape(27, 3)
        if m is None:
            def f(z): X = U(z); n = (abs(X) ** 2).sum(); e = energy(X, l2); g = grad(X, l2, None) / n ** 2 - 4 * e / n ** 3 * X; return e / n ** 2, np.concatenate([g.real.ravel(), g.imag.ravel()])
        else:
            def f(z): X = U(z); g = grad(X, l2, m); return energy(X, l2, m), np.concatenate([g.real.ravel(), g.imag.ravel()])
        o = minimize(f, x, jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxfun=8000, ftol=1e-15, gtol=1e-9))
        if best is None or o.fun < best[0]: best = (o.fun, U(o.x))
    return best
def describe(e, X, Y, T):
    F = X.conj().T @ X; n = np.trace(F).real; V = [X[:, k] for k in range(3) if abs(F[k, k]) > 1e-6]; w = np.linalg.eigvalsh(F)[::-1] / n; return dict(energy=float(e), merge=float(merge(X) / n ** 2), family=[float(round(z, 5)) for z in w], occupied=[float(round(z, 5)) for z in np.diag(F).real / n], forces_left=int(L.left(Y, V)), norm=float(n))
if __name__ == "__main__":
    o = {}; W, H = W_matrix(); I = np.eye(729); S = np.eye(729).reshape(27, 27, 729).transpose(1, 0, 2).reshape(729, 729); o["identity_error"] = float(abs(12 * W - 2 * I - 6 * S + 6 * D2.T @ D2).max()); Y = L.compact(L.algebra()); T = L.tri(Y)
    r = np.random.default_rng(1); X = r.normal(size=(27, 3)) + 1j * r.normal(size=(27, 3)); F = np.array([np.einsum("if,aij,jf->", X.conj(), H, X)]) if 0 else np.einsum("if,aij,jf->a", X.conj(), H, X); o["moment_square_check"] = float(abs((F.real ** 2).sum() - energy(X, 0.)) / energy(X, 0.))
    o["ratio"] = {str(l): describe(*lowest(l), Y, T) for l in (0., .3, .45, .55, .7, 2.)}
    o["free_amplitude"] = {str(de): describe(*lowest(1., np.array([-1, -1 + de, -1 + 2 * de])), Y, T) for de in (.2, .3, .37, .5, .7, .8)}
    o["yukawa_masses"] = describe(*lowest(1., -np.array([1, 1 / 256, 1 / 65536])), Y, T); [print(k, v if not isinstance(v, dict) else json.dumps(v)) for k, v in o.items()]; json.dump(o, open("../data/toe_pass13181_force.json", "w"), indent=1)
