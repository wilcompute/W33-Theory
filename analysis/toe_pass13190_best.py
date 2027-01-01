"""Pass 13190 H: the best place of the recount in detail (x = .4, M = 1e17 and 2e17): smallest miss against h, two loops, over the free mass mu; heavy quark mass; neutrino step scaled from 13186 (h^2, strength of gravity on the circle)."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
import toe_pass13190_count as C
def one(z):
    M, f = z; h = f * M; iR = M / .207; m = 4 * np.pi / 36 * 2 * np.pi * h ** 2 * 9 / 7 / iR ** 2; b = C.OR.job((.4, (m,), 1))[0]["best"][0]; w = [(float(np.ptp(C.count(b["t"], [.4, -.4, 0.], 8, 4, 1, M, h, u * iR, L))), L, u * iR) for L in (1, 2) for u in np.logspace(-3, -.31, 14)]; p = F.W27 @ np.array(b["t"]) / 2 / np.pi; q = np.sort(abs(p - np.round(p)))[:9]; MP = 2.435e18; s = MP / (MP ** 2 * iR / 2 / np.pi) ** (1 / 3); k = (1.2e16 / h) ** 2 * 3.66023 / s
    g = [x for x in w if x[1] == 2 and x[0] < .5]; return dict(M=M, h=h, cost=m, forces=b["forces"], light=b["light"], miss1=min(x[0] for x in w if x[1] == 1), miss2=min(x[0] for x in w if x[1] == 2), mu=[g[0][2], g[-1][2]] if g else None, Q=float(q[:6].mean() * iR), D=float(q[6:].mean() * iR), gravity_scale=MP / s, one_over_R=iR, neutrino=[v * k for v in (.01167, .04610, .16304)], neutrino_wide=[v * k for v in (.01402, .06707, .26921)])
if __name__ == "__main__":
    with ProcessPoolExecutor(6) as ex: o = list(ex.map(one, [(M, f) for M in (1e17, 2e17) for f in (.05, .08, .11, .14, .17, .2, .24, .28)]))
    for z in o: print({k: (np.round(v, 3).tolist() if k.startswith("neut") else v if not isinstance(v, float) else float("%.3g" % v)) for k, v in z.items()})
    json.dump(o, open("../data/toe_pass13190_best.json", "w"), indent=1)
