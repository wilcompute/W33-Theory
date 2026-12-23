"""Pass 13113, separate idea: weigh the flavour model in bits.  ln evidence (Laplace) of the ten-parameter equal-step model against the 13 free numbers of the Standard Model, log-uniform priors of common width W for every positive number (uniform for the phase); the same comparison with the step fixed to 2 pi.  Signs: one bit for each of the four signed entries."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FC = os.path.join(HERE, "..", "research", "flavour_check"); sys.path.insert(0, FC)
import independent as I
SIG = [.08 / 3.37, .03 / 1.71, .0048 / .5138, .01 / .75, .02 / 1.5, .006 / .719, .01, .01, .01, .00082 / .22707, .00046 / .0465, .00009 / .00411]
def jac(z):
    f = lambda y: np.array(I.residuals(np.r_[y[0], y[0] - y[1], y[0] - 2 * y[1], y[2:9]], y[9], 1)); h = np.r_[.01, .003, .0002, .0002, .0004, .0003, .02, .005, .005, .005]
    return np.array([(f(z + d) - f(z - d)) / (2 * d.max()) for d in np.diag(h)]).T
def bits(chi2, J, z, W, fixed=()):
    # to logarithms: mu = p^3, a = p^3; r, k, x_d are already logs; step -> ln(step); x_U -> ln
    s = np.r_[1, z[1], abs(z[2:6]) / 3, 1, 1, 1, z[9]]; A = (J * s)[:, [i for i in range(10) if i not in fixed]]; k = A.shape[1]; lnE = -chi2 / 2 + k / 2 * math.log(2 * math.pi) - .5 * np.linalg.slogdet(A.T @ A)[1] - k * math.log(W); return -lnE / math.log(2) + 4
def sm(W): return -sum(math.log(math.sqrt(2 * math.pi) * s / W) for s in SIG) / math.log(2) - math.log2(math.sqrt(2 * math.pi) * .023 / (2 * math.pi))
if __name__ == "__main__":
    o = min((x for x in json.load(open(os.path.join(FC, "equal_steps.json"))) if x["drop"] < 0), key=lambda x: x["chi2"]); z = np.array(o["z"]); os.chdir(FC); I.CO = I.loops(); J = jac(z); err = np.sqrt(np.diag(np.linalg.inv(J.T @ J))); print("errors now / stored", (err / np.array(o["err"])).round(2)); out = []
    for W in (7., 13.8, 23.): b = (sm(W), bits(o["chi2"], J, z, W), bits(3.12, J, z, W, (1,))); out.append(dict(W=W, sm=b[0], model=b[1], model_2pi=b[2])); print("prior width %.1f nats: SM %.1f bits, model %.1f, model with 2 pi %.1f; saved %.1f / %.1f" % (W, *b, b[0] - b[1], b[0] - b[2]))
    json.dump(dict(rows=out, ratio=(err / np.array(o["err"])).tolist()), open(os.path.join(HERE, "..", "data", "toe_pass13113_bits.json"), "w"), indent=1)
