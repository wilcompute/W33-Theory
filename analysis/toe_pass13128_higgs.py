"""Pass 13128a: which coupling of a plain field to curvature does the balance rule allow?
Action term -(xi/2) R phi^2.  Total capacity change of a ball = matter part (tested on the lattice, wave by wave) + surface part -2 pi xi * surface integral of phi^2 (Wald):
   total = 2 pi [ int w T00 + (1/2R) int phi^2 - xi surf phi^2 ] = 2 pi [ int w T00(improved with 1/6) + (1/6 - xi) surf phi^2 ].
 sym    : exact algebra.  The rule returns a source with coefficient 1/4 - 5 xi/2 in front of grad_a grad_b phi^2; the theory's own source has -xi.  Equal only for xi = 1/6.
 shells : the matter part, with only ONE wave (one l, one k) weakly excited, so that phi^2 is far from uniform inside the ball.  13125 only tested warm fields with all waves.
 mass   : the weight of mass energy for a plain field, as a function of mR (the small lattice error of the massless case is taken out)."""
import json, numpy as np, sympy as sp
from multiprocessing import Pool
from toe_pass13125_capacity import entropy


def sym():
    r, R, xi, a, b = sp.symbols("r R xi a b", positive=True); f = a + b * r**2 / 6; w = (R**2 - r**2) / (2 * R); I = lambda y: sp.integrate(4 * sp.pi * r**2 * y, (r, 0, R))      # b = Laplacian of phi^2
    extra = sp.expand(I(f) / (2 * R) - xi * 4 * sp.pi * R**2 * f.subs(r, R)); unit = 4 * sp.pi * R**4 / 15                      # unit: what one unit of energy density gives
    ident = sp.simplify(extra - (I(w * (-sp.Rational(1, 6)) * b) + (sp.Rational(1, 6) - xi) * 4 * sp.pi * R**2 * f.subs(r, R)))
    hom = sp.factor(extra.coeff(a)); inh = sp.simplify(extra.coeff(b) / unit)
    return dict(identity_residual=str(ident), uniform_part=str(hom), gradient_coefficient=str(sp.expand(inh)), solutions=[str(s) for s in sp.solve(sp.Eq(inh, -xi), xi)], xi_without_surface_part=str(-inh.subs(xi, 0)))


def shell(j):
    """one wave (l, kR near target) with a small mean number eps of quanta; first-order change of S"""
    l, N, Rs, ks, m, eps = j; r = np.arange(1, N + 1.); K = np.diag((np.where(r > 1, (r - .5)**2, 0.) + (r + .5)**2 + l * (l + 1)) / r**2); K[0, 0] = 1.5**2 + l * (l + 1); o = -(r[:-1] + .5)**2 / (r[:-1] * r[1:]); K += np.diag(o, 1) + np.diag(o, -1)
    k2, V = np.linalg.eigh(K); w2 = k2 + m * m; w = np.sqrt(w2); out = []; a = r + .5; g = 2 * np.pi
    for R in Rs:
        X0, P0 = (V[:R] / (2 * w)) @ V[:R].T, (V[:R] * (w / 2)) @ V[:R].T; S0 = entropy(X0, P0); Q = R + .5; W = lambda y: np.maximum(Q * Q - y * y, 0) / (2 * Q)
        for kR in ks:
            i = int(np.argmin(abs(np.sqrt(k2) * Q - kR))); v = V[:, i]; f = eps * v**2 / w[i]; p2 = f * w2[i]; gr = eps / w[i] * (v[:-1] / r[:-1] - v[1:] / r[1:])**2 * a[:-1]**2; S = entropy(X0 + np.outer(v[:R], v[:R]) * eps / w[i], P0 + np.outer(v[:R], v[:R]) * eps * w[i]) - S0
            out.append(dict(l=l, R=R, kR=float(np.sqrt(k2[i]) * Q), m=m, dS=float(S), energy=float(g * ((W(r) * (p2 + l * (l + 1) / r**2 * f) / 2).sum() + (W(a[:-1]) * gr / 2).sum())), field=float(g * f[:R].sum() / (2 * Q)), mass=float(g * (W(r) * m * m * f / 2).sum()), surface=float(g * (f[R - 1] + f[R]) / 2), centre_to_edge=float(f[0] / (f[R] / r[R]**2)) if l == 0 else None))
    return out


if __name__ == "__main__":
    A = sym(); print(A)
    with Pool(4) as p:
        sh = sum(p.map(shell, [(l, 500, (10, 20, 30), (.5, 1., 1.5, 2., 2.5, 3.), 0., 1e-3) for l in range(4)]), []); Ms = (.0025, .005, .01, .02, .04, .08)
        mm = sum(p.map(shell, [(0, 500, (10, 20, 30), (.5, 1.), m, 1e-3) for m in Ms]), [])
    for q in sh: q["ratio"] = q["dS"] / (q["energy"] + q["field"]); q["ratio_with_surface"] = q["dS"] / (q["energy"] + q["field"] - q["surface"] / 6); q["ratio_energy_only"] = q["dS"] / q["energy"]; print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in q.items() if k in ("l", "R", "kR", "ratio", "ratio_with_surface", "ratio_energy_only", "centre_to_edge")})
    base = {(q["R"], round(q["kR"], 3)): q["ratio"] for q in sh if q["l"] == 0}
    rows = sorted([dict(mR=q["m"] * (q["R"] + .5), R=q["R"], kR=q["kR"], c=(q["dS"] - base[q["R"], round(q["kR"], 3)] * (q["energy"] + q["field"])) / q["mass"], share=q["mass"] / q["dS"]) for q in mm], key=lambda q: q["mR"])
    for q in rows: print({k: round(v, 4) for k, v in q.items()})
    u = [q for q in rows if q["mR"] < .45]; fit = np.polyfit(np.log([q["mR"] for q in u]), [q["c"] for q in u], 1); print("c = %.2f %+.2f ln(mR)" % (fit[1], fit[0]))
    json.dump(dict(mass_fit=fit.tolist(), algebra=A, shells=sh, mass=rows), open("data/toe_pass13128_higgs.json", "w"), indent=1)
