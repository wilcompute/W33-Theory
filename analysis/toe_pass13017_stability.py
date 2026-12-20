"""Pass 13017, part 2.  Other terms the symmetries allow.  Each is added to M_D/(r) = S + mu + i[a]x with a free coefficient e, the quark core (6 observables, errors of arXiv:2510.01312) is refitted.  a^ = unit vector.
 Result: best e, error, largest |e| with chi2 < chi2_min + 4.   Part 'joint': random test with quark mass ratios random as well.   Part 'variants': same for the other seven assignments (which sector is real, heavy or light)."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "research", "flavour_check")); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import independent as I
T = [I.CKM[k][0] for k in ("t12", "t23", "t13", "d")]; MR = (I.INP["u"][0] / I.INP["c"][0], I.INP["c"][0] / I.INP["t"][0], math.log(I.INP["s"][0] / I.INP["d"][0]), math.log(I.INP["b"][0] / I.INP["s"][0]))
def extra(nm, S, a):
    n = np.linalg.norm(a); h = a / n; return {"|a| symmetric": I.circ(a), "a a^T": np.outer(h, h), "[a]x^2": np.outer(h, h) - np.eye(3), "S^2": np.diag(S**2) * 1., "i{S,[a]x}": 1j * (np.diag(S) @ I.cross(a) + I.cross(a) @ np.diag(S)), "[S,[a]x]": np.diag(S) @ I.cross(a) - I.cross(a) @ np.diag(S), "i[Sa]x": 1j * I.cross(S * a), "i[S^2 a]x": 1j * I.cross(S * S * a), "sqrt-type: i[b]x, b along u": 1j * I.cross(np.array([1., 0, 0])), "i[b]x, b along c": 1j * I.cross(np.array([0, 1., 0])), "i[b]x, b along t": 1j * I.cross(np.array([0, 0, 1.]))}[nm]
def resid(y, sg, nm, mr=MR, t=T):
    S = np.array([1., sg[0] * mr[0], sg[1] * mr[0] * mr[1]]); a = I.sh(y[1:4]); M = np.diag(S) + I.sh(y[0]) * np.eye(3) + 1j * I.cross(a) + (y[4] * extra(nm, S, a) if nm else 0); w, U = np.linalg.eigh(M); o = np.argsort(-abs(w)); w, U = abs(w[o]), U[:, o]; an = I.angles(U); dd = (an[3] - t[3] + math.pi) % (2 * math.pi) - math.pi; return np.array([(math.log(w[0] / w[1]) - mr[2]) / .019, (math.log(w[1] / w[2]) - mr[3]) / .016, math.log(an[0] / t[0]) / .0036, math.log(an[1] / t[1]) / .0099, math.log(an[2] / t[2]) / .022, dd / .023])
def base():
    best = None
    for sg in itertools.product((1, -1), (1, -1)):
        for s in range(40):
            rng = np.random.default_rng(s); y = np.cbrt(rng.choice([-1, 1], 4) * 10 ** rng.uniform([-4, -4, -3, -1.5], [-2, -2, -1, 0])); b = least_squares(resid, y, args=(sg, None), x_scale="jac", max_nfev=200)
            if best is None or b.cost < best[0]: best = (b.cost, sg, b.x)
    return best
def scan(nm):
    c0, sg, x = B; f = lambda e, y0: least_squares(lambda y: resid(np.r_[y, e], sg, nm), y0, x_scale="jac", max_nfev=200); lim = {}
    b = least_squares(lambda y: resid(y, sg, nm), np.r_[x, 0.], x_scale=np.r_[np.abs(x) * .05 + 1e-4, .01], max_nfev=400)
    for s in (1, -1):
        y = x; e = s * 1e-8; last = 0.
        while abs(e) < 30:
            q = f(e, y)
            if 2 * q.cost > 2 * b.cost + 4: break
            y, last = q.x, e; e *= 1.15
        lim[s] = last
    return nm, 2 * b.cost, float(b.x[4]), lim[-1], lim[1]
B = None
def init(b): global B; B = b
def joint(seed):
    rng = np.random.default_rng(abs(seed) + 50000); mr = MR; t = T
    if seed >= 0: a, b = 10 ** rng.uniform(-1.3, -.3), 10 ** rng.uniform(-2, -1); t = [a, b, a * b * 10 ** rng.uniform(-1, 0), rng.uniform(-math.pi, math.pi)]; mr = (10 ** rng.uniform(-3.2, -1.7), 10 ** rng.uniform(-3, -1.5), rng.uniform(math.log(6), math.log(60)), rng.uniform(math.log(15), math.log(150)))
    best = 9e9
    for sg in itertools.product((1, -1), (1, -1)):
        for _ in range(12):
            y = np.cbrt(rng.choice([-1, 1], 4) * 10 ** rng.uniform([-5, -4, -3.5, -2], [-1, -.5, 0, .5]))
            try: best = min(best, 2 * least_squares(resid, y, args=(sg, None, mr, t), x_scale="jac", max_nfev=80).cost)
            except Exception: pass
    return seed, best
if __name__ == "__main__":
    p = sys.argv[1]; b = base(); print("base chi2", 2 * b[0], b[1], I.sh(b[2]))
    if p == "terms":
        N = list(extra.__code__.co_consts); N = ["|a| symmetric", "a a^T", "[a]x^2", "S^2", "i{S,[a]x}", "[S,[a]x]", "i[Sa]x", "i[S^2 a]x"]
        with Pool(8, init, (b,)) as P: R = P.map(scan, N)
        for r in R: print(f"{r[0]:16s} chi2 {r[1]:.2f} best {r[2]:+.2e} allowed {r[3]:+.1e} .. {r[4]:+.1e}")
        json.dump(dict(base=[2 * b[0], b[1], I.sh(b[2]).tolist()], terms=R), open(os.path.join(ROOT, "data", "toe_pass13017_terms.json"), "w"), indent=1)
    if p == "joint":
        n = int(sys.argv[2])
        with Pool(8) as P: R = P.map(joint, range(n), chunksize=2)
        v = np.sort([x for _, x in R]); print("random masses and mixing: below 2, 5, 10, 20:", [int((v < c).sum()) for c in (2, 5, 10, 20)], "of", n, "smallest", v[:6].round(1)); json.dump(v.tolist(), open(os.path.join(ROOT, "data", "toe_pass13017_joint.json"), "w"))
