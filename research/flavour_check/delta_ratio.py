"""Pass 13101: is r = M_D/M_U = 1e-4 an independent small number?  Profile of chi2 in r (x_u, x_d, k, S, mu, a free) and the combination x_d^2 / r.
A wave-function factor delta for the 10 of SO(10) gives x_d = c1 delta, r = c2 delta^2; light masses in the linear regime depend on x_d^2/r only."""
import json
from multiprocessing import Pool
import half_ratio as H
if __name__ == "__main__":
    Q = [("r", r, sp, 0) for sp in (-1, 1) for r in (2e-5, 5e-5, 8e-5, 1e-4, 1.2e-4, 1.5e-4)]
    with Pool(8) as P: O = P.map(H.job, Q, chunksize=1)
    y = {k: H.U.INP[k][0] for k in "tb"}
    for o in O: o["xd2_over_r"] = o["xd"]**2 / o["value"]; print({k: (float("%.4g" % v) if isinstance(v, float) else v) for k, v in o.items() if k in ("value", "sign", "chi2", "xu", "xd", "k", "xd2_over_r")})
    print("(y_b/y_t)^2 = %.3g" % (y["b"] / y["t"])**2); json.dump(O, open("delta_ratio.json", "w"), indent=1, default=float)
