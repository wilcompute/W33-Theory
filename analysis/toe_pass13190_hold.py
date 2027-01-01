"""Pass 13190 G: what would hold the family turn at 2/5?  all eight angles free.  add particles on the circle that carry only the family label: net number c3 of triplets, c6 of sextets (spin 1/2 positive), c8 of family carriers type.  where is the lowest state?  wanted: labels (x, -x, 0) with x between .39 and .42."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13190_settle as Q
W = {1: np.eye(3), 2: np.array([np.eye(3)[i] + np.eye(3)[j] for i in range(3) for j in range(i, 3)])}; k = F.KK
def job(z):
    q, c8, c3, c6 = z; r = np.random.default_rng(2); best = None
    def f(y):
        X = np.array([y[6], y[7], -y[6] - y[7]]); v, g, gx = Q.V0(y[:6], X, q); u, h = Q.Vf(X, c8); v += u; gx = gx + h
        for c, w in ((c3, W[1]), (c6, W[2])):
            if c: p = w @ X; v += F.K * c * 2 * (np.cos(2 * np.pi * np.outer(k, p)) / k[:, None] ** 5.).sum(); gx = gx - F.K * c * 4 * np.pi * (np.sin(2 * np.pi * np.outer(k, p)) / k[:, None] ** 4.).sum(0) @ w
        return v, np.r_[g, gx[0] - gx[2], gx[1] - gx[2]]
    for s in range(24):
        o = minimize(f, np.r_[r.uniform(-9, 9, 6), r.uniform(-.5, .5, 2)], jac=True, method="BFGS"); best = o if best is None or o.fun < best.fun else best
    y = best.x; X = np.array([y[6], y[7], -y[6] - y[7]]); X = X - np.round(X); p = (F.W27 @ y[:6] / 2 / np.pi)[:, None] + X; a = np.sort(abs(X)); return dict(matter=q, family=c8, triplets=c3, sextets=c6, energy=float(best.fun), labels=X.tolist(), turn=int(6 + (abs(np.exp(1j * F.ROOT @ y[:6]) - 1) < .03).sum()), light=sorted((abs(p - np.round(p)) < .012).sum(0).tolist()), wanted=bool(a[0] < .012 and .385 < a[1] < .425 and .385 < a[2] < .425))
if __name__ == "__main__":
    y = np.random.default_rng(1).normal(size=8); J = [(14, 8, c3, c6) for c3 in (-24, -12, -4, 4, 12, 24, 48, 96) for c6 in (-12, 0, 12, 24)]
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(job, J))
    for z in O: print(z["triplets"], z["sextets"], np.round(z["labels"], 3), z["turn"], z["light"], z["wanted"])
    json.dump(O, open("../data/toe_pass13190_hold.json", "w"), indent=1)
