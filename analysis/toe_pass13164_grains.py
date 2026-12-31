"""Pass 13164a: the size of the world as clock, with many grains and waves (13163a had one wave and no places).
Geometry of space = (stretch psi^4) x (shape).  Rule of the world at each place, 'no energy left over':
   -8 D psi + R psi - W psi^-7 + (2/3) K^2 psi^5 - 16 pi G  sum_i E_i delta_i / psi = 0
K = pace of growth, W = strength of the waves' push (never negative), R, D = bend and Laplacian of the shape.  psi is the odd direction; its overall size is the clock V = mean psi^6.
K is then the only unknown number, and   h(V) = K / 12 pi G   is what drives everything else when V is the time.
 pull:   h depends on where grains are -> compare with Newton in the same closed box (images included), nothing fitted
 clock:  can K^2 become negative (clock stops)?   random shapes of a doughnut world; a round world for comparison
 quantum: two grains as true quantum things, h = sqrt(energy) as an operator
usage: grains.py pull | clock | quantum"""
import json
import sys

import numpy as np
from scipy.sparse.linalg import LinearOperator, gmres


def grid(N):
    k = 2 * np.pi * np.fft.fftfreq(N, 1 / N)
    return np.array(np.meshgrid(k, k, k, indexing="ij"))


def blobs(N, x, s):
    """grains as small round clouds of width s in a box of side 1; each has weight 1"""
    q = grid(N)
    f = np.exp(-(q**2).sum(0) * s**2 / 2)
    return [np.fft.ifftn(f * np.exp(-1j * (q[0] * y[0] + q[1] * y[1] + q[2] * y[2]))).real * N**3 for y in x]


def solve(rho, V=1.0, G=1.0, W=None):
    """flat shape: find psi and K^2 for given size V.  returns K^2, psi, leftover"""
    N = rho.shape[0]
    q2 = (grid(N) ** 2).sum(0)
    lap = lambda f: np.fft.ifftn(-q2 * np.fft.fftn(f)).real
    W = np.zeros_like(rho) if W is None else W
    p = np.full_like(rho, V ** (1 / 6))
    K2 = 24 * np.pi * G * rho.mean() / V
    last = np.inf
    for _ in range(60):
        F = -8 * lap(p) - W * p**-7.0 + 2 / 3 * K2 * p**5 - 16 * np.pi * G * rho / p
        c = V - (p**6).mean()
        left = max(abs(F).max() / (16 * np.pi * G * abs(rho).max()), abs(c) / V)
        if left < 1e-12 or (left < 1e-7 and left > 0.3 * last):  # as far as the numbers of the computer go
            break
        last = left
        d = 7 * W * p**-8.0 + 10 / 3 * K2 * p**4 + 16 * np.pi * G * rho / p**2
        s = d.mean()
        A = lambda f: -8 * lap(f) + d * f
        op = LinearOperator((N**3,) * 2, matvec=lambda f: A(f.reshape(rho.shape)).ravel())
        pre = LinearOperator((N**3,) * 2, matvec=lambda f: np.fft.ifftn(np.fft.fftn(f.reshape(rho.shape)) / (8 * q2 + s)).real.ravel())
        inv = lambda f: gmres(op, f.ravel(), M=pre, rtol=1e-9, atol=0, maxiter=60)[0].reshape(rho.shape)
        a, b = inv(-F), inv(-2 / 3 * p**5)
        # (p^6) mean must become V
        z = (c - (6 * p**5 * a).mean()) / (6 * p**5 * b).mean()
        p = p + a + z * b
        K2 += z
    return K2, p, left


def newton(rho_list, m, G=1.0, a=1.0):
    """energy of all pairs and of each cloud with itself, in the closed box"""
    N = rho_list[0].shape[0]
    q2 = (grid(N) ** 2).sum(0)
    q2[0, 0, 0] = np.inf
    r = sum(k * x for k, x in zip(m, rho_list))
    return -0.5 * 4 * np.pi * G / a * (r * np.fft.ifftn(np.fft.fftn(r) / q2).real).mean()


def pull():
    N, s = 32, 0.055
    out = dict(pairs=[], many=[])
    dist = [0.15, 0.2, 0.25, 0.3, 0.4, 0.5]
    for Gm in (1e-4, 1e-3, 1e-2):
        E, New = [], []
        for d in dist:
            b = blobs(N, [(0.25, 0.5, 0.5), (0.25 + d, 0.5, 0.5)], s)
            K2, p, left = solve(b[0] + b[1], G=Gm)
            assert left < 1e-7 and K2 > 0
            E.append(K2 / (24 * np.pi * Gm))
            New.append(newton(b, (1, 1), Gm))
        E, New = np.array(E), np.array(New)
        out["pairs"].append(dict(Gm=Gm, distance=dist, energy_change=(E - E[-1]).tolist(), newton=(New - New[-1]).tolist(), share=((E - E[-1])[:-1] / (New - New[-1])[:-1]).tolist()))
        print(Gm, "energy / Newton:", np.round(out["pairs"][-1]["share"], 5), "sign:", "closer is less" if E[0] < E[-1] else "closer is MORE", flush=True)
    # many grains, random places and weights, plus waves
    r = np.random.default_rng(1)
    for n in (3, 10, 30):
        x, m = r.random((n, 3)), r.uniform(0.2, 1.8, n) / n
        b = blobs(N, x, s)
        Gm = 1e-3
        rho = sum(k * y for k, y in zip(m, b))
        force = []
        for i in range(min(n, 6)):
            e, f = [], []
            for h in (-0.01, 0.01):
                y = x.copy()
                y[i, 0] += h
                c = list(b)
                c[i] = blobs(N, [y[i]], s)[0]
                K2, *_ = solve(sum(k * z for k, z in zip(m, c)), G=Gm)
                e.append(K2 / (24 * np.pi * Gm))
                f.append(newton(c, m, Gm))
            force.append([-(e[1] - e[0]) / 0.02, -(f[1] - f[0]) / 0.02])
        F = np.array(force)
        out["many"].append(dict(n=n, pulls=F.tolist(), worst=float(abs(F[:, 0] - F[:, 1]).max() / abs(F[:, 1]).max())))
        print(n, "grains: largest error of a pull", out["many"][-1]["worst"], flush=True)
    json.dump(out, open("../data/toe_pass13164_pull.json", "w"), indent=1)


def bend(g):
    """bend R and Laplacian of a shape g (3,3,N,N,N) in the closed box, spectral"""
    N = g.shape[-1]
    q = grid(N)
    q = np.where(abs(q) > np.pi * N * 0.999, 0, q)
    D = lambda f, a: np.fft.ifftn(1j * q[a] * np.fft.fftn(f)).real
    I = np.linalg.inv(g.transpose(2, 3, 4, 0, 1)).transpose(3, 4, 0, 1, 2)
    dg = np.array([[[D(g[a, b], c) for c in range(3)] for b in range(3)] for a in range(3)])
    C = 0.5 * np.einsum("adxyz,dbcxyz->abcxyz", I, np.array([[[dg[d, b, c] + dg[d, c, b] - dg[b, c, d] for c in range(3)] for b in range(3)] for d in range(3)]))
    Ric = np.array([[sum(D(C[a, b, c], a) - D(C[a, b, a], c) for a in range(3)) + sum(C[a, a, d] * C[d, b, c] - C[a, c, d] * C[d, b, a] for a in range(3) for d in range(3)) for c in range(3)] for b in range(3)])
    R = np.einsum("abxyz,abxyz->xyz", I, Ric)
    root = np.sqrt(np.linalg.det(g.transpose(2, 3, 4, 0, 1)))
    lap = lambda f: sum(D(root * sum(I[a, b] * D(f, b) for b in range(3)), a) for a in range(3)) / root
    return R, lap, root


def clock():
    """lowest value of  -8 D + R  on a shape: if it is not positive, any matter or wave at all forces K^2 > 0 (put the lowest state into the rule and integrate)"""
    from scipy.sparse.linalg import eigsh

    N, r, rows = 14, np.random.default_rng(2), []
    for amp in (0.05, 0.1, 0.2, 0.3, 0.6):
        for k in range(4):
            q = grid(N)
            f = np.exp(-(q**2).sum(0) / (2 * (2 * np.pi * 1.3) ** 2))
            h = np.array([[np.fft.ifftn(f * np.fft.fftn(r.normal(size=(N,) * 3))).real for _ in range(3)] for _ in range(3)])
            h = (h + h.transpose(1, 0, 2, 3, 4)) / 2
            h *= amp / h.std()
            w, v = np.linalg.eigh(h.transpose(2, 3, 4, 0, 1))
            g = np.einsum("xyzab,xyzb,xyzcb->acxyz", v, np.exp(w), v)  # any shape, always a true shape
            R, lap, root = bend(g)
            S = root**0.5  # make it symmetric
            A = LinearOperator((N**3,) * 2, matvec=lambda f: (S * (-8 * lap(f.reshape(R.shape) / S) + R * f.reshape(R.shape) / S)).ravel())
            low = eigsh(A, 1, which="SA", tol=1e-4, ncv=60, maxiter=600)[0][0]
            rows.append(dict(size_of_dents=amp, lowest=float(low), bend_from=float(R.min()), bend_to=float(R.max())))
        print(amp, [round(x["lowest"], 3) for x in rows[-4:]], "bend up to", round(rows[-1]["bend_to"], 1), flush=True)
    sphere = dict(lowest=6.0, note="round world of radius 1: R = 6 everywhere, lowest = 6 > 0: a thin world has no size-clock")
    json.dump(dict(doughnut=rows, sphere=sphere), open("../data/toe_pass13164_clock.json", "w"), indent=1)


def quantum():
    """two grains (weight 1 each, relative place x in the closed box), world weight M, hbar = c = 1;  i d Psi/dV = h Psi,  h = sqrt( energy / 6 pi G V )"""
    N = 24
    q = grid(N)
    q2 = (q**2).sum(0)
    b = blobs(N, [(0.0, 0.0, 0.0)], 0.06)[0]
    q3 = q2.copy()
    q3[0, 0, 0] = np.inf
    phi = 4 * np.pi * np.fft.ifftn(np.fft.fftn(b) / q3).real
    y = np.arange(N) / N
    y = np.where(y > 0.5, y - 1, y)
    X = np.array(np.meshgrid(y, y, y, indexing="ij"))
    c = np.array([0.3, 0.0, 0.0])
    psi0 = np.exp(-((X - c[:, None, None, None]) ** 2).sum(0) / (4 * 0.1**2)).astype(complex)
    psi0 /= np.sqrt((abs(psi0) ** 2).sum())
    r = np.sqrt((X**2).sum(0))
    out = []
    mass, a0, a1 = 60.0, 1.0, 2.0
    for heavy in (2, 8, 32, 128):
        M = heavy * 2 * mass  # whole world
        T = 0.6  # the time a world without quantum things needs to grow from a0 to a1
        G = 2 / (9 * M) * ((a1**1.5 - a0**1.5) / T) ** 2 * 3 / (4 * np.pi) * 1.5 / 1.5
        G = ((a1**1.5 - a0**1.5) / (1.5 * T)) ** 2 * 3 / (8 * np.pi * M)
        strength = 0.35  # G m m of the pair, kept the same (the rest of the world only grows the box)
        for name, on in (("pull", 1.0), ("no pull", 0.0), ("ordinary time", 1.0)):
            p = psi0.copy()
            n = 160
            for j in range(n):
                a = a0 + (j + 0.5) * (a1 - a0) / n
                dV = 3 * a**2 * (a1 - a0) / n
                H = lambda f: np.fft.ifftn(q2 * np.fft.fftn(f)) / (mass * a**2) - on * strength * phi / a * f
                pace = np.sqrt(M / (6 * np.pi * G * a**3))
                # small space of states reached by H
                B, al, be = [p.ravel() / np.linalg.norm(p)], [], []
                nrm = np.linalg.norm(p)
                for k in range(14):
                    w = H(B[-1].reshape(p.shape)).ravel()
                    al.append(np.vdot(B[-1], w).real)
                    for v in B:
                        w = w - np.vdot(v, w) * v
                    be.append(np.linalg.norm(w))
                    if be[-1] < 1e-12:
                        break
                    B.append(w / be[-1])
                e, U = np.linalg.eigh(np.diag(al) + np.diag(be[: len(al) - 1], 1) + np.diag(be[: len(al) - 1], -1))
                E = M + e
                assert E.min() > 0
                f = pace * (e / (2 * M) if name == "ordinary time" else np.sqrt(E / M) - 1)
                z = U @ (np.exp(-1j * f * dV) * U[0])
                p = nrm * (np.array(B[: len(al)]).T @ z).reshape(p.shape)
            out.append(dict(heavy=heavy, case=name, chance=float((abs(p) ** 2).sum()), mean_distance=float((abs(p) ** 2 * r).sum()), close=float((abs(p[r < 0.15]) ** 2).sum())))
            keep = p if name == "pull" else keep
            if name == "ordinary time":
                out[-1]["same_as_size_clock"] = float(abs(np.vdot(keep, p)) ** 2)
        print(heavy, [{k: (round(v, 5) if isinstance(v, float) else v) for k, v in o.items() if k != "heavy"} for o in out[-3:]], flush=True)
    json.dump(out, open("../data/toe_pass13164_quantum.json", "w"), indent=1)


if __name__ == "__main__":
    dict(pull=pull, clock=clock, quantum=quantum)[sys.argv[1]]()
