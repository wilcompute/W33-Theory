"""Pass 13153e: a small floor taken apart into all its vibrations.  Smooth stress wave F (two kinds, one wave in the box): which vibrations does it feed, and with which strength?
Einstein (8 pi G = 1): answer F.x = V/k^2, all of it in the two waves of number k.   usage: modes.py N SEED"""
import json
import sys

import numpy as np

import toe_pass13152_time as t0

if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    X, s, en, V, l, ids, h = t0.floor(N, seed)
    m = len(l)
    H = t0.dense(h, ids, m)
    P, _ = t0.share(en, l, N)
    A = P.T @ H
    Wi = np.linalg.pinv(A @ P, rcond=1e-10, hermitian=True)
    K = H - A.T @ Wi @ A
    lam, v = np.linalg.eigh(-(K + K.T) / 2)
    ok = lam > 1e-8
    lam, v = lam[ok], v[:, ok]
    mid = X[en[:, 0]] * s + V / 2
    vv, mm = V[ids], mid[ids]
    M = np.stack([vv[..., 0] ** 2, vv[..., 1] ** 2, vv[..., 2] ** 2, 2 * vv[..., 0] * vv[..., 1], 2 * vv[..., 0] * vv[..., 2], 2 * vv[..., 1] * vv[..., 2]], -1) / (2 * l[ids])[..., None]
    G = np.linalg.inv(M)
    vol = abs(np.einsum("ij,ij->i", vv[:, 0], np.cross(vv[:, 1], vv[:, 2]))) / 6
    k = 2 * np.pi / s
    rows = []
    for ax in range(3):
        o = [q for q in range(3) if q != ax]
        for cross in (0, 1):
            e = np.zeros((3, 3))
            if cross:
                e[o[0], o[1]] = e[o[1], o[0]] = 1
            else:
                e[o[0], o[0]], e[o[1], o[1]] = 1, -1
            z = np.array([e[0, 0], e[1, 1], e[2, 2], 2 * e[0, 1], 2 * e[0, 2], 2 * e[1, 2]]) / 2
            # exact mean of the wave over the straight pair, and over the family (mean of its six middles)
            F = np.zeros(m)
            np.add.at(F, ids, (vol * np.cos(k * mm[..., ax]).mean(1))[:, None] * np.einsum("i,bij->bj", z, G))
            u = np.einsum("ei,ij,ej->e", V, e, V) / (2 * l) * np.cos(k * mid[:, ax]) * np.sinc(V[:, ax] * k / 2 / np.pi) * 2 / k**2
            Fc = F - H @ (P @ (Wi @ (P.T @ F)))
            a, b, c = v.T @ F, v.T @ u, v.T @ Fc
            unit = s**3 / k**2
            rows.append([(a**2 / lam)[:12].sum() / unit, (a**2 / lam).sum() / unit, (c**2 / lam)[:12].sum() / unit, (c**2 / lam).sum() / unit, (b**2 * lam)[:12].sum() / unit, (b**2 * lam).sum() / unit, (b**2)[:12].sum() / (u @ u), (b**2).sum() / (u @ u), np.linalg.norm(F - v @ a) / np.linalg.norm(F), (u @ F) / unit])
    q = np.mean(rows, 0)
    names = ["answer_long", "answer_all", "answer_long_clocks", "answer_all_clocks", "bending_long", "bending_all", "motion_long", "motion_all", "force_on_free", "work_smooth"]
    out = dict(texts=N, seed=seed, wavelength=float(s), speed=float(np.sqrt(lam[:12].mean()) / k), **{a: float(b) for a, b in zip(names, q)})
    # small bodies: blob of stress of width b at many places; push on the 12 longest waves against smooth theory
    c2 = lam[:12].mean() / k**2
    xm = mm - np.round((mm - mm[:, :1]) / s) * s
    pos = xm.mean(1)
    corner = X[en[ids[:, 0], 0]] * s  # first text of the family: v0, v1, v2 start there
    out["blob"] = []
    S5 = [np.diag([1.0, -1, 0]), np.diag([1.0, 1, -2]) / np.sqrt(3), *[np.outer(np.eye(3)[a], np.eye(3)[b]) + np.outer(np.eye(3)[b], np.eye(3)[a]) for a, b in ((0, 1), (0, 2), (1, 2))]]
    for b in (0.5, 0.7, 0.9, 1.2, 1.5, 1.9):
        got = want = 0
        for c in X[:: max(1, N // 60)] * s:
            d = pos - c
            d -= np.round(d / s) * s
            g = np.exp(-(d**2).sum(1) / (2 * b * b)) * vol
            real = (2 * np.pi * b * b) ** 1.5
            for t in S5:
                z = np.array([t[0, 0], t[1, 1], t[2, 2], 2 * t[0, 1], 2 * t[0, 2], 2 * t[1, 2]]) / 2
                F = np.zeros(m)
                np.add.at(F, ids, (g / g.sum())[:, None] * np.einsum("i,bij->bj", z, G))
                got += ((v[:, :12].T @ F) ** 2).sum() / c2
                for ax in range(3):
                    o = [q for q in range(3) if q != ax]
                    want += ((t[o[0], o[0]] - t[o[1], o[1]]) ** 2 + 4 * t[o[0], o[1]] ** 2) / s**3 * np.exp(-(k**2) * b * b)
        out["blob"].append([b, float(got / want)])
    print(out, flush=True)
    json.dump(out, open(f"../data/toe_pass13153_modes_{N}_{seed}.json", "w"), indent=1)
