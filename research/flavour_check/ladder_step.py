"""Pass 13095: steps from discrete scale invariance, refitted with the machinery of modular_step.py.
Three-boson Efimov exponent s0: s cosh(pi s/2) = (8/sqrt 3) sinh(pi s/6); energies scale by exp(2 pi/s0)."""
import json, math
from multiprocessing import Pool
from scipy.optimize import brentq
import modular_step as M
s0 = brentq(lambda s: s * math.cosh(math.pi * s / 2) - 8 / math.sqrt(3) * math.sinh(math.pi * s / 6), .5, 1.5)
STEPS = {"Efimov energies 2 pi/s0": 2 * math.pi / s0, "2 pi (control)": 2 * math.pi, "-0.05": 6.217, "+0.05": 6.317}
if __name__ == "__main__":
    print("s0 = %.6f, factor %.2f" % (s0, math.exp(2 * math.pi / s0)))
    with Pool(4) as P: O = P.map(M.one, list(STEPS.items()), chunksize=1)
    for o in O: print("%-28s step %.4f chi2 %.2f" % (o["name"], o["step"], o["chi2"]))
    for lo, hi, n in ((1e12, 1.22e19, "Planck"), (1e12, 2.4e18, "reduced Planck")): print("room for %.2f steps below %s" % (math.log(hi / lo) / (2 * math.pi / s0), n))
    json.dump(dict(s0=s0, fits=O), open("ladder_step.json", "w"), indent=1)
