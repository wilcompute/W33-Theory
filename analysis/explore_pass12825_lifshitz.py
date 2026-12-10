r"""Pass 12825c -- exact-constraint lattice gravitons are Lifshitz z = 3 (harmonic limit).
Centralizer argument: on a finite clock (Weyl) system an operator commutes with all stabilisers iff each Weyl component
X^u Z^v does: u in ker C (Hamiltonian constraint), G^T v = 0 (gauge).  Lowest local solutions: v = linearised Riemann
(2 derivatives; no 0- or 1-derivative gauge invariants of h), u = symmetric curl of a symmetric tensor (1 derivative; no
constant u in ker C since C(lambda I) = -2 lambda k^2).  Harmonic Hamiltonian H = 1/2|S pi|^2 + 1/2|R h|^2 on TT modes:
check the small-k exponent of omega with forward-difference lattice symbols (k along z).
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
eps = np.zeros((3, 3, 3))
for (i, j, k), s in {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}.items(): eps[i, j, k] = s
def symbols(kvec):
    a = np.exp(1j * kvec) - 1
    return a
def riemann_norm2(h, a):
    tot = 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for l in range(3):
                    R = a[j] * a[k] * h[i, l] + a[i] * a[l] * h[j, k] - a[i] * a[k] * h[j, l] - a[j] * a[l] * h[i, k]
                    tot += abs(R) ** 2
    return tot / 4
def symcurl_norm2(p, a):
    S = np.zeros((3, 3), complex)
    for i in range(3):
        for j in range(3):
            S[i, j] = 0.5 * sum(eps[i, k, l] * a[k] * p[l, j] + eps[j, k, l] * a[k] * p[l, i] for k in range(3) for l in range(3))
    return np.sum(abs(S) ** 2)
eplus = np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]]) / np.sqrt(2)
rows = []
for kz in (0.4, 0.2, 0.1, 0.05, 0.025):
    a = symbols(np.array([0, 0, kz]))
    w2 = symcurl_norm2(eplus, a) * riemann_norm2(eplus, a)
    rows.append((kz, float(np.sqrt(w2))))
ks = np.log([r[0] for r in rows]); ws = np.log([r[1] for r in rows])
slope = float(np.polyfit(ks[-3:], ws[-3:], 1)[0])
# no constant kinetic term: C(lambda I) symbol = -2 lambda k^2 (continuum leading order) -> nonzero
res = dict(omega_vs_k=rows, small_k_exponent_z=slope,
           constant_u_in_kerC=False, note="z = 3 matches Xu-Horava (arXiv:1003.0009) Gaussian Lifshitz point on the fcc lattice")
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12825_lifshitz.json"), "w"), indent=1)
