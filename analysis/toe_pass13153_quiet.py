"""Pass 13153d: how do new waves begin?  A world that grows steadily (H = 1, a = e^t); a wave of number k is born when its length a/k reaches the spacing e of texts (e in units of the
horizon 1/H).  Wave law h'' + 3 h' + k^2/a^2 h = 0.  Starts: quiet (least energy at that moment), or a fixed random length without speed.
Strength of frozen waves  k^3 |h|^2 / (2 pi^2)  in units (H / 2 pi)^2.   Part 2: a grid of texts that grows by births (cells split in 8), every newborn gets its OWN random length:
spectrum of what freezes.    usage: quiet.py"""
import json

import numpy as np
from scipy.integrate import solve_ivp

out = dict(quiet=[], fixed=[])
for e in (0.5, 0.2, 0.1, 0.05, 0.02):
    row = []
    for k in (1.0, 7.0, 50.0):
        t0 = np.log(k * e)
        a = np.exp(t0)
        # quiet: field v = a h, conformal clock; least energy of h with speed h' at birth: |h|^2 = 1/(2 a^3 w), h' = -i w h, w = k/a = 1/e
        w = 1 / e
        h0 = 1 / np.sqrt(2 * a**3 * w)
        z = solve_ivp(lambda t, y: [y[1], -3 * y[1] - k * k * np.exp(-2 * t) * y[0]], (t0, t0 + 14), [h0 + 0j, -1j * w * h0], rtol=1e-10, atol=1e-14 * h0)
        assert z.success
        row.append(float(k**3 * abs(z.y[0, -1]) ** 2 / (2 * np.pi**2) * (2 * np.pi) ** 2))
    exact = 1 + e * e  # cross-check value for Bunch-Davies at birth is not used; printed for size of correction
    out["quiet"].append([e, *row])
    print("spacing", e, "strength for k = 1, 7, 50:", np.round(row, 6), flush=True)
# part 2
rng = np.random.default_rng(1)
n0, levels, runs, e = 4, 4, 60, 0.25
spec = 0
for run in range(runs):
    # box side 1 (comoving); a level has n texts a side, spacing a/n = e at birth and 2e before the next births
    n = n0
    h, v = rng.normal(size=(n,) * 3), np.zeros((n,) * 3)
    t = np.log(n * e)
    for lev in range(levels + 1):
        q = 2 * np.pi * np.fft.fftfreq(n, 1 / n)
        k2 = q[:, None, None] ** 2 + q[None, :, None] ** 2 + q[None, None, :] ** 2
        T = np.log(2) if lev < levels else 6
        # every wave by its own exact answer: h = A (1 - i x) e^{ix} + cc, x = k/(a)
        x0, x1 = np.sqrt(k2) / np.exp(t), np.sqrt(k2) / np.exp(t + T)
        f = lambda x: (1 - 1j * x) * np.exp(1j * x)
        d = lambda x: -(x**2) * np.exp(1j * x)  # dh/dt = -x df/dx,  df/dx = x e^{ix}
        H, V = np.fft.fftn(h), np.fft.fftn(v)
        f0, d0 = f(x0), d(x0)
        det = f0 * d0.conj() - f0.conj() * d0
        det[0, 0, 0] = 1
        A = (H * d0.conj() - f0.conj() * V) / det
        B = (f0 * V - H * d0) / det
        H1, V1 = A * f(x1) + B * f(x1).conj(), A * d(x1) + B * d(x1).conj()
        H1[0, 0, 0], V1[0, 0, 0] = H[0, 0, 0] + V[0, 0, 0] * (1 - np.exp(-3 * T)) / 3, V[0, 0, 0] * np.exp(-3 * T)
        h, v = np.fft.ifftn(H1).real, np.fft.ifftn(V1).real
        t += T
        if lev < levels:
            # births: seven new texts in every cell; start at the mean of old neighbours (straight) plus own random length
            for ax in range(3):
                for name in ("h", "v"):
                    g = h if name == "h" else v
                    m = (g + np.roll(g, -1, ax)) / 2
                    if name == "h":
                        m = m + rng.normal(size=m.shape)
                    g = np.stack([g, m], ax + 1).reshape([s * (2 if z == ax else 1) for z, s in enumerate(g.shape)])
                    if name == "h":
                        h = g
                    else:
                        v = g
            n *= 2
    K = np.rint(np.sqrt(k2) / (2 * np.pi)).astype(int)
    pw = np.abs(np.fft.fftn(h) / n**3) ** 2
    edge = [1, 2, 3, 5, 8, 12, 18, 27]
    s = [[float(np.exp(np.log(np.sqrt(k2[(K >= a) & (K < b)])).mean()) / 2 / np.pi), float((pw * k2**1.5)[(K >= a) & (K < b)].mean())] for a, b in zip(edge[:-1], edge[1:])]
    spec = spec + np.array(s) / runs
out["grid"] = spec.tolist()
sel = (spec[:, 0] > 1.5) & (spec[:, 0] < 24)
out["tilt"] = float(np.polyfit(np.log(spec[sel, 0]), np.log(spec[sel, 1]), 1)[0])
print("grid of births: wave number, strength\n", np.round(spec, 3), "\ntilt", out["tilt"], "(noise put in only at the end would give 3)")
json.dump(out, open("../data/toe_pass13153_quiet.json", "w"), indent=1)
