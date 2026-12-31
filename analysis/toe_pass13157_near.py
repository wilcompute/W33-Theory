"""Pass 13157b: a newborn that asks only its neighbours.  Quiet round world, one text is born.  It knows the texts closer than R.  It imagines SOME other tidy world around them
(all texts outside the ball are drawn anew), works out what the quiet state of that world has for its new pairs, and keeps only what concerns pairs inside the ball (made push-free again).
The old world is quiet and stays as it is (reversible birth of calm.py).  Measured against the quiet state of the true finished world: excess of the whole world in units of one quiet wave.
usage: near.py N SEED R1 R2 ..."""
import json
import os
import sys

import numpy as np
import toe_pass13157_calm as C
from scipy.spatial import ConvexHull
from toe_pass13151_rule import sphere
from toe_pass13155_whole import UNIT

hull = lambda Y: np.unique(np.sort(ConvexHull(Y).simplices, 1), axis=0)


def world(Y, t=0.02):
    f = C.Calm.__new__(C.Calm)
    f.sign, f.scale, f.safe = 1, UNIT, 0
    F = f.frame(Y, hull(Y), np.full(len(Y), t))
    F["pair"] = {q: z for z, q in enumerate(F["names"])}
    F["rows"] = lambda new: F["n"][:, new].T @ F["V"] @ F["n"]  # new pairs x all pairs, push-free
    F["safe"] = f.safe
    return F


def guess(Y, v, R, seed):
    """same texts inside the ball around text v, others drawn anew and pushed apart until tidy"""
    d = np.arccos(np.clip(Y @ Y[v], -1, 1))
    far = d >= R
    rng = np.random.default_rng(seed)
    Z = Y.copy()
    k = 0
    while k < far.sum():
        z = rng.normal(size=4)
        z /= np.linalg.norm(z)
        if z @ Y[v] < np.cos(R):
            Z[np.where(far)[0][k]] = z
            k += 1
    s = 0.6 * (2 * np.pi**2 / len(Y)) ** (1 / 3)
    for it in range(int(os.environ.get("STEPS", 400))):
        e = Z[:, None] - Z[None]
        r2 = (e**2).sum(2) + np.eye(len(Z))
        g = (e / r2[:, :, None] ** 3).sum(1) * s**6 * 0.3
        g = g[far]
        n = np.linalg.norm(g, axis=1)[:, None]
        new = Z[far] + g * np.minimum(1, 0.05 / np.maximum(n, 1e-12))
        new /= np.linalg.norm(new, axis=1)[:, None]
        bad = new @ Y[v] > np.cos(R)
        new[bad] = Z[far][bad]
        Z[far] = new
    return Z


def excess(F, new, rows):
    """state = old world quiet, new pairs with the given rows (new x pairs, complex); excess over the quiet state"""
    V, k = F["V"], F["k"]
    N = F["n"][:, new]
    q, r = np.linalg.qr(N)
    T = np.linalg.inv(r)
    qo = np.linalg.svd(q, full_matrices=True)[0][:, len(new) :]
    L = T.T @ rows @ F["real"]
    aa, ab = L @ q, L @ qo
    aa = (aa + aa.T) / 2
    A, B = V.imag, V.real
    least = float(np.linalg.eigvalsh(aa.imag)[0])
    if least <= 0:
        return dict(total=np.inf, ten=np.inf, loudest=np.inf)
    old = qo.T @ A @ qo - qo.T @ A @ q @ np.linalg.solve(q.T @ A @ q, q.T @ A @ qo)
    A2 = np.block([[aa.imag, ab.imag], [ab.imag.T, old + ab.imag.T @ np.linalg.solve(aa.imag, ab.imag)]])
    B2 = np.block([[aa.real, ab.real], [ab.real.T, qo.T @ B @ qo]])
    O = np.c_[q, qo]
    A2, B2 = O @ A2 @ O.T, O @ B2 @ O.T
    S = np.linalg.inv(A2)  # twice the spread, 1/A for the quiet state
    D = B2 - B
    h = np.linalg.cholesky(A)
    P = np.linalg.solve(h, np.linalg.solve(h, A2 + D @ S @ D).T)
    X = h.T @ S @ h
    return dict(total=float((np.trace(X) + np.trace(P)) / 2 - k), ten=float((np.diag(S)[:10] * np.diag(A)[:10]).mean() - 1), loudest=float(np.linalg.eigvalsh((X + X.T) / 2)[-1]))


if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    Y0, T0 = sphere(N, seed)
    T0 = hull(Y0)
    rng = np.random.default_rng(seed)
    q = T0[rng.integers(len(T0))]
    y = Y0[q].sum(0)
    Y = np.r_[Y0, [y / np.linalg.norm(y)]]
    had = {(int(a), int(b)) for t in T0 for a in t for b in t if a < b}
    F = world(Y)
    new = [z for z, e in enumerate(F["names"]) if e not in had]
    v = N
    d = np.arccos(np.clip(Y @ Y[v], -1, 1))
    true = F["rows"](new)
    waves = F["k"] - (len(had) - 4 * N + 10)
    out = dict(texts=N, seed=seed, new_pairs=len(new), more_waves=waves, bad=F["bad"], safe=F["safe"], partners=len([e for e in F["names"] if v in e]), rows=[])
    free = [z for z in new if v not in F["names"][z]] if len(new) > waves else new
    # free directions = as many as there are more waves; the four pairs that come with the text itself have none
    s = np.linalg.svd(F["n"][:, new])[1]
    print("new pairs", len(new), "more waves", waves, "singular", np.round(s, 3))
    nn = [F["names"][z] for z in new]
    if len(new) > np.linalg.matrix_rank(F["n"][:, new], tol=1e-8 * s[0]):  # choose independent ones
        from scipy.linalg import qr

        piv = qr(F["n"][:, new], pivoting=True, mode="r")[1][: np.linalg.matrix_rank(F["n"][:, new], tol=1e-8 * s[0])]
        new = [new[z] for z in sorted(piv)]
        true = F["rows"](new)
    print("check with the true rows", excess(F, new, true))
    # pushes of texts, for making a cut row push-free again
    G = F["G"]
    for R in map(float, sys.argv[3:]):
        Z = guess(Y, v, R, seed + 100)
        W = world(Z)
        names = [F["names"][z] for z in new]
        if any(e not in W["pair"] for e in names):
            print(R, "the imagined world has other partners at the newborn")
            continue
        outer = [e for e in F["names"] if d[e[0]] >= R or d[e[1]] >= R]
        same = sum(e in W["pair"] for e in outer) / max(1, len(outer))
        g = W["rows"]([W["pair"][e] for e in names])
        inside = [z for z, (a, b) in enumerate(F["names"]) if d[a] < R and d[b] < R and (a, b) in W["pair"]]
        r = np.zeros_like(true)
        r[:, inside] = g[:, [W["pair"][F["names"][z]] for z in inside]]
        # nearest push-free row that lives inside the ball and keeps the entries at the new pairs themselves
        Gi = G[inside]
        U, s, _ = np.linalg.svd(Gi, full_matrices=True)
        K = U[:, int((s > 1e-9 * s[0]).sum()) :]
        r2 = np.zeros_like(r)
        r2[:, inside] = (r[:, inside] @ K) @ K.T
        e = excess(F, new, r2)
        far = float(np.linalg.norm(true[:, [z for z in range(len(d) and len(F["names"])) if z not in set(inside)]]) / np.linalg.norm(true))
        out["rows"].append(dict(R=R, known=int((d < R).sum()), pairs=len(inside), same_outside=float(same), row_error=float(np.linalg.norm(r2 - true) / np.linalg.norm(true)), outside_share=far, **e))
        print({a: (round(b, 5) if isinstance(b, float) else b) for a, b in out["rows"][-1].items()}, flush=True)
    json.dump(out, open(f"../data/toe_pass13157_near_{N}_{seed}{os.environ.get('STEPS', '')}.json", "w"), indent=1)
