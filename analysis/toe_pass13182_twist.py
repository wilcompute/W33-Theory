"""Pass 13182 C: why three SU(3) first?  Let one hidden direction be a small circle.  Walks that wind round it pick up a turn h of E6.  Energy of h from winding walks (Hosotani):
   V(h) = sum_k k^-5 [ -3 Re tr78(h^k) + s_A a Re tr78(h^k) + s_F b Re tr27(h^k) ] , up to a common positive factor.
 -3: force carriers (five dimensions).  a: matter in the 78, b: matter in the 27, counted in real states; +: fermions that return unchanged, -: bosons, or fermions that return with a minus (then an extra (-1)^k).
 h is searched over the whole maximal torus (six angles).  unbroken forces = 6 + number of roots with h = 1.  SU(3)^3 (24) is the order three turn with tr27 = 0, tr78 = -3."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize
def weights():                                                            # 27 = (3,3b,1)+(1,3,3b)+(3b,1,3): weights in R^9 (three blocks of sum zero)
    f = np.eye(3) - 1 / 3; z = np.zeros(3); W = [np.r_[f[i], -f[j], z] for i in range(3) for j in range(3)] + [np.r_[z, f[i], -f[j]] for i in range(3) for j in range(3)] + [np.r_[-f[j], z, f[i]] for i in range(3) for j in range(3)]; B = np.linalg.svd(np.array(W))[2][:6]; W27 = np.array(W) @ B.T
    R = [np.r_[tuple((f[i] - f[j]) if c == k else z for c in range(3))] for k in range(3) for i in range(3) for j in range(3) if i != j] + [s * np.r_[f[i], f[j], f[k]] for i in range(3) for j in range(3) for k in range(3) for s in (1, -1)]; return W27, np.array(R) @ B.T
W27, ROOT = weights(); KK = np.arange(1, 13)
def V(t, cA, cF, sA, sF, p=5):                                                 # cA, cF: coefficient; sA,sF = -1 for the sign (-1)^k
    a, f = ROOT @ t, W27 @ t; e = 0; g = np.zeros(6)
    for k in KK:
        u = k ** -float(p) * (2 - p + cA * (sA ** k)); v = k ** -float(p) * cF * sF ** k; e += u * (6 + np.cos(k * a).sum()) + v * np.cos(k * f).sum(); g -= k * (u * np.sin(k * a) @ ROOT + v * np.sin(k * f) @ W27)
    return e, g
def low(c, n=60, seed=0):
    r = np.random.default_rng(seed); R = [minimize(V, r.uniform(-9, 9, 6), args=c, jac=True, method="BFGS", options=dict(gtol=1e-8)) for _ in range(n)]; o = min(R, key=lambda z: z.fun); t = o.x; m = int(6 + (abs(np.exp(1j * ROOT @ t) - 1) < 1e-4).sum()); hit = int(sum(z.fun < o.fun + 1e-7 for z in R)); return dict(energy=float(o.fun), forces=m, tr27=float(abs(np.exp(1j * W27 @ t).sum())), tr78=float(6 + np.cos(ROOT @ t).sum()), hits=hit)
def job(a): return dict(adj=a[0], fund=a[1], sA=a[2], sF=a[3], dim=a[4], **low(a[:5], a[5]))
if __name__ == "__main__":
    J = [(float(a), float(b), 1, s, 5, 30) for a in (0, 2, 4, 8, 16) for b in (0, 4, 12, 24, 48) for s in (1, -1)] + [(a, 0., 1, 1, 5, 12) for a in (2.9, 3.1, 3.5)] + [(x * (p - 2), 0., 1, 1, p, 12) for p in (4, 6, 10) for x in (.95, 1.1, 4 / 3)] + [(a, b, 1, 1, 5, 20) for a in (4., 8., 16.) for b in (.5, 1., 2., 6., 8., 16., 20.)] + [(4., 0., -1, 1, 5, 12)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(job, J))
    for r in R[50:]: print(r["dim"], round(r["adj"], 2), r["fund"], r["sA"], "->", r["forces"], round(r["tr27"], 3), r["hits"])
    c = np.random.default_rng(0).uniform(-9, 9, (400000, 6)); m = min(float((6 + np.cos(c[i:i + 20000] @ ROOT.T).sum(1)).min()) for i in range(0, 400000, 20000)); o = dict(scan=R, smallest_tr78_random=m, smallest_tr78_search=min(float(6 + minimize(lambda t: np.cos(ROOT @ t).sum(), np.random.default_rng(k).uniform(-9, 9, 6), method="BFGS").fun) for k in range(40))); print({k: v for k, v in o.items() if k != "scan"}); json.dump(o, open("../data/toe_pass13182_twist.json", "w"), indent=1)
