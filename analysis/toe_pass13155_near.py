"""Pass 13155d: why do free bodies fall 15 per cent too fast in a space of texts (13154, L949)?  Suspect: pushes.  A push of texts from place to place bends nothing, so
the floor has no stiffness against it.  In 13154 the force of the bodies had a part along such pushes; in the smooth comparison it had been taken out.  Texts pushed about without bending anything
carry motion but no wave: false inertia.  Test: same floors, same bodies, that part taken out (F -> F - pushes).  What is left has a finite softness  chi = F' (-K)^-1 F.
Then: smooth space + six stiff springs carrying exactly the softness by which the floor exceeds smooth space.  usage: near.py N SEED LAMBDA DISTANCE TIME [WIDTH]"""
import json
import sys

import numpy as np
import scipy.sparse as sp
from scipy.optimize import curve_fit
from scipy.sparse.linalg import eigsh, splu

import toe_pass13152_time as t0
import toe_pass13154_spiral as sp54
from toe_pass13154_spiral import IJ, dance

FINE = 0.5


def shrink(q, d, z0=0.95, z1=0.75):
    """time from .95 to .75 of the first size, size read from the energy of the orbit"""
    s = d * q[0, 2] / q[:, 2]
    w = max(1, int(4 / (q[1, 0] - q[0, 0])))
    s = np.convolve(np.pad(s, w, "edge"), np.ones(2 * w + 1) / (2 * w + 1), "valid")
    if s.min() > z1 * d:
        return float("nan")
    t = [np.interp(-z * d, -s[: np.argmax(s < z * d) + 1], q[: np.argmax(s < z * d) + 1, 0]) for z in (z0, z1)]
    return float(t[1] - t[0])


if __name__ == "__main__":
    N, seed, lam, dist, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    t0.dense = lambda *a: None
    X, s, en, V, l, ids, h = t0.floor(N, seed)
    m = len(l)
    H = sp.csr_matrix((h.ravel(), (ids[:, :, None].repeat(6, 2).ravel(), ids[:, None].repeat(6, 1).ravel())), (m, m))
    P = sp.csr_matrix((np.r_[l, l] / 2, (np.r_[range(m), range(m)], np.r_[en[:, 0], en[:, 1]])), (m, N))
    W = (P.T @ H @ P).tocsc()
    lu = splu(((W + W.T) / 2 + sp.eye(N) * 1e-9).tocsc())

    def K(x):
        a = H @ x
        return a - H @ (P @ lu.solve(P.T @ a))

    # speed of long waves of this floor from smooth trial waves: c0^2 = -u K u / (k^2 u u)
    mid = X[en[:, 0]] * s + V / 2
    c2 = []
    for q in np.eye(3):
        a = np.linalg.svd(q[None])[2][1:]
        for e in (np.outer(a[0], a[0]) - np.outer(a[1], a[1]), np.outer(a[0], a[1]) + np.outer(a[1], a[0])):
            for f in (np.cos, np.sin):
                u = np.einsum("ei,ij,ej->e", V, e, V) / (2 * l) * f(2 * np.pi * mid @ q / s)
                # best answer of the floor to a smooth force: K y = K u is u itself up to local settling; settle by few steps
                c2.append((u @ K(u), u @ u, (2 * np.pi / s) ** 2))
    out = {}
    # exact lowest waves by shift-free Lanczos on a small floor were .846 (600 texts); here: ring the smooth wave and count the pitch
    top = float(abs(eigsh(sp.linalg.LinearOperator((m, m), matvec=K, dtype=float), 1, which="LM", tol=1e-3, return_eigenvectors=False)[0]))
    dt = 1.6 / np.sqrt(top)
    q = np.array([1.0, 0, 0])
    u = V[:, 1] * V[:, 2] / l * np.cos(2 * np.pi * mid @ q / s)
    x, v, tr = u.copy(), np.zeros(m), []
    for it in range(int(2.2 * s / 0.8 / dt)):
        v += dt * K(x)
        x += dt * v
        tr.append(x @ u)
    tr = np.array(tr) / (u @ u)

    tt = dt * np.arange(1, len(tr) + 1)
    w0 = 2 * np.pi / s * 0.84
    (A, om, ph, C), _ = curve_fit(lambda t, A, om, ph, C: A * np.cos(om * t + ph) + C, tt, tr, [1, w0, 0, 0])
    c0 = om / (2 * np.pi / s)
    out.update(own_speed=float(c0), highest_pitch=float(np.sqrt(top)), wave_amplitude=float(A))
    b = float(sys.argv[6]) if len(sys.argv) > 6 else 0.9
    cen = (X[int(np.argmin(((X - 0.5) ** 2).sum(1)))]) * s
    # families: position, strain h_ij from six dl
    # vectors of the six pairs of every family, signs irrelevant for v v'
    vv = V[ids]
    M = np.stack([vv[..., 0] ** 2, vv[..., 1] ** 2, vv[..., 2] ** 2, 2 * vv[..., 0] * vv[..., 1], 2 * vv[..., 0] * vv[..., 2], 2 * vv[..., 1] * vv[..., 2]], -1) / (2 * l[ids])[..., None]
    G = np.linalg.inv(M)  # h (xx yy zz xy xz yz) = G dl
    pos = mid[ids]
    pos = (pos - np.round((pos - pos[:, :1]) / s) * s).mean(1) - cen  # first keep a family in one piece, then look for the nearest image
    pos -= np.round(pos / s) * s
    # volume of family from Gram of three vectors at its first corner
    a, bb, cc = [vv[:, z] for z in (0, 1, 2)]
    vol = abs(np.einsum("ij,ij->i", a, np.cross(bb, cc))) / 6
    g = np.exp(-(pos**2).sum(1) / (2 * b * b)) * vol
    g /= g.sum()

    def force(Tij):
        z = np.array([Tij[0, 0], Tij[1, 1], Tij[2, 2], 2 * Tij[0, 1], 2 * Tij[0, 2], 2 * Tij[1, 2]]) / 2
        f = np.zeros(m)
        np.add.at(f, ids, g[:, None] * np.einsum("i,bij->bj", z, G))
        # clocks answer the stress too (pressure changes clock rates): nothing is left that pushes on sizes
        return f - H @ (P @ lu.solve(P.T @ f))


    F = np.array([force(e + e.T if i != j else e) / (2 if i != j else 1) for i, j in IJ for e in [np.eye(3)[:, [i]] @ np.eye(3)[[j]]]]).T
    F[:, :3] -= F[:, :3].mean(1)[:, None]  # the size part of the stress makes no waves and is dropped, as in smooth space
    w0 = np.pi / lam  # turning; waves have twice this pitch
    GM = w0**2 * dist**3
    mu = GM * 8 * np.pi / 4  # equal bodies
    ax = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))[0]
    sp54.N1, sp54.N2 = ax[0], ax[1]
    go = (dist * ax[0], dist * w0 * ax[1], mu, GM, lam)
    # smooth space: x_k = sqrt(vol)/2 h_k, only shapes across the wave
    n = np.stack(np.meshgrid(*[np.arange(-14, 15)] * 3, indexing="ij"), -1).reshape(-1, 3)
    kv = 2 * np.pi / s * n[(n**2).sum(1) > 0]
    k2 = (kv**2).sum(1)
    kv, k2 = kv[k2 * b * b < 16], k2[k2 * b * b < 16]
    un = kv / np.sqrt(k2)[:, None]
    Pr = np.eye(3) - np.einsum("ki,kj->kij", un, un)
    Fs = []
    for i, j in IJ:
        e = np.zeros((3, 3))
        e[i, j] += 0.5
        e[j, i] += 0.5
        q = np.einsum("kia,ab,kbj->kij", Pr, e, Pr)
        q -= Pr * np.trace(q, axis1=1, axis2=2)[:, None, None] / 2
        Fs.append((q * np.exp(-k2 * b * b / 2)[:, None, None] / s**1.5).ravel())
    Fs, kk = np.array(Fs).T, np.repeat(k2, 9)
    ds = FINE * min(0.05, 0.8 / np.sqrt(k2.max()))
    D = sp.csr_matrix((np.r_[-V.ravel(), V.ravel()] / np.r_[np.repeat(l, 3), np.repeat(l, 3)], (np.tile(np.repeat(np.arange(m), 3), 2), (3 * en.T[:, :, None] + np.arange(3)).ravel())), (m, 3 * N))
    ld = splu((D.T @ D + 1e-10 * sp.eye(3 * N)).tocsc())
    out = dict(n_texts=N, seed=seed, wavelength=lam, distance=dist, width=b, box=float(s), own_speed=float(c0), stiffness_of_pushes=float(abs(K(D @ np.random.default_rng(1).normal(size=3 * N))).max()))
    F1 = F - D @ np.array([ld.solve(D.T @ f) for f in F.T]).T
    F1 = F1 - H @ (P @ np.array([lu.solve(P.T @ f) for f in F1.T]).T)  # then the clocks answer: no push on sizes either (this keeps pushes out, D'HP = 0)
    # the shape and size of the whole box (constant strain) has no stiffness either; smooth comparison leaves it out too
    U = np.stack([V[:, i] * V[:, j] / l for i, j in IJ], 1)
    q = np.linalg.qr(U - D @ np.array([ld.solve(D.T @ u) for u in U.T]).T)[0]
    F1 = F1 - q @ (q.T @ F1)
    for _ in range(2):
        F1 = F1 - H @ (P @ np.array([lu.solve(P.T @ f) for f in F1.T]).T)
        F1 = F1 - q @ (q.T @ F1)
    out["left_over"] = float(max(abs(D.T @ F1).max(), abs(P.T @ F1).max()) / abs(F1).max())
    dev = np.diag([1, 1, 1, 2, 2, 2.0]) - np.pad(np.ones((3, 3)) / 3, (0, 3))
    out["push_share"] = float(1 - np.trace(dev @ F1.T @ F1) / np.trace(dev @ F.T @ F))
    out["near"] = [float(np.trace(dev @ q.T @ q) / c**2) for q, c in ((F, c0), (F1, c0), (Fs, 1))]
    # softness that is left: F1 = -K y  is  H y = -F1 (own curvature of F1 is zero)
    lh = splu((H + 1e-7 * sp.eye(m)).tocsc())
    free = lambda a: (lambda z: z - q @ (q.T @ z))(a - D @ np.array([ld.solve(D.T @ f) for f in a.T]).T)
    y = 0 * F1
    for _ in range(6):
        y = free(y + np.array([lh.solve(f) for f in free(-F1 - H @ y).T]).T)
    out["softness_error"] = float(max(np.linalg.norm(K(a) + f) / np.linalg.norm(f) for a, f in zip(y.T, F1.T)))
    chi, chis = F1.T @ y, Fs.T @ (Fs / kk[:, None])
    e6 = np.diag([1, 1, 1, 1, 1, 1.0]) - np.pad(np.ones((3, 3)) / 3, (0, 3))
    q, r = np.linalg.eigh(e6 @ ((chi + chi.T) / 2 - chis) @ e6)
    big = 6.0
    F2, k3 = np.r_[Fs, big * np.sqrt(np.maximum(q, 0))[:, None] * r.T], np.r_[kk, np.full(6, big**2)]
    out["softness"], out["left_out"] = [float(np.trace(dev @ e6 @ a @ e6)) for a in (chi, chis)], float(min(q.min(), 0) / abs(q).max())
    step = FINE * 1.2 * c0 / np.sqrt(top)
    for nm, q in (("texts", dance(K, F, c0, step, T, *go)), ("texts_clean", dance(K, F1, c0, step, T, *go)), ("smooth", dance(lambda x: -kk * x, Fs, 1.0, ds, T, *go)), ("smooth_springs", dance(lambda x: -k3 * x, F2, 1.0, ds, T, *go))):
        out[nm] = dict(time=shrink(q, dist), turns=float(np.ptp(np.unwrap(q[:, 4])) / 2 / np.pi), track=q[:: max(1, len(q) // 60)].tolist())
    names = ("texts", "texts_clean", "smooth", "smooth_springs")
    print({a: v for a, v in out.items() if a not in names} | {n: [round(out[n]["time"], 2), round(out[n]["turns"], 2)] for n in names}, flush=True)
    json.dump(out, open(f"../data/toe_pass13155_near_{N}_{seed}_{lam}_{dist}_{b}.json", "w"), indent=1)
