"""Pass 13210 D: the one repair (made AFTER the copying world failed the noise test): bits are never copied, only exchanged between neighbours.
 mean field: same equation (the average of an exchange is the average of a copy), so the same 1/r, clock, binding and motion.  jitter: exchanges keep the number of ones; without bodies the bits at different sites are independent: S(k) = l^3 instead of 4 pi c l/k^2.
 lattice run with a perfect memory (bits inside are reset to one) and a far wall of random bits: mean field and likeness of two sites beyond the mean.   same real world numbers as toe_pass13210_noise.py, D = l c/6.
 E waves: cost of distortion k times the value used in B  ->  energy of motion k m v^2/2, speed of ripples of shape c/sqrt(k)  (same two terms of the action);  so equal masses (k = 1) and ripples at light speed are one statement.  ripples need rulers that depend on direction: added, not derived."""
import json
import numpy as np
from scipy.integrate import quad
import toe_pass13210_noise as N
def lattice(L=48, T=6000, skip=1500, ball=5, seed=0):
    r = np.random.default_rng(seed); s = r.integers(0, 2, (L, L, L), dtype=np.int8) * 2 - 1; g = np.arange(L) - L // 2; d2 = g[:, None, None] ** 2 + g[None, :, None] ** 2 + g[None, None, :] ** 2; B = d2 <= ball ** 2; E = d2 >= (L // 2 - 1) ** 2; m = np.zeros(s.shape); P = {k: np.zeros(s.shape) for k in (1, 2, 4)}; n = 0
    for t in range(T):
        a, h = r.integers(0, 3), r.integers(0, 2); x = np.moveaxis(np.roll(s, -h, a), a, 0).copy(); k = r.random(x[::2].shape) < .5; p, q = x[::2].copy(), x[1::2].copy(); x[::2] = np.where(k, q, p); x[1::2] = np.where(k, p, q); s = np.roll(np.moveaxis(x, 0, a), h, a).copy()
        if ball: s[B] = 1; s[E] = r.integers(0, 2, E.sum()) * 2 - 1
        if t >= skip: n += 1; m += s; [P.__setitem__(j, P[j] + s * np.roll(s, -j, 0)) for j in P]
    m /= n; R = np.sqrt(d2); z = (R > 8) & (R < 16); like = {j: float((P[j] / n - m * np.roll(m, -j, 0))[z].mean()) for j in P}; prof = [float(m[(R > i - .5) & (R < i + .5)].mean()) for i in range(6, 21)]; return like, prof
def frozen(R): I = quad(lambda x: x ** 4 * N.form(x) ** 2, 0, 40, limit=800)[0] / R ** 5; return 2 * N.c ** 2 * np.sqrt(N.l ** 3 * I / (2 * np.pi ** 2) / 3)
def white(R, d, D): I = quad(lambda x: x ** 2 * N.form(x) ** 2 * 2 * (1 - np.sinc(x * d / R / np.pi)), 1e-6, 60, limit=1500)[0] / R ** 3; return np.sqrt((2 * N.c ** 2) ** 2 / 3 * 4 * N.l ** 3 / D * I / (2 * np.pi ** 2))
if __name__ == "__main__":
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(5) as ex: A = [f.result() for f in [ex.submit(lattice, seed=i) for i in range(5)]]
    like = {j: float(np.mean([a[0][j] for a in A])) for j in (1, 2, 4)}; err = {j: float(np.std([a[0][j] for a in A]) / 5 ** .5) for j in like}; y = np.mean([a[1] for a in A], 0); x = np.arange(6, 21); cap, off = np.polyfit(1 / x[1:], y[1:], 1); print("mean field: u = %.2f/r %+.3f (expected offset %.3f), largest miss %.3f" % (cap, off, -cap / 23, abs(y[1:] - cap / x[1:] - off).max())); print("likeness beyond the mean at distance 1, 2, 4:", {j: "%.4f +- %.4f" % (like[j], err[j]) for j in like}, "(copying: .27 .14 .06)")
    D = N.l * N.c / 6; o = dict(capacity=float(cap), offset=float(off), like=like, err=err, rows=[])
    for R in (1e-6, .0285, .1): o["rows"].append(dict(R=R, pull=float(frozen(R)), lisa=float(white(R, 13 * R, D)))); print("size %.1e m: random pull %.1e m/s^2, spectrum %.1e m/s^2 per root Hz" % (R, o["rows"][-1]["pull"], o["rows"][-1]["lisa"]))
    o["lisa"] = float(white(.0285, .376, D)); print("LISA Pathfinder: %.1e predicted, limit 1.7e-15" % o["lisa"]); json.dump(o, open("../data/toe_pass13210_swap.json", "w"), indent=1)
