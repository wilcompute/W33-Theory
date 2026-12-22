"""Pass 13052.  Decisive test of the near-fixed-point S hierarchy (Passes 13050-51): the partner mass must be a non-Hermitian Dirac matrix
S = sum_k s_k l_k r_k^+ with the structure forced by the rotation charges: s_0 maps a vector of the charge-degenerate (1,2) block to e3,
s_1 maps e3 into the block, s_2 acts within the block.  The block mixing angles are O(1) and set by the generic coefficients.
Tree level (FAST mode of independent.py, light C = n VP x^2 M^-1, valid for any M), same approximation for the Hermitian baseline.
For random O(1) block angles and phases, refit the original ten parameters and record chi2."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
import independent as I
I.FAST = True
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
orig_model = I.model
def S_nh(sig, ang):
    al, be, ga, de = ang
    e3 = np.array([0, 0, 1.]); bl = lambda t, ph: np.array([math.cos(t), np.exp(1j * ph) * math.sin(t), 0])
    bp = lambda t, ph: np.array([-np.exp(-1j * ph) * math.sin(t), math.cos(t), 0])
    l = [e3, bl(al, be), bp(al, be)]; r = [bl(ga, de), e3, bp(ga, de)]
    return sum(s * np.outer(lk, rk.conj()) for s, lk, rk in zip(sig, l, r))
def make_model(ang):
    def model(p, xu_, sp_, c=3., s=1.):
        M = np.exp(p[:3]); S = S_nh(M / M[0], ang); a = I.sh(np.array(p[4:7]))
        MU = S * M[0]; MD = math.exp(p[7]) * M[0] * (S + I.sh(p[3]) * np.eye(3) + 1j * I.cross(a)); ME = math.exp(p[7] + p[8]) * M[0] * (c * S + s * I.circ(a * np.array([sp_, 1, 1])))
        xd = math.exp(p[9]); C = {f: n * I.VP * x * x * np.linalg.inv(m_) for f, n, x, m_ in (("u", 2., xu_, MU), ("d", 1., xd, MD), ("e", 1., xd, ME))}
        x3 = dict(u=xu_, d=xd, e=xd); return (*I.light(C["u"], C["d"], C["e"], x3), {}, x3)
    return model
def fit(model, starts):
    I.model = model; out = []
    for z0 in starts:
        def res(z):
            try:
                r = I.residuals(z, xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
            except Exception: return np.full(13, 1e3)
        b = least_squares(res, z0, x_scale=XS, diff_step=1e-5, max_nfev=300); out.append((2 * b.cost, b.x))
    return min(out, key=lambda t: t[0])
if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    starts = [p0] + [p0 + rng.normal(0, .05, 10) * XS * 10 for _ in range(3)]
    O = {}
    c_h, z_h = fit(orig_model, starts); O["hermitian_tree"] = c_h; print("Hermitian baseline (tree):", round(c_h, 3), flush=True)
    # control: the structured S with angles that make it equivalent to a permuted diagonal (alpha = gamma = 0): should reproduce a fit
    O["draws"] = []
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    for k in range(n):
        ang = (rng.uniform(0, math.pi / 2), rng.uniform(0, 2 * math.pi), rng.uniform(0, math.pi / 2), rng.uniform(0, 2 * math.pi))
        c, z = fit(make_model(ang), starts); O["draws"].append(dict(angles=list(ang), chi2=c)); print("draw", k, np.round(ang, 2), "chi2", round(c, 2), flush=True)
        json.dump(O, open("nonherm_%s.json" % (sys.argv[1] if len(sys.argv) > 1 else "0"), "w"), indent=1)
    # free-angle best fit (14 parameters for 13 observables: overfitting, reported only as a lower bound)
    I.model = None
