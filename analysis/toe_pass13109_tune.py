"""Pass 13109.  (a) the residue formula with ONE universal constant gives the normalised couplings of every member without integrating the cubic; (b) can the three orbits be placed so that the family directions are orthogonal and the couplings moderate?"""
import json, math, os, sys, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import toe_pass13108_quintic as Q, toe_pass13108_points as P
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data")
def const():
    y = P.residue(Q.COEF); t = sum(c * l[2]**3 for c, l, _ in y); return Q.CONST * abs(Q.EXACT[-1]) / abs(t)
def physical(coef, G, K):
    R = P.residue(coef)
    if len(R) < 3: raise ValueError("orbits")
    L = np.linalg.inv(np.linalg.cholesky(G)); v = np.array([(c * K + 0j)**(1 / 3) * (l @ L.T) for c, l, _ in R]); n = np.linalg.norm(v, axis=1); o = np.argsort(-n); v, n = v[o], n[o]; return n**3, np.array([abs(np.vdot(v[i], v[j])) / n[i] / n[j] for i, j in ((0, 1), (0, 2), (1, 2))])
def tune(q):
    seed, K, limit = q; t = time.time(); r = np.random.default_rng(seed); x0 = r.normal(size=18); best = [9e9, x0]; W = [(0,)]
    def f(x):
        if time.time() - t > limit: raise TimeoutError
        c = x.reshape(3, 6) / np.linalg.norm(x) * math.sqrt(18)
        try: o = Q.compute(4000, 1, 1, 11, coef=c, cen=[], steps=5); k, a = physical(c, np.array(o["gram"]), K); v = np.r_[a, .15 * np.maximum(np.log(k / 2), 0), .15 * np.maximum(np.log(.8 / k), 0)]
        except (np.linalg.LinAlgError, ValueError): return np.full(9, 2.)
        if v @ v < best[0]: best[:] = [v @ v, c.copy()]
        return v
    try: least_squares(f, x0, diff_step=1e-2, max_nfev=30)
    except TimeoutError: pass
    c = best[1].reshape(3, 6); cen = Q.centres(c, n=40000); o = Q.compute(12000, 2, 1, 5, coef=c, cen=cen); k, a = physical(c, np.array(o["gram"]), K); return dict(seed=seed, coef=c.tolist(), cost=best[0], kappa=k.tolist(), cos=a.tolist(), hym=o["hym"])
def ladders():
    """couplings of the 21 members from the formula (replaces the Monte Carlo constant of Pass 13108) and the loop ladders with them"""
    import toe_pass13107_ideas as I
    f = os.path.join(D, "toe_pass13109_tune.json"); j = json.load(open(f)); O = json.load(open(os.path.join(D, "toe_pass13108_scan.json"))); k = np.array([o["kappa"] for o in O]) * np.array(j["ratio"])[:, None]; r = np.random.default_rng(5); L = []
    for a, x in enumerate(k * .55):
        if x.max() > 3: continue
        m = r.uniform(.5, 1.5, (4000, 3, 3)); s = np.sort(np.stack([I.logs(x[b], m[:, b]) for b in range(3)], 1), 1); s = np.where(np.isfinite(s), s, 1e9); d = np.diff(s, axis=1); L.append(dict(k=a, both=float((abs(d / np.array([6.27, 6.30]) - 1) < .2).all(1).mean())))
    j.update(median=np.median(k, 0).tolist(), kappa=k.tolist(), ladders=L); json.dump(j, open(f, "w"), indent=1); print("median kappa/g", np.median(k, 0).round(2), "usable", len(L), "max fraction", max(l["both"] for l in L))
if __name__ == "__main__":
    K = const(); O = json.load(open(os.path.join(D, "toe_pass13108_scan.json"))); A = []
    for o in O: k, a = physical(np.array(o["coef"]), np.array(o["gram"]), K); A.append((k / np.array(o["kappa"])).tolist()); 
    r = np.array([a[0] for a in A]); e = np.array([o["const_err"] for o in O]); print("formula / Monte Carlo:", np.round(r, 3).tolist(), "chi2/n %.2f" % np.mean(((r - 1) / np.hypot(e, .01))**2))
    with Pool(6) as Po: B = Po.map(tune, [(s, K, 170) for s in range(6)], chunksize=1)
    for b in B: print(b["seed"], "cost %.4f" % b["cost"], "kappa/g", np.round(b["kappa"], 2), "cos", np.round(b["cos"], 3))
    json.dump(dict(universal=K, ratio=r.tolist(), err=e.tolist(), tuned=B), open(os.path.join(D, "toe_pass13109_tune.json"), "w"), indent=1)
    ladders()
