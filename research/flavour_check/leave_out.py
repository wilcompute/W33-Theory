"""Predict gamma, |V_us|, |V_cb|, |V_ub| one at a time with the independent code (start: best fit)."""
import json, math
import numpy as np
from scipy.optimize import least_squares
import independent as I
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def one(k):
    p0 = np.array(json.load(open("independent_fit.json"))[0][1]["p"]); sp = json.load(open("independent_fit.json"))[0][1]["sp"]; i = 9 + ["t12", "t23", "t13", "d"].index(k); f = lambda p: np.delete(I.residuals(p, .55, sp), i); b = least_squares(f, p0, x_scale=XS, diff_step=1e-5, max_nfev=60); C = np.linalg.pinv(b.jac.T @ b.jac)
    def v(p): V = I.model(p, .55, sp)[3]; return I.gamma(V) if k == "d" else math.sin(I.angles(V)[i - 9])
    h = 1e-3 * XS; g = np.array([(v(b.x + e * h) - v(b.x - e * h)) / (2 * h[j]) for j, e in enumerate(np.eye(10))]); return k, 2 * b.cost, float(v(b.x)), float(math.sqrt(g @ C @ g))
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as P: R = P.map(one, ["t12", "t23", "t13", "d"])
    for r in R: print(r, I.CKM[r[0]] if r[0] != "d" else [math.degrees(x) for x in I.CKM["d"]])
    json.dump(R, open("leave_out.json", "w"), indent=1)
