"""Pass 13174 A: the weight of the carriers.  Heights can be PHASES collected once around a small closed direction (links of a grid collect phases).  Then matter and carriers feel the same
 heights with no free weight: only the numbers of states count (carriers 3, matter per 27: q = 2 or 4 spin states).  Energy (one closed direction + 3+1): sum_k k^-5 [ -3 sum_roots cos(k r.h) + q n sum_27 cos(k (w.h + b)) ]
 b=0: matter comes back unchanged, b=pi: with a minus sign.  Which law is left at the lowest point?   (heights = 3 angles per SU(3), sum 0 mod 2 pi)"""
import json
from itertools import combinations
import numpy as np
from scipy.optimize import minimize
K = np.arange(1, 13)
def en(z, n, q, b, g=3.):
    x = z.reshape(3, 3); x = x - x.mean(1, keepdims=True); c = lambda d: (np.cos(np.multiply.outer(K, d)).reshape(len(K), -1).sum(1) / K ** 5.).sum(); car = sum(2 * c(np.array([x[a][i] - x[a][j] for i, j in combinations(range(3), 2)])) for a in range(3)); mat = sum(c(x[a][:, None] - x[e][None] + b) for a, e in ((0, 1), (1, 2), (2, 0)))
    return -g * car + q * n * mat
def left(z):
    x = z.reshape(3, 3); out = []
    for v in x:
        d = [abs(np.angle(np.exp(1j * (v[i] - v[j])))) < .03 for i, j in combinations(range(3), 2)]; out.append({3: "3", 1: "2+1", 0: "1+1+1"}.get(sum(d), "?"))
    return sorted(out)
if __name__ == "__main__":
    r = np.random.default_rng(0); out = []
    for b, nm in ((0., "same"), (np.pi, "minus")):
        for q in (2, 4):
            for n in (1, 2, 3):
                S = [minimize(en, r.uniform(-np.pi, np.pi, 9), args=(n, q, b), method="BFGS") for _ in range(24)]; m = min(s.fun for s in S); w = [s for s in S if s.fun < m + 1e-5]; x = w[0].x.reshape(3, 3); x = x - x.mean(1, keepdims=True); out.append(dict(matter_returns=nm, spin_states=q, copies=n, energy=float(m), no_heights=float(en(np.zeros(9), n, q, b)), left=left(w[0].x), all_minima=sorted({"/".join(left(s.x)) for s in w}), angles_over_pi=np.round(np.sort(np.angle(np.exp(1j * x)) / np.pi, 1), 3).tolist())); print(out[-1])
    json.dump(out, open("../data/toe_pass13174_wilson.json", "w"), indent=1)
