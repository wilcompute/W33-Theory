"""Pass 13210 C: the jitter of a world made of random copies.   voter rule on a cubic lattice: a site takes the bit of a random neighbour.
 1 lattice runs: (a) bits alone, half and half: the likeness of two sites falls like  c l/r  (theory: G(r)/G(0) = .3149/r);  (b) a ball that never changes: mean of the field around it = capacity / r.
 2 numbers for the real world, if every cell (Planck length l) makes one copy per light step (D = l c/6) and u is read from single bits:  spectrum of u: S(k) = 4 pi c l/k^2, each wave forgets itself at the rate D k^2.  force on a body: 2 c^2 grad u (from N = (1-u)/(1+u)).
   memory time of a region R: R^2/D.  longer than the age of the world = frozen bumps: size of the random pull on a body of radius R.
   LISA Pathfinder: relative pull of two bodies, 1.7e-15 m/s^2 per root Hz at mHz (Armano et al 2018), bodies of 2.3 cm half size, .376 m apart.
 K = number of independent copies read per cell needed to pass (the noise power falls like 1/K);  F = how much faster than light steps the copying has to be."""
import json, sys
import numpy as np
from scipy.integrate import quad
c0 = .3149; l, c, AGE = 1.616e-35, 2.998e8, 4.35e17
def lattice(L=48, T=1500, skip=600, ball=0, seed=0):
    r = np.random.default_rng(seed); s = r.integers(0, 2, (L, L, L), dtype=np.int8) * 2 - 1; g = np.arange(L) - L // 2; d2 = g[:, None, None] ** 2 + g[None, :, None] ** 2 + g[None, None, :] ** 2; B = d2 <= ball ** 2; edge = d2 >= (L // 2 - 1) ** 2; C = np.zeros(L // 2); m = np.zeros((L, L, L)); n = 0
    for t in range(T):
        if ball: s[B] = 1; s[edge] = r.integers(0, 2, edge.sum()) * 2 - 1
        k = r.integers(0, 12, s.shape); o = s.copy()          # half of the sites act in each step
        for i in range(6): o = np.where(k == i, np.roll(s, 1 if i % 2 else -1, i // 2), o)
        s = o
        if t >= skip:
            n += 1; m += s
            if not ball: F = np.fft.rfftn(s - s.mean()); K = np.fft.irfftn(abs(F) ** 2, s.shape) / s.size + s.mean() ** 2; C += K[:L // 2, 0, 0]
    return (C / n, None) if not ball else (None, [(float(np.sqrt(d2[L // 2 + i, L // 2, L // 2])), float(np.mean([m[L // 2 + i, L // 2, L // 2], m[L // 2 - i, L // 2, L // 2], m[L // 2, L // 2 + i, L // 2], m[L // 2, L // 2 - i, L // 2], m[L // 2, L // 2, L // 2 + i], m[L // 2, L // 2, L // 2 - i]]) / n)) for i in range(ball, L // 2 - 2)])
form = lambda x: 3 * (np.sin(x) - x * np.cos(x)) / x ** 3 if x > 1e-3 else 1.
def frozen(R):
    """rms pull (one axis) of frozen bumps on a ball of radius R"""
    I = quad(lambda x: x ** 2 * form(x) ** 2, 0, 60, limit=400)[0] / R ** 3; return 2 * c ** 2 * np.sqrt(4 * np.pi * c0 * l / (2 * np.pi ** 2) / 3 * I)
def white(R, d, D):
    """one sided spectrum of the relative pull at low frequency, moving noise"""
    I = quad(lambda x: form(x) ** 2 * 2 * (1 - np.sinc(x * d / R / np.pi)), 1e-6, 60, limit=800)[0] / R; return np.sqrt(2 * (2 * c ** 2) ** 2 / 3 * 4 * np.pi * c0 * l * 2 / D * I / (2 * np.pi ** 2))
if __name__ == "__main__":
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(5) as ex: A = [ex.submit(lattice, 48, 1500, 600, 0, s) for s in (0, 1, 2)]; B = [ex.submit(lattice, 48, 5000, 1000, 5, s) for s in (5, 6)]; C = np.mean([a.result()[0] for a in A], 0); B = np.mean([b.result()[1] for b in B], 0)
    i = np.arange(2, 9); far = [float(np.polyfit(1 / i, C[i], 1)[0])]; print("likeness of two bits at distance r:", {int(k): round(float(C[k]), 4) for k in (1, 2, 3, 4, 6, 8)}, "slope against 1/r: %.3f (theory .315)" % far[0]); x = np.array([b[0] for b in B]); y = np.array([b[1] for b in B]); j = (x >= 7) & (x <= 18); cap, off = np.polyfit(1 / x[j], y[j], 1); print("around a perfect memory of radius 5: u = %.2f/r %+.3f (wall of random bits at 23: expected offset %.3f)" % (cap, off, -cap / 23), "largest miss %.3f" % abs(y[j] - cap / x[j] - off).max())
    D = l * c / 6; o = dict(C=C.tolist(), slope=far[0], ball=[x.tolist(), y.tolist()], capacity=float(cap), offset=float(off), rows=[])
    for R in (.01, .1, 1., 1e3, 6.4e6): q = dict(R=R, memory_in_ages=R * R / D / AGE, pull=float(frozen(R))); o["rows"].append(q); print("size %.0e m: bumps last %.1e ages of the world, random pull %.1e m/s^2" % (R, q["memory_in_ages"], q["pull"]))
    P = frozen(.1) / 1e-8; o["K_gravimeter"] = float(P ** 2); w = lambda f: white(.0285, .376, f * D); F = (w(1.) / 1.7e-15) ** 2; o["F_lisa"] = float(F); print("free fall agrees between 10 cm bodies to 1e-8 m/s^2 -> independent bits per cell needed: %.1e" % P ** 2); print("or copying faster than one per light step by a factor %.1e (LISA Pathfinder)" % F); json.dump(o, open("../data/toe_pass13210_noise.json", "w"), indent=1)
