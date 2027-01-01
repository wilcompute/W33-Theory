"""Pass 13186 E: heavy quark mass from the shift of the turn and the number of full sets.  for each number of sets: ratios l = cubic/force at which the three strengths meet best, and how finely l must be set (range of l with miss below .5, the size of usual corrections)."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
import toe_pass13186_shift as S
Z = .7499695  # ratio at which the push vanishes (computed below as ratio_without_push)
def one(N):
    d = np.logspace(-6, -1.6, 300); L = np.unique(np.r_[np.linspace(.501, 3, 250), np.linspace(3.05, 8, 100), Z - d, Z + d]); w = [S.world(N, 4 * (N + 2), 1, l) for l in L]; miss = np.array([np.ptp(x["inverse"]) for x in w]); i = int(miss.argmin())
    win = []; on = False  # separate windows, not only the smallest and the largest ratio
    for k, good in enumerate(miss < .5):
        if good and not on: win.append([float(L[k]), float(L[k]), w[k]["Q_GeV"], w[k]["Q_GeV"]])
        if good: win[-1][1] = float(L[k]); win[-1][2] = min(win[-1][2], w[k]["Q_GeV"]); win[-1][3] = max(win[-1][3], w[k]["Q_GeV"])
        on = good
    return dict(curve=[[float(l), float(y), x["Q_GeV"]] for l, y, x in zip(L, miss, w)], sets=N, best_ratio=float(L[i]), miss=float(miss[i]), Q_GeV=w[i]["Q_GeV"], D_GeV=w[i]["D_GeV"], inverse=w[i]["inverse"], windows=win)
if __name__ == "__main__":
    z = lambda l: np.mean(S.phases(12, 8, 1, 1e-3, l)[0]); from scipy.optimize import brentq
    o = dict(ratio_without_push=float(brentq(z, .6, 1.))); J = [(4. * (N + k), 4. * N, 1, .0046, l, 30) for N, k, l in ((2, 1, .9), (3, 1, .9), (4, 1, .9), (4, 2, .9), (4, 2, .62), (5, 2, 3.))]
    with ProcessPoolExecutor(6) as ex: a = ex.map(one, range(1, 9)); b = ex.map(F.job, J); o["sets"] = list(a); o["full"] = list(b)
    [print({k: (float("%.3g" % v) if isinstance(v, float) else v) for k, v in x.items() if k != "curve"}) for x in o["sets"]]; [print({k: v for k, v in x.items() if k not in ("energy",)}) for x in o["full"]]; print(o["ratio_without_push"]); json.dump(o, open("../data/toe_pass13186_solve.json", "w"), indent=1)
