"""Pass 13112. (1) E7 on the elliptic surface with second 16' class n2 = 2 alpha + (flat bundle P0 of the base torus): on the zero fibre F0 of the adjoint field l' is trivial, l'^c = 3 alpha is trivial iff 3P = O on F0.  Massless modes = H^0(F0, D|F0) (Pass 13111).
Explicit parity surface with 3P = O on F0, checked mod a prime.  (2) S_a ~ |Phi(b_a)|, b1+b2+b3 = 0: largest first step given the second.  (3) shape of the light mass matrix from the exchange of a flat-bundle field on F0: a sum of qutrit Weyl operators.
(4) core size and coupling near f(p_a) = 0 from the exact local equation of the parallel track."""
import itertools as it, json, os, random
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__))
# class on F0: (degree, multiple of alpha); order of alpha on F0: tors (None = infinite)
def modes(deg, k, tors):
    if deg: return (deg, 0) if deg > 0 else (0, -deg)
    return (1, 1) if (k == 0 or (tors and k % tors == 0)) else (0, 0)
def spectrum(tors, k2=2):
    c = {"q": (3, 0), "q^c": (3, -1), "l": (3, -2), "l^c": (3, 1), "q'": (0, k2), "q'^c": (0, k2 - 1), "l'": (0, k2 - 2), "l'^c": (0, k2 + 1), "U": (0, 2), "(3,2,2)": (0, 1), "Delta": (-3, 1 - k2), "D": (-3, 2 - k2), "D^c": (-3, -k2), "N": (3, -k2)}
    return {x: modes(*v, tors) for x, v in c.items()}
def surface(P=43, seed=3):
    r = random.Random(seed); T = sp.Symbol("X")
    while True:
        p, q, k, u, a0, a1, a2 = [r.randrange(1, P) for _ in range(7)]; v = 3 * k * k % P; h = (a2 + 3 * v * v) * pow(6 * k, -1, P) % P
        if h == 0: continue
        f = T**3 + p * T + q; x = u + v * T; A = a0 + a1 * T + a2 * T**2; B = sp.expand(h * h * f - x**3 - A * x); d = sp.Poly(4 * A**3 + 27 * B**2, T, modulus=P)
        if d.degree() != 6 or sp.gcd(d, d.diff()).degree() or sp.gcd(d, sp.Poly(f, T, modulus=P)).degree() or (4 * p**3 + 27 * q * q) % P == 0: continue
        b3 = (h * h - v**3 - a2 * v) % P; lam = (3 * v * v + a2) * pow(2 * h, -1, P) % P; x2 = (lam * lam - 2 * v) % P
        assert x2 == v and (4 * a2**3 + 27 * b3**2) % P                 # 2P = -P on the smooth fibre X = infinity
        return dict(prime=P, p=p, q=q, A=[a0, a1, a2], P=[u, v, h], fibre=[a2, b3])
def s_abs(z, tau):
    y = np.imag(z) / tau.imag; n = np.arange(-7, 8) + .5; q = np.exp(1j * np.pi * tau); return np.abs((np.exp(1j * np.pi * (n - .5)) * q**(n**2) * np.exp(2j * np.pi * np.multiply.outer(z, n))).sum(-1)) * np.exp(-np.pi * tau.imag * y**2)
def steps(tau, m, r):
    # half of the points uniform, half pushed towards the zero fibre
    z = r.random((m, 2)) + r.random((m, 2)) * tau; e = np.exp(-r.uniform(0, 9, (m // 2, 2))); z[:m // 2] = e * np.exp(2j * np.pi * r.random((m // 2, 2))); b = np.c_[z, -z.sum(1)]; w = np.floor(b.imag / tau.imag + .5); b = b - w * tau; b = b - np.round(b.real); L = np.sort(np.log(s_abs(b, tau)), 1); return np.c_[L[:, 2] - L[:, 1], L[:, 1] - L[:, 0]]
w3 = np.exp(2j * np.pi / 3); Xm = np.roll(np.eye(3), 1, 0); Zm = np.diag(w3**np.arange(3))
def W(m, n): return np.exp(-1j * np.pi * m * n / 3 * (1)) * np.linalg.matrix_power(Xm, m % 3) @ np.linalg.matrix_power(Zm, n % 3) * (-1)**(((m // 3) * n + (n // 3) * m) * 0)
def tensor(tau, a, R=9):
    """T_ijkl = sum_p g(p)^2/pbar C_ik(m) C'_jl(-m), p = (n+a2) - (m+a1) tau; Weyl operators normalised by W(m)W(-m) = 1"""
    T = np.zeros((3,) * 4, complex)
    for m, n in it.product(range(-R, R + 1), repeat=2):
        p = (n + a[1]) - (m + a[0]) * tau; g = np.exp(-np.pi / 3 * abs(p)**2 / tau.imag)
        if g < 1e-14: continue
        w = np.linalg.matrix_power(Xm, m % 3) @ np.linalg.matrix_power(Zm, n % 3); T += g / np.conj(p) * np.exp(-2j * np.pi / 3 * (m * a[1] - n * a[0])) * np.einsum("ik,jl->ijkl", w, np.linalg.inv(w))
    return T
def core(eps):
    """y''+2y' = 1 - exp(-3y) in x = log r^2 (independent of eps); B = |eps|^(-2/3) exp(-y), y -> x/2 + c.  The line summand is flat: A -> r^2/|eps|^2.  Returns r0 where B leaves its central value (y = 1)"""
    # solve in x with y ~ exp(x - x0); A = eps^-2 B^-2 = eps^(-2/3) exp(2y) -> r^2/eps^2 fixes x0
    s = solve_ivp(lambda x, u: [u[1], 1 - np.exp(-3 * u[0]) - 2 * u[1]], (-14, 40), [np.exp(-14), np.exp(-14)], rtol=1e-10, atol=1e-13, dense_output=True); c = s.sol(40)[0] - 20; assert s.success
    shift = -2 * c - 4 / 3 * np.log(eps) + 0; g = np.linspace(-14, 40, 20001); x1 = g[np.argmin(abs(s.sol(g)[0] - 1))]; return float(np.exp((x1 - shift) / 2)), float(c)
if __name__ == "__main__":
    out = {}; out["generic"], out["torsion"] = spectrum(None), spectrum(3); print("generic", out["generic"]); print("3P=O on F0", out["torsion"]); out["surface"] = surface(); print(out["surface"])
    r = np.random.default_rng(1); best = []; fr = []
    for ti in (1., 1.5, 2., 4., 8., 16.):
        S = np.concatenate([steps(complex(x, ti), 60000, r) for x in (0, .25, .5)]); sel = abs(S[:, 1] - 6.27) < .3; best.append((ti, float(S[sel, 0].max()) if sel.any() else None, int(sel.sum()), float(((abs(S - 6.27) < .3).all(1)).mean())))
    print("Im tau, largest ln(S1/S2) with ln(S2/S3) = 6.27+-0.3, sample, fraction both", best); out["bound"] = best
    # shape of the light matrix
    a = (1 / 3, 0.); sh = {}
    chk = tensor(.2 + 1.1j, (.3, .2)); c2 = tensor(.2 + 1.1j, (1.3, .2)); c3 = tensor(.2 + 1.1j, (.3, 1.2)); sv = lambda T: np.linalg.svd(T.transpose(0, 2, 1, 3).reshape(9, 9), compute_uv=False); print("integer shifts of a are frame changes:", np.allclose(sv(chk), sv(c2)), np.allclose(sv(chk), sv(c3)))
    for name, eq in (("independent", False), ("same", True)):
        L = []
        for ti in np.linspace(.9, 3, 12):
            for a in ((1 / 3, 0.), (0., 1 / 3), (1 / 3, 1 / 3)):
                T = tensor(complex(r.uniform(-.5, .5), ti), a); h = r.normal(size=(700, 3)) + 1j * r.normal(size=(700, 3)); k = h if eq else r.normal(size=(700, 3)) + 1j * r.normal(size=(700, 3)); h, k = (z / np.linalg.norm(z, axis=1)[:, None] for z in (h, k)); s = np.linalg.svd(np.einsum("ijkl,ak,al->aij", T, h, k), compute_uv=False); L.append(np.c_[np.log(s[:, 0] / s[:, 1]), np.log(s[:, 1] / s[:, 2])])
        L = np.concatenate(L); sh[name] = dict(median=np.median(L, 0).tolist(), q95=np.quantile(L, .95, 0).tolist(), both=float((abs(L - 6.27) < 1).all(1).mean()), n=len(L)); print(name, sh[name])
    out["shape"] = sh; e = np.array([1e-1, 1e-2, 1e-3, 1e-4]); R0 = np.array([core(z)[0] for z in e]); out["core_exponent"] = float(np.polyfit(np.log(e), np.log(R0), 1)[0]); print("core radius", R0, "exponent", out["core_exponent"], "c", core(.1)[1])
    json.dump(out, open(os.path.join(HERE, "..", "data", "toe_pass13112_higgs.json"), "w"), indent=1)
