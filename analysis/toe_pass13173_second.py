"""Pass 13173 C: the second split.  After 4+1 the law is SU(3)^3 with three 27s.  Heights: three numbers (sum 0) in each SU(3), total sum of squares 1.
 masses: matter (3,3*,1)+cyclic: |x_i - y_j| etc., n copies; carriers |x_i-x_j|.  Which heights cost least?  sizes, copies, many starts."""
import json
from itertools import combinations
import numpy as np
from scipy.optimize import minimize
k = np.linspace(0, 1, 801); mm = np.linspace(0, 4, 2001); tab = np.array([np.trapezoid(k ** 2 * (np.sqrt(k ** 2 + m * m) - k), k) for m in mm]); f = lambda m: np.interp(np.abs(m), mm, tab)
def nrm(z): z = np.asarray(z, float).reshape(3, 3); z = z - z.mean(1, keepdims=True); return z / np.sqrt((z ** 2).sum())
def en(z, s, n, g): x = z * s; m = sum(f(x[a][:, None] - x[b][None]).sum() for a, b in ((0, 1), (1, 2), (2, 0))); c = sum(f(x[a][i] - x[a][j]) for a in range(3) for i, j in combinations(range(3), 2)); return -2 * n * m + 3 * g * c
def kind(v): v = np.sort(v); d = np.diff(v); return "3" if d.max() < .03 else "2+1" if d.min() < .03 else "1+1+1"
if __name__ == "__main__":
    r = np.random.default_rng(0); out = []
    for g in (0, 1):
        for n in (1, 3):
            for s in (.3, 1.):
                best = min((minimize(lambda z: 1e3 * en(nrm(z), s, n, g), r.normal(size=9), method="Powell", options=dict(maxiter=60)) for _ in range(16)), key=lambda q: q.fun); z = nrm(best.x); out.append(dict(carriers=g, copies=n, size=s, energy=float(best.fun), kinds=sorted(kind(v) for v in z), heights=np.round(np.sort(z, 1), 3).tolist())); print(out[-1])
    json.dump(out, open("../data/toe_pass13173_second.json", "w"), indent=1)
