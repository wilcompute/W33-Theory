"""Pass 13182 B: the staircase from one family charge.  Families carry charge 0, k, 2k of one extra force, broken by a field s of charge -1.
 (1) the extra force moves the mass terms of the carriers by (charge) x (mass^2 of s): steps are exactly equal.  checked by free search with s included.
 (2) size of the break: known anomaly-driven term  <s>^2/M^2 = g2 TrQ/(192 pi^2), TrQ = 24 x mixed anomaly with E6 = 24 x 3 x 3k.  mass step q = (<s>/M)^k against the fitted 1/16.
 (3) neutral strength from a circle of size 1/R: M5^3 = MPl^2/(2 pi R)."""
import json
import numpy as np
from scipy.optimize import minimize
import toe_pass13181_force as F
def search(de, gF=3., xi=4., k=1):
    n = np.array([0, k, 2 * k]); best = None
    for s in range(5):
        r = np.random.default_rng(s); x0 = np.r_[r.normal(size=162) * .15, 1.]
        def f(z): X = (z[:81] + 1j * z[81:162]).reshape(27, 3); p = (abs(X) ** 2).sum(0); D = n @ p - z[162] ** 2 + xi; m = -np.ones(3); g = F.grad(X, 1., m) + 2 * 2 * gF * D * X * n; return F.energy(X, 1., m) + gF * D * D + 2 * de / k * z[162] ** 2, np.r_[g.real.ravel(), g.imag.ravel(), -4 * gF * D * z[162] + 4 * de / k * z[162]]
        o = minimize(f, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=5000, maxfun=9000, ftol=1e-15, gtol=1e-9)); best = o if best is None or o.fun < best.fun else best
    X = (best.x[:81] + 1j * best.x[81:162]).reshape(27, 3); p = (abs(X) ** 2).sum(0); return [float(v) for v in p / p.sum()]
if __name__ == "__main__":
    old = json.load(open("../data/toe_pass13181_force.json"))["free_amplitude"]; o = dict(shares={str(d): dict(with_charge=search(d), staircase_put_in=old[str(d)]["occupied"]) for d in (.2, .37, .5, .8)}); o["charge_two"] = search(.5, k=2)
    o["mass_step"] = {k: {g2: float((g2 * 216 * k / 192 / np.pi ** 2) ** (k / 2)) for g2 in (.4, .5, .6)} for k in (1, 2, 3, 4)}; o["fitted"] = 1 / 16
    N = json.load(open("../data/toe_pass13180_neutrino.json")); o["circle"] = {}
    for c in (1.2e16, 3e16, 1e17): M5 = (2.435e18 ** 2 * c / 2 / np.pi) ** (1 / 3); s = 2.435e18 / M5; o["circle"]["%.1e" % c] = dict(M5=M5, strength=s, **{x: [v / s for v in N[x]["splitting_given_mixing"]] for x in ("0.667", "1.000", "1.500")})
    print(json.dumps(o)); json.dump(o, open("../data/toe_pass13182_charge.json", "w"), indent=1)
