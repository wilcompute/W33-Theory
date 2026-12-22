"""Pass 13099: masses for the up-type partners on an elliptic surface S -> C with section O, holomorphic Euler number chi.
Flux class a = P - O for a second section P disjoint from O: a.K = 0, a^2 = -2 chi, so N_X = 0 and N_U = 3 chi.  The U modes sit on the fibres where 2P = O, i.e. at the
3 chi zeros of y_P (a section of L^3).  If p_g > 0 an adjoint field Phi = s(z) dz dx/y, s in H^0(K_C L), gives them the diagonal masses |Phi(b_i)|.
Case p_g = q = 1, C a torus, L = O(0): y_P = c + d wp + e wp', so b1 + b2 + b3 = 0 on C, and M_i^2 ~ V(b_i) = integral over the fibre of |dx/y|^2 (flat base metric)."""
import json, math, os
import numpy as np
from collections import Counter
def counts():
    """y_P has 3(chi + n) zeros if P meets O n times, and n more points come from P = O"""
    return {(chi, n): dict(N_X=-chi + (chi + n), N_U=-chi + 4 * (chi + n), zeros=3 * (chi + n) + n) for chi in (1, 2, 3) for n in (0, 1, 2)}
def wp(z, t, N=12):
    q = np.exp(2j * np.pi * t); u = np.exp(2j * np.pi * z); f = lambda a: a / (1 - a)**2; g = lambda a: a * (1 + a) / (1 - a)**3; p, d = f(u), g(u); c = 1 / 12
    for n in range(1, N): Q = q**n; p = p + f(Q * u) + f(Q / u); d = d + g(Q * u) - g(Q / u); c -= 2 * Q / (1 - Q)**2
    k = 2j * np.pi; return k**2 * (p + c), k**3 * d
def red(z, t): b = np.round(z.imag / t.imag); z = z - b * t; return z - np.round(z.real)
def zeros(fun, t, deg, rng, tries=60):
    """zeros of a meromorphic function on the torus with a pole of order deg at 0 (Newton)"""
    out = []; h = 1e-6
    for _ in range(tries):
        z = rng.random() + t * rng.random()
        for _ in range(60):
            f = fun(z); d = (fun(z + h) - fun(z - h)) / (2 * h); s = f / d; z = red(z - s * min(1, .1 / abs(s)), t)
            if abs(s) < 1e-13: break
        if abs(s) < 1e-9 and abs(z) > 1e-4 and all(abs(red(z - w, t)) > 1e-5 for w in out): out.append(z)
        if len(out) == deg: break
    return out
def agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, np.sqrt(a * b + 0j); b = b if abs(a - b) <= abs(a + b) else -b
    return a
def area(A, B):
    e = np.roots([1, 0, A, B]); a, b, c = (np.sqrt(x + 0j) for x in (e[0] - e[2], e[0] - e[1], e[1] - e[2])); fix = lambda x, y: y if abs(x - y) <= abs(x + y) else -y
    w1, w2 = math.pi / agm(a, fix(a, b)), 1j * math.pi / agm(a, fix(a, c)); return abs((w1.conjugate() * w2).imag)
def area_direct(A, B, n=1200):
    """control: V ~ integral d^2x / |x^3 + A x + B| by polar grids around the roots and inversion outside"""
    rng = np.random.default_rng(0); e = np.roots([1, 0, A, B]); m = 400000; tot = 0; R = 3 * max(abs(e)) + 1     # importance mixture 1/|x-e_i| inside R, 1/|x|^3 outside
    k = rng.integers(0, 4, m); ph = np.exp(2j * np.pi * rng.random(m)); r = rng.random(m); c = np.r_[e, 0]; x = np.where(k < 3, c[k] + 2 * R * r * ph, R / np.maximum(r, 1e-12) * ph)
    dens = sum(np.where(abs(x - q) < 2 * R, 1 / (2 * np.pi * abs(x - q) * 2 * R), 0) for q in e) / 4 + np.where(abs(x) > R, R / (2 * np.pi * abs(x)**3), 0) / 4
    return float(np.mean(1 / abs(np.polyval([1, 0, A, B], x)) / dens))
def sample(seed, t=None):
    r = np.random.default_rng(seed); c = lambda: r.normal() + 1j * r.normal(); t = t or complex(r.uniform(-.5, .5), r.uniform(.9, 1.6)); sc = abs(wp(.5 + .5 * t, t)[0]) + 5; x = (c() * sc, c()); y = (c() * sc**1.5, c() * sc**.5, c()); a = (c() * sc**2, c() * sc, c() * sc**.5, c())
    X = lambda p: x[0] + x[1] * p; Yf = lambda p, d: y[0] + y[1] * p + y[2] * d; Af = lambda p, d: a[0] + a[1] * p + a[2] * d + a[3] * p * p; Bf = lambda p, d: Yf(p, d)**2 - X(p)**3 - Af(p, d) * X(p)
    b = zeros(lambda z: Yf(*wp(z, t)), t, 3, r); D = lambda z: (lambda p, d: 4 * Af(p, d)**3 + 27 * Bf(p, d)**2)(*wp(z, t)); M = sorted((math.sqrt(area(Af(*wp(z, t)), Bf(*wp(z, t)))) for z in b), reverse=True); return t, b, M, D
if __name__ == "__main__":
    c = counts(); assert all(v["N_U"] == v["zeros"] for v in c.values()); q = [(area(A, B), area_direct(A, B)) for A, B in ((1, 1), (-2 + 1j, .5), (.3j, 2))]; q = [a / b for a, b in q]; print("period area / direct integral (should be constant):", np.round(q, 3))
    n3 = nD = 0; sums = []; R = []; N = 1500
    for s in range(N):
        t, b, M, D = sample(s)
        if len(b) != 3: continue
        n3 += 1; sums.append(abs(red(sum(b), t))); R.append((math.log(M[0] / M[1]), math.log(M[1] / M[2])))
        if s < 6: nD += len(zeros(D, t, 12, np.random.default_rng(s), 400)) == 12
    R = np.array(R); o = dict(found3=n3, of=N, max_sum=max(sums), disc12_of6=nD, median=np.median(R, 0).tolist(), p99=np.quantile(R, .99, 0).tolist(), max_total=float(R.sum(1).max()), needed=[6.16, 6.17], area_ratio=q); print(o)
    # exact near-zero statement: V ~ |z|^2 near the zero of Phi; b1 + b2 + b3 = 0 => the two largest of three small masses are equal up to the smallest
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13099_masses.json"), "w"), indent=1)
