"""Pass 13148e: which kinds of matter in the sea give gravity its right sign?  Cubic grid, space stretched in waves q along x, two ways:
 conformal: lengths e^phi, phi = eps cos qx;   shear: y longer, z shorter, e^(h/2), e^(-h/2), h = eps cos qx (this is a gravity wave standing still).
Energy at rest per text to second order: E2 = A + B q^2.  Einstein: B(conformal) = - 1/(16 pi G), B(shear) = + 1/(64 pi G), ratio -4.
Matter: scalar (coupling xi to curvature), photon, electron (Wilson).  Zero-point energy + w/2 per wave, for electrons - w."""
import json

import numpy as np

s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]
al = [np.kron(s[0], q) for q in s]
be = np.kron(s[2], np.eye(2)).astype(complex)


def energy(kind, phi, h, kx, ky, kz, q, eps):
    """phi, h: functions of x"""
    n = LX
    x = np.arange(n)
    I = np.eye(n)
    S = np.roll(I, 1, axis=1).astype(complex)  # value at x + 1
    S = S * np.exp(1j * kx)
    Dx = S - I
    dy, dz = np.exp(1j * ky) - 1, np.exp(1j * kz) - 1
    d = np.diag
    p0, p1, h0, h1 = phi(x), phi(x + 0.5), h(x), h(x + 0.5)
    if kind[0] == "scalar":
        A = Dx.conj().T @ d(np.exp(p1)) @ Dx + d(np.exp(p0) * (np.exp(-h0) * abs(dy) ** 2 + np.exp(h0) * abs(dz) ** 2))
        lap = np.roll(p0, 1) + np.roll(p0, -1) - 2 * p0
        g2 = ((np.roll(p0, -1) - p0) ** 2 + (np.roll(p0, 1) - p0) ** 2) / 2
        dh2 = ((np.roll(h0, -1) - h0) ** 2 + (np.roll(h0, 1) - h0) ** 2) / 2
        A = A + kind[1] * d(np.exp(p0) * (-4 * lap - 2 * g2) - dh2 / 2)
        w = d(np.exp(-1.5 * p0))
        return 0.5 * np.sqrt(np.maximum(np.linalg.eigvalsh(w @ A @ w), 0)).sum() / n
    if kind[0] == "photon":
        # E_x between x and x+1; E_y, E_z at x.  B_x at x; B_y, B_z between
        O = np.zeros((n, n))
        C = np.block([[O, -dz * I, dy * I], [dz * I, O, -Dx], [-dy * I, Dx, O]])
        e = np.r_[np.exp(p1), np.exp(p0 - h0), np.exp(p0 + h0)]
        b = np.r_[np.exp(-p0), np.exp(-p1 + h1), np.exp(-p1 - h1)]
        w = d(e**-0.5)
        return 0.5 * np.sqrt(np.maximum(np.linalg.eigvalsh(w @ C.conj().T @ d(b) @ C @ w), 0)).sum() / n
    r = kind[1]
    # hop in x: symmetric weight 1; y and z with e^{-h/2}, e^{h/2}
    H = np.kron((S - S.conj().T) / 2j, al[0]) + r * np.kron(I - (S + S.conj().T) / 2, be)
    H = H + np.kron(d(np.exp(-h0 / 2)) * np.sin(ky), al[1]) + np.kron(d(np.exp(h0 / 2)) * np.sin(kz), al[2])
    H = H + r * np.kron(d(np.exp(-h0) * (1 - np.cos(ky)) + np.exp(h0) * (1 - np.cos(kz))), be)
    w = np.exp(-p0 / 2).repeat(4)
    ev = np.linalg.eigvalsh(w[:, None] * H * w[None])
    return -ev[ev > 0].sum() / n


if __name__ == "__main__":
    out = []
    zero = lambda x: 0 * x
    ng = 8
    g = (np.arange(ng) + 0.5) * 2 * np.pi / ng
    ks = [(a, b) for a in g[: ng // 2] for b in g[: ng // 2]]
    for kind in (("scalar", 0.0), ("scalar", 1 / 6), ("photon", 0), ("electron", 1.0), ("electron", 0.5)):
        for way in ("conformal", "shear"):
            rows = []
            for LX in (16, 24):
                for nq in (1, 2, 3):
                    q = 2 * np.pi * nq / LX
                    eps = 0.04
                    f = lambda t: (lambda x: t * np.cos(q * x))
                    t2 = 0
                    kxs = (np.array([0.25, 0.75]) * np.pi) / LX
                    for ky, kz in ks:
                        for kx in kxs:
                            a = [energy(kind, f(t) if way == "conformal" else zero, zero if way == "conformal" else f(t), kx, ky, kz, q, eps) for t in (-eps, 0, eps)]
                            t2 += (a[0] + a[2] - 2 * a[1]) / (2 * eps**2)
                    rows.append((q, t2 / len(ks) / len(kxs)))
            rows = np.array(rows)
            Q2 = (2 * np.sin(rows[:, 0] / 2)) ** 2
            c = np.polyfit(Q2, rows[:, 1], 2)
            out.append(dict(kind=kind[0], par=kind[1], way=way, A=float(c[2]), B=float(c[1]), C=float(c[0]), misfit=float(abs(np.polyval(c, Q2) - rows[:, 1]).max()), rows=rows.tolist()))
            print({a: (round(b, 6) if isinstance(b, float) else b) for a, b in out[-1].items() if a != "rows"}, flush=True)
    json.dump(out, open("../data/toe_pass13148_mix.json", "w"), indent=1)
