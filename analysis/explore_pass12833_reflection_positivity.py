r"""Pass 12833d -- does the improved temporal stencil keep a positive transfer matrix?
Euclidean time correlator of one spatial mode with energy^2 w2:
   C(t) = (1/2pi) int dq0 exp(i q0 t) / (K(q0) + w2),  t = 0, 1, 2, ...
Positive transfer matrix (reflection positivity) requires C(t) to be a positive combination of decaying exponentials with
positive bases, in particular no sign changes.  Compare K = (2 sin(q0/2))^2 (nearest neighbour) with
K = (2 sin(q0/2)(2 + cos q0)/3)^2 (improved, next-nearest temporal couplings).
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
nq = 200000; q0 = (np.arange(nq) + 0.5) * 2 * np.pi / nq
kernels = dict(nearest_neighbour=(2 * np.sin(q0 / 2)) ** 2, improved=(2 * np.sin(q0 / 2) * (2 + np.cos(q0)) / 3) ** 2)
res = {}
for name, K in kernels.items():
    rows = {}
    for w2 in (0.01, 0.5, 2.0, 8.0 / 3):
        C = [float(np.mean(np.cos(q0 * t) / (K + w2))) for t in range(0, 12)]
        signs = np.sign(C)
        rows[str(w2)] = dict(C=[round(c, 8) for c in C], sign_changes=int(np.sum(signs[1:] != signs[:-1])))
    res[name] = rows
    print(name, {k: v["sign_changes"] for k, v in rows.items()})
res["reading"] = "sign changes in C(t) imply a non-positive transfer matrix (unphysical oscillating modes)"
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12833_reflection_positivity.json"), "w"), indent=1)

# ---- decisive test: transfer-matrix eigenvalues = roots of z^3 (K(z) + w2) inside the unit circle, and their residues
from numpy.polynomial import polynomial as Pn
def poly_improved(w2):
    a = np.array([-1.0, 2.0, -1.0])                 # z(2 - z - 1/z)        -> -1 + 2z - z^2
    b = np.array([1.0, 4.0, 1.0])                   # z(4 + z + 1/z)        ->  1 + 4z + z^2
    num = Pn.polymul(a, Pn.polymul(b, b)) / 36.0    # z^3 K(z)
    return Pn.polyadd(num, w2 * np.array([0, 0, 0, 1.0]))
def poly_nn(w2):
    return Pn.polyadd(np.array([-1.0, 2.0, -1.0]), w2 * np.array([0, 1.0]))   # z(K + w2)
def poles(pc):
    r = Pn.polyroots(pc); inside = r[np.abs(r) < 1 - 1e-12]
    dp = Pn.polyder(pc)
    # C(t) = sum over inside roots of residue of z^{t-1} z^m/P(z) ... report roots and sign of residue of 1/P at root
    out = []
    for z in inside:
        out.append(dict(root=[float(z.real), float(z.imag)], residue_of_inverse=[float((1 / Pn.polyval(z, dp)).real), float((1 / Pn.polyval(z, dp)).imag)]))
    return out
pr = {}
for w2 in (0.01, 0.5, 2.0):
    pr[str(w2)] = dict(nearest_neighbour=poles(poly_nn(w2)), improved=poles(poly_improved(w2)))
res["transfer_eigenvalues"] = pr
for w2, v in pr.items():
    print("w2", w2, "NN:", [p["root"] for p in v["nearest_neighbour"]], " improved:", [[round(x, 4) for x in p["root"]] for p in v["improved"]])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12833_reflection_positivity.json"), "w"), indent=1)
