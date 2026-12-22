"""Pass 13092: the shape invariant I_S = S1 S3 / S2^2 of the partner matrix (at 3e16 GeV) against the assumed up coupling x_U.
A level-3 theta null of a swap-symmetric genus-two torus near its product locus has singular values (1, A eps, B eps^2) with
I_S = |f(tau)|^16/4 (Weber function; Passes 11938-39): 1 at tau = 1+i, 2^(2/3) hexagonal, 4 at tau = i."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import independent as I
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def one(xu):
    b0 = json.load(open("independent_fit.json"))[0][1]; p = np.array(b0["p"]); x = .55
    for q in ([.55] if xu == .55 else np.linspace(.55, xu, 4)[1:]):
        p[0] += 2*math.log(q/x); p[1] += 2*math.log(q/x); p[2] += 2*math.log(q/x); p[7] -= 2*math.log(q/x); x = q
        try: b = least_squares(lambda z: I.residuals(z, q, b0["sp"]), p, x_scale=XS, diff_step=1e-5, max_nfev=12); p = b.x.copy()
        except Exception as e: return dict(xu=xu, err=repr(e)[:60])
    J = np.linalg.pinv(b.jac.T @ b.jac); g = np.zeros(10); g[:3] = 1, -2, 1
    return dict(xu=xu, chi2=2*b.cost, lnI=float(p[0]-2*p[1]+p[2]), err=float(math.sqrt(g@J@g)), step1=float(p[0]-p[1]), step2=float(p[1]-p[2]), S1=math.exp(p[0]), p=p.tolist())
if __name__ == "__main__":
    with Pool(8) as P: R = P.map(one, [float(a) for a in sys.argv[1:]] or [.485, .50, .52, .55, .60, .68, .80, 1.0], chunksize=1)
    try: old = json.load(open("shape_scan.json"))
    except FileNotFoundError: old = []
    new = {r["xu"] for r in R}; R = sorted([r for r in old if r["xu"] not in new] + R, key=lambda r: r["xu"])
    for r in R: print("x_U %.3f " % r["xu"], ("chi2 %.2f  steps %.3f %.3f  ratio %.4f  I_S %.3f +- %.3f" % (r["chi2"], r["step1"], r["step2"], r["step2"]/r["step1"], math.exp(r["lnI"]), r["err"]*math.exp(r["lnI"]))) if "lnI" in r else r)
    json.dump(R, open("shape_scan.json", "w"), indent=1)
