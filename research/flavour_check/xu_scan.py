"""chi2 of the 10-number fit against the fixed up-type coupling x_U at 3e16 GeV (independent program), with and without the top mass of Higgs Parity (f45+, theory +- 0.33, measured 172.60 +- 0.27)."""
import json, math, os
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import independent as I
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def one(xu):
    b0 = json.load(open("independent_fit.json"))[0][1]; p = np.array(b0["p"]); x = .55
    for q in np.linspace(.55, xu, 6)[1:] if xu != .55 else [.55]:
        p = p.copy(); p[0] += 2 * math.log(q / x); p[1] += 2 * math.log(q / x); p[2] += 2 * math.log(q / x); p[7] -= 2 * math.log(q / x); x = q
        try: b = least_squares(lambda z: I.residuals(z, q, b0["sp"]), p, x_scale=XS, diff_step=1e-5, max_nfev=40); p = b.x
        except Exception: return xu, None, None
    _, V, ye, th, x3 = I.residuals(p, xu, b0["sp"], detail=True); return xu, 2 * b.cost, x3["u"]
if __name__ == "__main__":
    MT = json.load(open(os.path.join("..", "..", "data", "toe_pass13010_top.json"))); k = sorted((float(q.split(",")[1]), v) for q, v in MT.items() if q.startswith("45+"))
    with Pool(8) as P: R = P.map(one, [.50, .52, .535, .544, .55, .58, .62, .68, .76, .86, 1.0, 1.2], chunksize=1)
    O = []
    for xu, c, x3 in R:
        if c is None: print(xu, "no fit"); continue
        mt = float(np.interp(x3 / .5138, *zip(*k))); t = ((mt - 172.6) / math.hypot(.33, .27))**2; O.append(dict(xu=xu, chi2=c, x3=x3, Mt=mt, total=c + t)); print(f"x_U {xu}: chi2 {c:.2f} x_U(v') {x3:.3f} M_t {mt:.2f} total {c + t:.2f}")
    json.dump(O, open("xu_scan.json", "w"), indent=1)
