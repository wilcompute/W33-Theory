"""Pass 13154a: let the bodies go.  Two heavy texts attract each other (Newton) and circle; the ripples they make act back on them.  Flat random floor, law with memory.
L = floor + mu d'^2 / 2 + G M mu / d + s Q''_ij y_ij / 2,   y_ij = half the strain of the floor at the bodies, Q = mu d d,  8 pi G = 1.
So the floor is pushed by Q''/2 and the bodies feel the tide  mu y''_ij d_j : one coupling, energy is conserved.  s(t) switches on smoothly during the first wave.
Comparison: the same bodies in smooth linear Einstein theory in the SAME periodic box (all plane waves).   usage: spiral.py N SEED LAMBDA DISTANCE TIME [nowaves]"""
import json
import sys

import numpy as np
import scipy.sparse as sp
from scipy.optimize import curve_fit
from scipy.sparse.linalg import eigsh, splu

import toe_pass13152_time as t0
from toe_pass13151_rule import P3

FINE = 0.5  # time step in units of the coarse one
IJ = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def dance(K, F, c0, dt, T, d, v, mu, GM, ramp):
    """F: six columns (xx yy zz xy xz yz); y_ij = F_ij . x ; source sum over i, j of F_ij Q''_ij / 2"""
    w = np.array([1, 1, 1, 2, 2, 2.0])
    FF = F.T @ F / c0**2
    sym = lambda q: np.array([[q[0], q[3], q[4]], [q[3], q[1], q[5]], [q[4], q[5], q[2]]])
    vec = lambda q: np.array([q[i, j] for i, j in IJ])
    x, u, rows = np.zeros(len(F)), np.zeros(len(F)), []
    v = v.copy()
    for it in range(int(T / dt)):
        t = it * dt
        z = min(1, t / ramp)
        s, s1, s2 = z**3 * (10 - 15 * z + 6 * z * z), 30 * z**2 * (1 - z) ** 2 / ramp, 60 * z * (1 - z) * (1 - 2 * z) / ramp**2
        k = K(x)
        y0, y1, ya = F.T @ x, F.T @ u, F.T @ k / c0**2
        # d'' = -GM d/d^3 + (s y)'' d ;  y'' = ya + FF w s Q''/2 ;  Q'' = mu (d'' d + d d'' + 2 v v): three linear equations
        g = -GM * d / (d @ d) ** 1.5

        def rest(acc):
            q2 = mu * (np.outer(acc, d) + np.outer(d, acc) + 2 * np.outer(v, v))
            y2 = ya + FF @ (w * vec(q2)) * s / 2
            return g + sym(s * y2 + 2 * s1 * y1 + s2 * y0) @ d - acc, q2

        r0 = rest(np.zeros(3))[0]
        J = np.array([rest(e)[0] - r0 for e in np.eye(3)]).T
        acc = np.linalg.solve(J, -r0)
        q2 = rest(acc)[1]
        q1 = mu * (np.outer(v, d) + np.outer(d, v))
        E = 0.5 * c0**2 * u @ u - 0.5 * x @ k + 0.5 * mu * v @ v - GM * mu / np.sqrt(d @ d) - s * 0.5 * (w * vec(q1)) @ y1
        L = np.cross(d, v)
        rows.append([t, float(np.sqrt(d @ d)), float(0.5 * mu * v @ v - GM * mu / np.sqrt(d @ d)), float(E), float(np.arctan2(d @ N2, d @ N1))])
        u = u + dt * (k + F @ (w * vec(q2)) * s / 2) / c0**2
        v = v + dt * acc
        x = x + dt * u
        d = d + dt * v
        if d @ d < 0.09:
            break
    return np.array(rows)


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
    out = dict(texts=N, seed=seed)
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
    b = 0.9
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
    N1, N2 = ax[0], ax[1]
    go = (dist * N1, dist * w0 * N2, mu, GM, lam)
    R = dance(K, F, c0, FINE * 1.2 * c0 / np.sqrt(top), T, *go)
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
    S = dance(lambda x: -kk * x, Fs, 1.0, FINE * min(0.05, 0.8 / np.sqrt(k2.max())), T, *go)
    out = dict(texts=N, seed=seed, wavelength=lam, distance=dist, box=float(s), own_speed=float(c0), GM=float(GM), pull=float((F * F).sum() / c0**2 / (Fs * Fs).sum()))
    for nm, q in (("texts_", R), ("smooth_", S)):
        late = q[:, 0] > lam
        out[nm + "energy_drift"] = float(np.ptp(q[late, 3]) / abs(q[0, 2]))
        out[nm + "turns"] = float(np.ptp(np.unwrap(q[:, 4])) / 2 / np.pi)
        out[nm + "end"] = [float(q[-1, 0]), float(q[-1, 1]), float(q[-1, 2] / q[0, 2])]
        out[nm + "track"] = q[:: max(1, len(q) // 60)].tolist()
    e = min(R[-1, 0], S[-1, 0])
    tt = np.linspace(lam, e, 200)
    lost = [np.interp(tt, q[:, 0], q[0, 2] - q[:, 2]) for q in (R, S)]
    out["loss_ratio"] = float(lost[0] @ lost[1] / (lost[1] @ lost[1]))
    out["misfit"] = float(np.linalg.norm(lost[0] - out["loss_ratio"] * lost[1]) / np.linalg.norm(lost[0]))
    print({a: b for a, b in out.items() if "track" not in a}, flush=True)
    json.dump(out, open(f"../data/toe_pass13154_spiral_{N}_{seed}_{lam}_{dist}.json", "w"), indent=1)
