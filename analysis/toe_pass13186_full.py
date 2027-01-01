"""Pass 13186 A: everything at once.  Energy of the circle turn h = exp(i t), t over the whole torus of E6 (six angles), radius 1:
 winding walks of carriers (3 x 78), a states of spin-1/2 78, b states of spin-1/2 27, ns complex spinless 27, and the point where the two heights (fixed weights i, j) give the spinless 27 the cost m * [ (l - 1/2) * touched + 1/2 * equal ] (13185).
 state k is touched by height i if w_i + w_k is minus another weight.  nothing is assumed about the position of h relative to the heights.  result: forces left by h, forces left by h and heights, which states stay light."""
import itertools, json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
import toe_pass13182_twist as W
W27, ROOT = W.W27, W.ROOT; K = 1.32934 / np.pi ** 2.5 / (2 * np.pi) ** 4; KK = np.arange(1, 13); SH = (7 / 9, 2 / 9)
nn = (W27[0] ** 2).sum(); I = 0; Jx = next(k for k in range(27) if abs(W27[k] @ W27[0] - nn / 4) < 1e-9)
touch = lambda i: np.array([any(np.allclose(W27[i] + W27[k] + x, 0) for x in W27) for k in range(27)], float)
TI, TJ = touch(I), touch(Jx); P = np.linspace(1e-4, 6, 3001)
def brane(m, l):                                                          # spline in the phase for each distinct cost
    e = m * ((l - .5) * (SH[0] * TI + SH[1] * TJ) + .5 * (SH[0] * (np.arange(27) == I) + SH[1] * (np.arange(27) == Jx))); f = np.linspace(0, 1, 401); sp = {}
    for x in np.unique(e.round(12)):
        if x > 0:
            c = np.exp(-2 * np.pi * P)[:, None]; S = (1 - c * c) / (2 * (1 + c * c - 2 * c * np.cos(2 * np.pi * f))); y = np.trapezoid(P[:, None] ** 3 * (np.log(1 + x * S / P[:, None]) - np.log(1 + x / 2 / P[:, None])), P, axis=0) / 8 / np.pi ** 2; y[-1] = y[0]; sp[x] = CubicSpline(f, y, bc_type="periodic")
    return e.round(12), sp
def V(t, a, b, ns, e, sp):
    r, f = ROOT @ t, W27 @ t; v = 0.; g = np.zeros(6)
    for k in KK: u = K * k ** -5. * (a - 3); q = K * k ** -5. * (b - 2 * ns); v += u * (6 + np.cos(k * r).sum()) + q * np.cos(k * f).sum(); g -= k * (u * np.sin(k * r) @ ROOT + q * np.sin(k * f) @ W27)
    for x, s in sp.items(): h = np.where(e == x)[0]; z = (f[h] / 2 / np.pi) % 1; v += s(z).sum(); g += s(z, 1) @ W27[h] / 2 / np.pi
    return v, g
def job(z):
    a, b, ns, m, l, n = z; e, sp = brane(m, l); r = np.random.default_rng(1); R = [minimize(V, r.uniform(-9, 9, 6), args=(a, b, ns, e, sp), jac=True, method="BFGS", options=dict(gtol=1e-9)) for _ in range(n)]; o = min(R, key=lambda x: x.fun); t = o.x; un = abs(np.exp(1j * ROOT @ t) - 1) < 2e-2; both = un & (abs(ROOT @ W27[I]) < 1e-9) & (abs(ROOT @ W27[Jx]) < 1e-9); L = abs(np.exp(1j * W27 @ t) - 1) < 2e-2
    return dict(a=a, b=b, ns=ns, cost=m, ratio=l, forces=int(6 + un.sum()), forces_with_heights=int(4 + both.sum()), heights_phase=[float((W27[x] @ t / 2 / np.pi) % 1) for x in (I, Jx)], light=int(L.sum()), light_touched=int((L & ((TI + TJ) > 0)).sum()), hits=sum(bool(x.fun < o.fun + 1e-9) for x in R), energy=float(o.fun), off_by=float(abs((ROOT @ t / 2 / np.pi * 3) - np.round(ROOT @ t / 2 / np.pi * 3)).max()))
if __name__ == "__main__":
    J = [(12., 8., 1, m, l, 40) for m in (0., .1, 1., 10.) for l in (.75, 2.)] + [(16., 8., 1, 1., 2., 40), (12., 8., 3, 1., 2., 40), (12., 8., 1, 100., 2., 40), (16., 8., 1, 100., 2., 40)]
    with ProcessPoolExecutor(5) as ex: o = list(ex.map(job, J))
    for z in o: print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in z.items() if k != "energy"})
    json.dump(o, open("../data/toe_pass13186_full.json", "w"), indent=1)
