"""Pass 13023, part 4.  The null the review asked for (F2), with 1000 random data sets each, same fitter (core) as independent.py.
A: |V_us| within +-10% of sqrt(m_d/m_s) (Gatto-Sartori-Tonin), V_cb and V_ub/(V_us V_cb) log-uniform as before, delta uniform.
B: the three angles at their measured values, delta uniform (the phase alone).
Report the fraction with chi2 below the data's own value and below 5."""
import itertools, json, math, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import independent as I
def fit(T, rng, mr):
    best = 9e9
    for sg in itertools.product((1, -1), (1, -1)):
        for _ in range(15):
            y = np.cbrt(rng.choice([-1, 1], 4) * 10 ** rng.uniform([-5, -4, -3.5, -2], [-1, -.5, 0, .5]))
            try: best = min(best, 2 * least_squares(I.core, y, args=(sg, T, mr), x_scale="jac", max_nfev=100).cost)
            except Exception: pass
    return best
def job(q):
    kind, seed = q; rng = np.random.default_rng(10_000 + seed + (0 if kind == "A" else 500_000))
    mr = (I.INP["u"][0] / I.INP["c"][0], I.INP["c"][0] / I.INP["t"][0], math.log(I.INP["s"][0] / I.INP["d"][0]), math.log(I.INP["b"][0] / I.INP["s"][0]))
    C = I.CKM
    if kind == "data": T = [C["t12"][0], C["t23"][0], C["t13"][0], C["d"][0]]
    elif kind == "A":
        a = math.asin(math.sqrt(I.INP["d"][0] / I.INP["s"][0]) * rng.uniform(.9, 1.1)); b = 10 ** rng.uniform(-2, -1); T = [a, b, math.sin(a) * b * 10 ** rng.uniform(-1, 0), rng.uniform(-math.pi, math.pi)]
    else: T = [C["t12"][0], C["t23"][0], C["t13"][0], rng.uniform(-math.pi, math.pi)]
    return kind, fit(T, rng, mr)
if __name__ == "__main__":
    n = int(sys.argv[1]); jobs = [("data", 0)] + [(k, s) for k in "AB" for s in range(n)]
    with Pool(8) as P: R = P.map(job, jobs, chunksize=4)
    d = R[0][1]; out = dict(data=d)
    for k in "AB":
        v = np.array([b for kk, b in R if kk == k]); out[k] = dict(n=len(v), below_data=int((v <= d).sum()), below5=int((v < 5).sum()), smallest=np.sort(v)[:8].tolist())
        print(k, out[k])
    print("data chi2", d); json.dump(out, open("gst_null.json", "w"), indent=1)
