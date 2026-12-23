"""Pass 13113: equal logarithmic steps from a Gaussian coupling.  Local lowest-level states <-> number states n; a kernel exp(quadratic) gives M = <n| exp(al a+b+ + be a+^2/2 + ga b+^2/2) |m>.  Leading minors: 1, al, al^3 for every be, ga: singular values 1 : al : al^2.
On a torus with three flux quanta there are exactly three states; the levels at a point z0 are the covariant Taylor coefficients.  R(z0) = h1 h3 / h2^2 (1 for the homogeneous plane) gives the difference of the two steps: ln(s1/s2) - ln(s2/s3) = ln(R R')."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def fock(al, be, ga, n=3):
    M = np.zeros((n, n), complex)
    for i in range(n):
        for j in range(n):
            for k in range(min(i, j) + 1):
                if (i - k) % 2 or (j - k) % 2: continue
                p, q = (i - k) // 2, (j - k) // 2; M[i, j] += al**k / math.factorial(k) * (be / 2)**p / math.factorial(p) * (ga / 2)**q / math.factorial(q) * math.sqrt(math.factorial(i) * math.factorial(j))
    return M
def ratio(z, tau, k=3):
    """R at z for k flux quanta (uses the first three levels of the k sections)"""
    n = np.arange(-9, 10); y = z.imag / tau.imag; B = 2 * np.pi * k / tau.imag; H = np.zeros((3, k), complex)
    for j in range(k):
        m = n + j / k; e = np.exp(1j * np.pi * k * tau * m**2 + 2j * np.pi * k * m * z - np.pi * k * tau.imag * y**2)
        f = [(e * (2j * np.pi * k * m)**d).sum() for d in range(3)]
        # covariant derivative D = d + i B Im z ... : D f = f' + c f with c = i B Im z, D^2 f = f'' + 2 c f' + c^2 f
        c = 1j * B * z.imag; H[0, j], H[1, j], H[2, j] = f[0], (f[1] + c * f[0]) / math.sqrt(B), (f[2] + 2 * c * f[1] + c * c * f[0]) / (B * math.sqrt(2))
    r = abs(np.diag(np.linalg.qr(H.conj().T)[1])); return float(r[0] * r[2] / r[1]**2), r
if __name__ == "__main__":
    r = np.random.default_rng(0); t = []
    for al in (1e-1, 1e-2, math.exp(-2 * math.pi)):
        s = np.linalg.svd(fock(al, al * (.6 + .3j), al * (-.4 + .5j)), compute_uv=False); t.append((al, float(np.log(s[0] / s[1])), float(np.log(s[1] / s[2])), -math.log(al)))
    print("alpha, steps, ln 1/alpha", t); big = [ratio(complex(*r.random(2)), 1j, 40)[0] for _ in range(20)]; print("control: 40 flux quanta, R in", min(big), max(big)); out = {}
    for nm, tau in (("i", 1j), ("rho", np.exp(1j * np.pi / 3)), ("2i", 2j)):
        L = np.array([np.log(ratio(x + y * tau, tau)[0]) for x in np.linspace(0, 1 / 3, 24, endpoint=False) for y in np.linspace(0, 1 / 3, 24, endpoint=False)]); out[nm] = dict(min=float(L.min()), max=float(L.max()), median=float(np.median(L)), rms=float(np.sqrt((L**2).mean()))); print(nm, "ln R", out[nm])
    json.dump(dict(steps=t, control=[min(big), max(big)], lnR=out), open(os.path.join(HERE, "..", "data", "toe_pass13113_oscillator.json"), "w"), indent=1)
