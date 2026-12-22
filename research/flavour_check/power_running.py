"""Pass 13098: does running above v' rescue m_up ~ S^-2?  Below its own partner each seesaw operator runs, so an eigenvalue 1/M becomes M^-(1-delta).
One loop: |delta| = |gamma|/(16 pi^2) with gamma = 8 g3^2 + (9/2)(g2L^2 + g2R^2)/2 + ... ; we allow twice the size and both signs, separately for up and down."""
import json, math
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import itertools, power_link as L, independent as I
g3, g2 = .6052, .55157; d1 = (8 * g3**2 + 4.5 * g2**2) / (16 * math.pi**2); T, E = L.TRUE, L.E(L.TRUE)
def res(y, n, p, sg): r = L.res(y, n, sg, [*T[:4], T[4] / p, T[5] / p], [*E[:4], E[4] / p, E[5] / p]); return r
def one(q):
    n, du, dd = q; r = np.random.default_rng(5); best = 9e9
    for sg in itertools.product((1, -1), (1, -1)):
        for _ in range(14):
            y = np.cbrt(r.choice([-1, 1], 4) * 10 ** r.uniform([-5, -4, -3.5, -2], [-.3, 0, 0, .5]))
            try: best = min(best, 2 * least_squares(res, y, args=(n * (1 - du), 1 - dd, sg), x_scale="jac", max_nfev=80).cost)
            except Exception: pass
    return n, du, dd, best
if __name__ == "__main__":
    D = 2 * d1; Q = [(n, a, b) for n in (1, 2) for a in (-D, 0, D) for b in (-D, 0, D)]
    with Pool(9) as P: O = P.map(one, Q, chunksize=1)
    print("one-loop delta %.3f, allowed %.3f" % (d1, D)); [print("n = %d  du %+.3f dd %+.3f chi2 %.2f" % o) for o in O]
    json.dump(dict(delta=d1, scan=O), open("power_running.json", "w"), indent=1)
