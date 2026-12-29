"""Pass 13129b: a field of which only CHANGES can be observed (exact shift symmetry; the same as the field strength of a 2-form).
In a ball: observables phi(x)-phi(y) and all momenta pi.  The total momentum Pi=sum pi commutes with all of them: a classical number.  Entropy = quantum part conditioned on Pi + 1/2 ln Var(Pi).  Only l=0 changes.
Capacity change per single wave, compared with energy only, energy + field term of 13128, and energy + half gradient^2 (what order R^4 allows)."""
import json, numpy as np
from multiprocessing import Pool
from toe_pass13125_capacity import entropy


def shell(j):
    l, N, Rs, ks, eps = j; r = np.arange(1, N + 1.); K = np.diag((np.where(r > 1, (r - .5)**2, 0.) + (r + .5)**2 + l * (l + 1)) / r**2); K[0, 0] = 1.5**2 + l * (l + 1); o = -(r[:-1] + .5)**2 / (r[:-1] * r[1:]); K += np.diag(o, 1) + np.diag(o, -1); k2, V = np.linalg.eigh(K); w = np.sqrt(k2); out = []; a = r + .5; g = 2 * np.pi
    def red(X, P, R):
        if l: return entropy(X, P)
        e = r[:R] / np.linalg.norm(r[:R]); O = np.linalg.qr(np.column_stack([e, np.eye(R)[:, 1:]]))[0]; X, P = O.T @ X @ O, O.T @ P @ O; return entropy(X[1:, 1:], P[1:, 1:] - np.outer(P[1:, 0], P[0, 1:]) / P[0, 0]) + .5 * np.log(P[0, 0])
    for R in Rs:
        X0, P0 = (V[:R] / (2 * w)) @ V[:R].T, (V[:R] * (w / 2)) @ V[:R].T; Q = R + .5; W = lambda y: np.maximum(Q * Q - y * y, 0) / (2 * Q); S0, F0 = red(X0, P0, R), entropy(X0, P0)
        for kR in ks:
            i = int(np.argmin(abs(w * Q - kR))); v = V[:, i]; f = eps * v**2 / w[i]; gr = eps / w[i] * (v[:-1] / r[:-1] - v[1:] / r[1:])**2 * a[:-1]**2; dX, dP = np.outer(v[:R], v[:R]) * eps / w[i], np.outer(v[:R], v[:R]) * eps * w[i]; X, P = X0 + dX, P0 + dP
            G = g * ((W(r) * l * (l + 1) / r**2 * f / 2).sum() + (W(a[:-1]) * gr / 2).sum()); out.append(dict(l=l, R=R, kR=float(w[i] * Q), dS_changes_only=float(red(X, P, R) - S0), dS_full=float(entropy(X, P) - F0), energy=float(g * (W(r) * f * k2[i] / 2).sum() + G), gradient=float(G), field=float(g * f[:R].sum() / (2 * Q))))
    return out


if __name__ == "__main__":
    with Pool(4) as p: R = sum(p.map(shell, [(l, 500, (10, 20, 30), (.4, .7, 1., 1.5, 2.), 1e-3) for l in range(4)]), [])
    for q in R: q["changes_over_energy"] = q["dS_changes_only"] / q["energy"]; q["changes_over_energy_plus_gradient"] = q["dS_changes_only"] / (q["energy"] + q["gradient"]); q["full_over_energy"] = q["dS_full"] / q["energy"]; print({k: round(v, 3) for k, v in q.items() if k in ("l", "R", "kR", "changes_over_energy", "changes_over_energy_plus_gradient", "full_over_energy")})
    json.dump(R, open("data/toe_pass13129_shift.json", "w"), indent=1)
