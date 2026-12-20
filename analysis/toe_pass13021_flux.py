"""Pass 13021.  Families as the three lowest modes on a torus with three flux units (Cremades, Ibanez, Marchesano hep-th/0404229), psi^a, a = 0,1,2.
 (a) couplings psi^a conj(X^b) phi(y): delta_ab for a flat Higgs; deviation for a Higgs with relative ripple e.
 (b) overlaps with Fourier modes of a profile are Weyl operators of one qutrit times a Gaussian.  (c) masses localized at points give M = sum m_p v_p v_p^+, v_p on a plane cubic of the Hesse pencil.
 (d) how many points do the fitted matrices need?  (e) non-universality tolerated by theta (gauge term F of 2109.01630)."""
import json, math, os
import numpy as np
from scipy.optimize import least_squares
from toe_pass13017_theta import fitted, traces, ROOT
N = 3
def modes(n=120, tau=1j, K=6):
    x = np.arange(n) / n; y = np.arange(n) / n; X, Y = np.meshgrid(x, y, indexing="ij"); P = []
    for a in range(N):
        z = np.zeros((n, n), complex)
        for k in range(-K, K + 1): m = k + a / N; z += np.exp(1j * math.pi * N * tau * (m + Y)**2 + 2j * math.pi * N * (m + Y / 2) * X)
        P.append(z)
    P = np.array(P); return P / np.sqrt((abs(P[0])**2).mean()), X, Y
def overlap(P, f): return np.einsum("axy,bxy,xy->ab", P.conj(), P, f) / f.size
def vec(p, tau=1j, K=6): x, y = p; return np.array([sum(np.exp(1j * math.pi * N * tau * (k + a / N + y)**2 + 2j * math.pi * N * (k + a / N + y / 2) * x) for k in range(-K, K + 1)) for a in range(N)])
def npoints(M, n, starts=8, real=False):
    M = M / np.abs(M).max(); s = np.array([1., 30., 30.]); best = 9e9; rng = np.random.default_rng(1)
    w0 = np.linalg.eigvalsh(M)
    def f(p): # basis-independent: eigenvalues on log scale only are trivial; use full matrix up to a common basis = none here
        q = p.reshape(n, 3); A = sum(a[2] * np.outer(vec(a[:2]), vec(a[:2]).conj()) for a in q); d = (A - M); return np.r_[d.real.ravel(), d.imag.ravel()]
    for _ in range(starts):
        b = least_squares(f, np.c_[rng.random((n, 2)), rng.normal(size=n)].ravel(), max_nfev=120); best = min(best, math.sqrt(2 * b.cost))
    return best
if __name__ == "__main__":
    P, X, Y = modes(); O = {}; o = overlap(P, np.ones_like(X)); O["flat"] = float(np.abs(o - np.eye(3)).max()); w = np.exp(2j * math.pi / 3); Z, S = np.diag([1, w, w * w]), np.roll(np.eye(3), 1, 0); W = [np.linalg.matrix_power(Z, i) @ np.linalg.matrix_power(S, j) for i in range(3) for j in range(3)]; rows = []
    for i, j in ((1, 0), (0, 1), (1, 1), (2, 0), (2, 1), (3, 0)):
        M = overlap(P, np.exp(2j * math.pi * (i * X + j * Y))); c = np.array([abs(np.trace(U.conj().T @ M)) / 3 for U in W]); rows.append((i, j, float(c.max()), float(np.sort(c)[-2]), math.exp(-math.pi * (i * i + j * j) / (2 * N))))
    O["weyl"] = rows; e = .05; h = overlap(P, 1 + e * np.cos(2 * math.pi * X) + e * np.cos(2 * math.pi * Y)); O["ripple"] = [e, float(np.abs(h - np.trace(h) / 3 * np.eye(3)).max())]
    def cubic(v): x, y, z = v; return (x**3 + y**3 + z**3) / (x * y * z)
    O["hesse_spread"] = float(np.std([cubic(vec(p)) for p in np.random.default_rng(0).random((40, 2))]) / abs(cubic(vec((.3, .2)))))
    Sm, MD, xu, xd, v = fitted("1e12"); O["points"] = {nm: {n: npoints(M, n) for n in (3, 4)} for nm, M in (("M_U", Sm.astype(complex)), ("M_D", MD))}
    rng = np.random.default_rng(3); T = []
    for ep in (1e-3, 1e-2, .1):
        t = []
        for _ in range(40): H = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); H = (H + H.conj().T) / 2; t.append(max(abs(traces(Sm, MD, xu * (np.eye(3) + ep * H), xd * (np.eye(3) + ep * H), rng)[k]) for k in ("FGu", "FGd")))
        th = .13 / (16 * math.pi**2)**2 * float(np.median(t)); T.append((ep, float(np.median(t)), th, th * (v / 9.4e11)**2))
    O["theta"] = T; print(json.dumps(O, indent=0, default=float)[:2600]); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13021_flux.json"), "w"), indent=1, default=float)
