"""Pass 13183 B: full sets of 27 that run around the circle of 13182, with the order three turn.  27 = (3,3b,1)+(1,3,3b)+(3b,1,3) gets phases 1, w, w^2: only one nine keeps a light copy.
 (1) which energy balance allows n = b/4 such sets; (2) mass that n light nines (3,3b,1) = Q + D need for the three strengths to meet."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import toe_pass13182_twist as T
import toe_pass13182_unify as U
def job(c): return dict(adjoint=c[0] // 4, sets=c[1] // 4, **T.low((float(c[0]), float(c[1]), 1, 1, 5), 20))
if __name__ == "__main__":
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(job, [(a, b) for a in (8, 12, 16, 20) for b in (4, 8, 12)]))
    B = U.B / 2 / np.pi; g = lambda L: U.A - B * (L - np.log(U.MZ)); L = np.log(1.0364388333707358e17); d = np.array([2 / 15 + 4 / 15, 2, 2.]) / 2 / np.pi; o = dict(energy=R, mass={})
    for n in (1, 2, 3, 4): o["mass"][n] = float(np.exp(L - (g(L)[1] - g(L)[0]) / n / (d[1] - d[0])))
    o["meet"] = float(np.exp(L)); o["lepton_nine"] = "(1,3,3b) would lower left but not colour: gap at the meeting point %.1f" % float(g(L)[1] - g(L)[2]); [print(r) for r in R]; print(o["mass"]); json.dump(o, open("../data/toe_pass13183_light.json", "w"), indent=1)
