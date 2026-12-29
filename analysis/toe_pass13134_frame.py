"""Pass 13134a: can the frame at rest of the copying floor be noticed?
(1) waves that live on the ORDER of kept events (1+1): K = C/2 (1 + m^2/(2 rho) C)^-1, averaged over pairs with the
    same own time but different speed.  Order from neighbour copying against exact cone.  Also K^2 (two waves at once,
    the building block of a loop).
(2) waves that live on the FLOOR: one loop of a particle whose waves end at the floor's cell size (cut only in space,
    in the floor's rest frame).  Difference of light speeds it causes, per g^2, for cells 10 ... 10^6 times smaller than
    the particle's own length.  Known result (Collins et al. 2004): xi = g^2/(6 pi^2) (1 + 2 int x f'(x)^2 dx), a sum of second derivatives, i.e.
    twice the coefficient computed here; the speed changes by xi/4.  No decrease with smaller cells.
args: order SIDE M SEED | loop"""
import json
import sys

import numpy as np

BINS = ((0, 0.2), (0.2, 0.4), (0.4, 0.55), (0.55, 0.7), (0.7, 0.8))


def order(side, M, seed):
    from toe_pass13133_cone import net

    R, dt, dx, T, d = net("line", side, M, seed)
    r = np.abs(dx[..., 0])
    rho = M / (side * T)
    out = {}
    for name, C in (("copied", R), ("exact", (dt > 0) & (r <= dt))):
        C = C.astype(float)
        m = 14 / T  # own mass
        K = 0.5 * np.linalg.solve(np.eye(M) + (m * m / (2 * rho)) * C, C)
        s = np.sqrt(np.clip(dt**2 - r**2, 0, None))
        v = r / np.where(dt > 0, dt, 1)
        rows = []
        for lo, hi in ((0.05, 0.12), (0.15, 0.22), (0.25, 0.32)):  # own time in units of T
            z = (dt > 0) & (s > lo * T) & (s < hi * T) & (dt < 0.9 * T)
            q = [K[z & (v >= a) & (v < b)] for a, b in BINS]
            rows.append(dict(s=(lo + hi) / 2, wave=[float(x.mean()) for x in q], err=[float(x.std() / len(x) ** 0.5) for x in q], pair=[float((x * x).mean()) for x in q]))
        out[name] = rows
    from scipy.special import j0

    for x in range(3):
        a, b = out["copied"][x], out["exact"][x]
        print(side, seed, "s=%.2f" % a["s"], "J0/2=%.3f" % (0.5 * j0(14 * a["s"])), "copied", np.round(a["wave"], 3), "exact", np.round(b["wave"], 3), "pair", np.round(np.array(a["pair"]) / a["pair"][0], 2), np.round(np.array(b["pair"]) / b["pair"][0], 2), flush=True)
    json.dump(dict(side=side, M=M, seed=seed, **out), open(f"data/toe_pass13134_frame_{side}_{seed}.json", "w"), indent=1)


def loop():
    # Pi(p)=4 g^2 int (k+.k- - m^2)/(D+ D-) F+F-, k+-=k+-p/2 ; coefficient of p0^2 minus that of p1^2, m=1
    cuts = {
        "gauss": (lambda x: np.exp(-(x**2)), lambda x: -2 * x * np.exp(-(x**2)), lambda x: (4 * x * x - 2) * np.exp(-(x**2))),
        "lorentz": (lambda x: 1 / (1 + x * x), lambda x: -2 * x / (1 + x * x) ** 2, lambda x: (6 * x * x - 2) / (1 + x * x) ** 3),
    }
    z, w = np.polynomial.legendre.leggauss(400)
    out = []
    for name, (f, f1, f2) in cuts.items():
        x = np.exp(np.linspace(-14, 7, 40001))
        form = (1 + 2 * np.trapezoid(x * f1(x) ** 2, x)) / (6 * np.pi**2)
        for L in (10.0, 1e3, 1e6):
            u = np.linspace(np.log(1e-4), np.log(60 * L if name == "gauss" else 3e3 * L), 6001)
            k = np.exp(u)
            e = np.sqrt(k * k + 1)
            th = z * np.pi / 2
            k0 = e[:, None] * np.tan(th)[None]
            j = e[:, None] * (np.pi / 2 * w)[None] / np.cos(th)[None] ** 2
            E = k0**2 + (k * k + 1)[:, None]
            F, F1, F2 = f(k / L), f1(k / L) / L, f2(k / L) / L**2
            a = (j * 4 * (E - 2) / E**4 * (k0**2 - (k * k / 3)[:, None])).sum(1) * F**2
            b = (j * (E - 2) / E**2).sum(1) * (F * (F2 / 3 + 2 * F1 / (3 * k)) - F1**2 / 3)
            val = np.trapezoid((a - b) * 4 * np.pi * k**3, u) / (2 * np.pi) ** 4  # 4 g^2 * (p/2)^2 -> 1
            out.append(dict(cut=name, cell=1 / L, difference_per_g2=float(val), formula=float(form)))
            print(out[-1], flush=True)
    json.dump(out, open("data/toe_pass13134_loop.json", "w"), indent=1)


if __name__ == "__main__":
    loop() if sys.argv[1] == "loop" else order(*map(int, sys.argv[2:]))
