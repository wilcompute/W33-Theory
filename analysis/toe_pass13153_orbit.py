"""Pass 13153a: two bodies on a circle send out gravity waves.  Flat random floor, law with memory of 13152:  c0^2 x'' = K x + f,
K x = H (x + P n), W n = -P'H x.  8 pi G = 1, so  -x K x / 2  is Einstein's energy of bending; the ONE number taken from the floor is c0 (speed of its own waves = 1).
Bodies: mass m each, radius r, turning at w, held by a rod: total stress  T_ij = Q''_ij / 2, spread over a blob of width b (known factor exp(-(2w)^2 b^2)).
Test: energy in the waves against smooth linear Einstein theory in the SAME periodic box with the same bodies and start (sum over all plane waves), no free number.
(The formula for open space, P = (G/5) <Q'''_ij^2>, is printed too; boxes here are too small for it.)
usage: orbit.py N SEED LAMBDA [deaf]   (LAMBDA = wave length in text spacings)"""
import json
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh, splu

import toe_pass13152_time as t0
from toe_pass13151_rule import P3

if __name__ == "__main__":
    N, seed, lam = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    clocks = len(sys.argv) < 5  # 4th word 'deaf': clocks do not hear the stress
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
    out = dict(texts=N, seed=seed, wavelength=lam)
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
    from scipy.optimize import curve_fit

    tt = dt * np.arange(1, len(tr) + 1)
    w0 = 2 * np.pi / s * 0.84
    (A, om, ph, C), _ = curve_fit(lambda t, A, om, ph, C: A * np.cos(om * t + ph) + C, tt, tr, [1, w0, 0, 0])
    c0 = om / (2 * np.pi / s)
    out.update(own_speed=float(c0), highest_pitch=float(np.sqrt(top)), wave_amplitude=float(A))
    # source.  time in units with wave speed 1: x'' = (K x + f) / c0^2
    w2 = 2 * np.pi / lam  # pitch of the wave = 2 w
    w, r, mass, b = w2 / 2, 1.0, 1.0, 0.9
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
        return f - H @ (P @ lu.solve(P.T @ f)) if clocks else f

    ax = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))[0]  # plane of the circle at random
    e1, e2 = ax[0], ax[1]
    # Q = 2 m r^2 (n n - 1/3), n = e1 cos wt + e2 sin wt: Q''/2 = -4 m r^2 w^2 (cos 2wt (e1e1-e2e2)/2 + sin 2wt (e1e2+e2e1)/2)
    F1 = force(-2 * mass * r * r * w * w * (np.outer(e1, e1) - np.outer(e2, e2)))
    F2 = force(-2 * mass * r * r * w * w * (np.outer(e1, e2) + np.outer(e2, e1)))
    Gn = 1 / (8 * np.pi)
    einstein = 32 / 5 * Gn * (mass / 2) ** 2 * (2 * r) ** 4 * w**6 * np.exp(-(w2**2) * b * b)
    dt = 1.6 * c0 / np.sqrt(top)
    x, v, rows = np.zeros(m), np.zeros(m), []
    T = 1.5 * s
    for it in range(int(T / dt)):
        t = it * dt
        ramp = np.sin(np.pi / 2 * min(1, t / lam)) ** 2
        k = K(x)
        v += dt * (k + ramp * (np.cos(w2 * t) * F1 + np.sin(w2 * t) * F2)) / c0**2
        rows.append([t, float(-x @ k)])  # waves: kinetic = bending, so energy = - x K x
        x += dt * v
    R = np.array(rows)
    # the same story told by smooth theory: h'' + k^2 h = 2 T^TT, energy sum V k^2 h^2 / 4
    n = np.stack(np.meshgrid(*[np.arange(-14, 15)] * 3, indexing="ij"), -1).reshape(-1, 3)
    n = n[(n**2).sum(1) > 0]
    kv = 2 * np.pi / s * n
    k2 = (kv**2).sum(1)
    n, kv, k2 = n[k2 * b * b < 24], kv[k2 * b * b < 24], k2[k2 * b * b < 24]
    u_ = kv / np.sqrt(k2)[:, None]
    Pr = np.eye(3) - np.einsum("ki,kj->kij", u_, u_)
    amp = -2 * mass * r * r * w * w
    TT = []
    for t_ in (np.outer(e1, e1) - np.outer(e2, e2), np.outer(e1, e2) + np.outer(e2, e1)):
        q = np.einsum("kia,ab,kbj->kij", Pr, t_, Pr)
        q -= Pr * np.trace(q, axis1=1, axis2=2)[:, None, None] / 2
        TT.append(2 * amp * q * np.exp(-k2 * b * b / 2)[:, None, None] / s**3)
    hh, hv, S = np.zeros_like(TT[0]), np.zeros_like(TT[0]), []
    ds = 0.05 / np.sqrt(k2.max()) * 4
    for it in range(int(T / ds)):
        t = it * ds
        ramp = np.sin(np.pi / 2 * min(1, t / lam)) ** 2
        hv += ds * (-k2[:, None, None] * hh + ramp * (np.cos(w2 * t) * TT[0] + np.sin(w2 * t) * TT[1]))
        S.append([t, s**3 / 4 * float((k2 * (hh**2).sum((1, 2))).sum())])
        hh += ds * hv
    S = np.array(S)
    sm = np.interp(R[:, 0], S[:, 0], S[:, 1])
    sel = R[:, 0] > lam
    z = [float((sm[sel] @ R[sel, 1]) / (sm[sel] @ sm[sel]))]
    out["fit_error"] = float(np.linalg.norm(R[sel, 1] - z[0] * sm[sel]) / np.linalg.norm(R[sel, 1]))
    out["end_ratio"] = float(R[-len(R) // 6 :, 1].mean() / sm[-len(R) // 6 :].mean())
    out["track_smooth"] = sm[:: max(1, len(R) // 40)].tolist()
    A = np.c_[R[sel, 0], np.ones(sel.sum()), np.cos(2 * w2 * R[sel, 0]), np.sin(2 * w2 * R[sel, 0])]
    pw = np.linalg.lstsq(A, R[sel, 1], rcond=None)[0][0]
    out.update(box=float(s), power_open=float(pw), einstein_open=float(einstein), ratio=z[0], track=R[:: max(1, len(R) // 40)].tolist())
    print({a: b for a, b in out.items() if "track" not in a}, flush=True)
    json.dump(out, open(f"../data/toe_pass13153_orbit_{N}_{seed}_{lam}{'' if clocks else '_deaf'}.json", "w"), indent=1)
