"""Pass 13149e: a black hole at rest.  The full law of 13147, not only its first order:  sum N_i K_i stationary, no matter outside.  Lengths
l = l0 exp((phi_i + phi_j)/2), phi = 2 ln psi (smooth answer: psi = 1 + b/r, clock N = (1 - b/r)/(1 + b/r), b = m/2, Schwarzschild 1916 in even
coordinates).  Ball of the A15 floor.  All texts within RIN carry one large psi = C (a small flat room standing for the far side; a single text is too
sharp for straight blocks: that first try gave a negative mass).  1) K = 0 at every text between: gives psi, and b from outside.  2) clocks: the
stretching part of the law leaves a one number family N = N1 + s N2 (value s inside);  3) s is fixed by the rest of the law: changing lengths along
the radius against those across must also change nothing.  Nothing about the hole is put in for 3.  Clocks stop where N = 0; smooth: r = b, area
16 pi m^2.   usage: hole.py BALL RIN C"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from toe_pass13140_cell import cell
from toe_pass13147_lengths import angles

PR = list(combinations(range(4), 2))


def ball(R):
    C, f, A = cell("A15")
    n = int(R) + 2
    G = np.array(list(np.ndindex(2 * n + 1, 2 * n + 1, 2 * n + 1))) - n
    w = 2 * n + 7
    num = lambda g, p: (((g[:, 0] + n + 3) * w + g[:, 1] + n + 3) * w + g[:, 2] + n + 3) * 8 + p
    T, X = [], {}
    for t in C:
        q = [(G + v[:3], v[3]) for v in t]
        x = np.stack([g + f[p] for g, p in q], 1)
        ok = (np.linalg.norm(x, axis=2) < R).all(1)
        T.append(np.stack([num(g, p) for g, p in q], 1)[ok])
        for j in range(4):
            for a, b in zip(T[-1][:, j], x[ok, j]):
                X[a] = b
    T = np.concatenate(T)
    u, T = np.unique(T, return_inverse=True)
    return T.reshape(-1, 4), np.array([X[a] for a in u])


if __name__ == "__main__":
    R = float(sys.argv[1])
    T, X = ball(R)
    N = len(X)
    r = np.linalg.norm(X, axis=1)
    ea = np.sort(np.stack([T[:, p] for p in PR], 1), 2)
    uq, ie = np.unique(ea[..., 0] * N + ea[..., 1], return_inverse=True)
    ie = ie.reshape(-1, 6)
    E = np.stack([uq // N, uq % N], 1)
    m = len(E)
    l0 = np.linalg.norm(X[E[:, 1]] - X[E[:, 0]], axis=1)
    rin = float(sys.argv[2])
    room = r < rin
    outer = r > R - 1.0
    free = ~outer
    free[room] = False
    fr = np.where(free)[0]
    r_ = np.arange(m)
    I6, J6 = np.repeat(ie, 6, 1).ravel(), np.tile(ie, (1, 6)).ravel()

    def law(phi, jac=True):
        l = l0 * np.exp((phi[E[:, 0]] + phi[E[:, 1]]) / 2)
        L = l[ie]
        d = 2 * np.pi - np.bincount(ie.ravel(), angles(L).ravel(), m)
        K = np.bincount(E.ravel(), np.repeat(l * d / 2, 2), N)
        if not jac:
            return K
        dA = np.stack([angles(L + 1e-40j * np.eye(6)[k]).imag / 1e-40 for k in range(6)], 2)
        Q = -coo_matrix((dA.ravel(), (I6, J6)), shape=(m, m)).tocsr()
        M = coo_matrix((np.r_[l, l] / 2, (np.r_[E[:, 0], E[:, 1]], np.r_[r_, r_])), shape=(N, m)).tocsr()
        S = coo_matrix((np.repeat(l * d / 4, 4), (np.repeat(E, 2, 1).ravel(), np.tile(E, (1, 2)).ravel())), shape=(N, N))
        return K, (M @ Q @ M.T + S).tocsr()

    C = float(sys.argv[3])
    kn = np.where(~free)[0]
    J0 = law(np.zeros(N))[1]
    b = (C - 1) * rin
    for rnd in range(8):
        psi = np.where(outer, 1 + b / np.maximum(r, 1e-9), C)
        if rnd == 0:
            psi[fr] = splu(J0[fr][:, fr].tocsc()).solve(-(J0[fr][:, kn] @ psi[kn]))
            phi = 2 * np.log(psi)
        else:
            phi[kn] = 2 * np.log(psi[kn])
        for it in range(40):
            K, J = law(phi)
            err = float(abs(K[fr]).max())
            if err < 1e-10:
                break
            dx = splu(J[fr][:, fr].tocsc()).solve(-K[fr])
            step = min(1, 0.5 / abs(dx).max())
            while step > 1e-6:
                q = phi.copy()
                q[fr] += dx * step
                with np.errstate(invalid="ignore"):
                    e2 = abs(law(q, False)[fr]).max()
                if np.isfinite(e2) and e2 < err * 1.5:
                    break
                step /= 2
            phi = q
        psi = np.exp(phi / 2)
        far = (r > R / 2) & (r < R - 1.2)
        a1, a0 = np.polyfit(1 / r[far], psi[far], 1)
        if abs(a1 - b) < 1e-5:
            break
        b = float(a1)
    # clocks: value 1 far away with unknown fall: N psi = 1 - s2 b / r outside, s1 in the room
    lu = splu(J[fr][:, fr].tocsc())

    def clocks(inside, fall):
        n = np.where(outer, (1 - fall / np.maximum(r, 1e-9)) / psi, inside)
        n[fr] = lu.solve(-(J[fr][:, kn] @ n[kn]))
        return n

    def clean(inside):  # outer fall made to fit what comes from inside
        f = 0.0
        g = lambda f: np.polyfit(1 / r[far], (clocks(inside, f) * psi)[far], 1)[0] + f
        g0, g1 = g(0.0), g(1.0)
        return clocks(inside, -g0 / (g1 - g0))

    N1, N2 = clean(0.0), clean(1.0)
    N2 = N2 - N1
    l = l0 * np.exp((phi[E[:, 0]] + phi[E[:, 1]]) / 2)
    L = l[ie]
    d = 2 * np.pi - np.bincount(ie.ravel(), angles(L).ravel(), m)
    dA = np.stack([angles(L + 1e-40j * np.eye(6)[k]).imag / 1e-40 for k in range(6)], 2)
    Q = -coo_matrix((dA.ravel(), (I6, J6)), shape=(m, m)).tocsr()
    pull = lambda n: (lambda e: e * d + Q.T @ (e * l))((n[E[:, 0]] + n[E[:, 1]]) / 2)
    mid = (X[E[:, 0]] + X[E[:, 1]]) / 2
    rm = np.linalg.norm(mid, axis=1)
    cs = ((X[E[:, 1]] - X[E[:, 0]]) * mid).sum(1) / np.maximum(rm, 1e-9) / l0
    ss = []
    for a, z in ((rin + 0.6, R / 2), (rin + 1.0, R / 2 + 0.6), (rin + 0.6, R - 1.6)):
        t = np.clip((rm - a) / (z - a), 0, 1)
        test = l * (cs**2 - 1 / 3) * np.sin(np.pi * t) ** 2
        ss.append(float(-(test @ pull(N1)) / (test @ pull(N2))))
    Nn = N1 + ss[0] * N2
    ex = (1 - b / np.maximum(r, 1e-9)) / (1 + b / np.maximum(r, 1e-9))
    i, j = E.T
    z = (Nn[i] * Nn[j] < 0) & free[i] & free[j]
    t = Nn[i][z] / (Nn[i][z] - Nn[j][z])
    rs = np.linalg.norm(X[i][z] + t[:, None] * (X[j] - X[i])[z], axis=1)
    ph = np.exp(np.log(psi[i][z]) * (1 - t) + np.log(psi[j][z]) * t)
    area = float(np.mean(4 * np.pi * rs**2 * ph**4)) if z.any() else None
    rows = []
    for q in np.arange(1.0, R - 1, 0.5):
        s = (abs(r - q) < 0.13) & free
        if s.any():
            rows.append([float(r[s].mean()), float(Nn[s].mean()), float(ex[s].mean()), float(psi[s].mean()), float((1 + b / r[s]).mean())])
    g = free & (r > rin + 0.6)
    out = dict(C=C, room=rin, ball=R, texts=N, law_error=err, rounds=rnd, b=float(b), mass=2 * float(b), far_value=float(a0), room_clock=ss, room_clock_flat_guess=float((2 - C) / C), stop_radius=float(rs.mean()) if z.any() else None, stop_spread=float(rs.std()) if z.any() else None, stop_area=area, exact_area=float(64 * np.pi * b**2), clock_error=float(abs(Nn - ex)[g].max()), psi_error=float(abs(psi / (1 + b / np.maximum(r, 1e-9)) - 1)[g].max()), rows=rows)
    print({a: (np.round(v, 3).tolist() if a == "rows" else v) for a, v in out.items()}, flush=True)
    json.dump(out, open(f"../data/toe_pass13149_hole_{R:g}_{rin:g}_{C:g}.json", "w"), indent=1)
