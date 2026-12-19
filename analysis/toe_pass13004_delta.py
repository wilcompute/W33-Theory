"""Pass 13004, part 3.  Is there a branch with delta near 180 deg?  All sign choices of quarks (10), charged leptons (4), neutrino sizes (4), phase centers (3), both lepton orientations; tree-level neutrino matrix on the exact quark points; every distinct local minimum kept.   usage: script.py worker nworkers"""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_neutrino as Nu, toe_pass13000_audit as Au
from toe_pass13000_reopen import center, rays, I
from toe_pass12994_leptons import sizes
from toe_pass12995_real import delta
from inverse import mixing
import toe_pass12994_leptons as Lp
w, nw = int(sys.argv[1]), int(sys.argv[2]); Lp.re = np.array([16.99 * 210.66, 16.99, 1.]); MQ = np.array([[507.5 * 298.5, 298.5, 1.], [19.92 * 48.33, 48.33, 1.]])
# targets shifted by the running of Pass 13001 (tree = low-energy + shift)
T = np.array([.3039 + .0053, .0224 + .0008, .480 + .003, .02964 + .00035]); E = Nu.E7; b = least_squares(lambda p: Au.ck(mixing(*p[:3], delta=p[3])), [.225, .0446, .00426, 1.15], x_scale=[.001, .001, .0001, .05]); V = mixing(*b.x[:3], delta=b.x[3]); G = np.linspace(-5, 5, 21); out = []
def safe(h):
    def g(p):
        if np.max(np.abs(p)) > 12: return np.full(4, 1e3)
        try: r = h(p); return r if np.all(np.isfinite(r)) else np.full(4, 1e3)
        except np.linalg.LinAlgError: return np.full(4, 1e3)
    return g
done = []
jobs = [(i, j, kd) for i in range(16) for j in range(3) for kd in "AG"]
for n, (i, j, kd) in enumerate(jobs):
    if n % nw != w: continue
    R = rays(V, I.PAIRS[i], MQ)
    done.append([i, j, kd, R is not None])
    if R is None: continue
    W = center(R[0], j)
    for s in itertools.product((1, -1), (1, -1), (1,)):
        c = sizes(W, np.array(s))
        if c is None: continue
        e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Ue = U0[:, np.argsort(-abs(e))]
        for t in itertools.product((1, -1), repeat=2):
            nn = lambda p: np.array([1, t[0] * np.exp(p[0]), t[1] * np.exp(p[1])]); f = safe(lambda p: (Nu.numbers(*Nu.lep(kd, Ue, W, nn(p)), 0)[0] - T) / E); seen = []
            for _, x, y in sorted((float(np.sum(f((x, y)) ** 2)), x, y) for x in G for y in G)[:14]:
                r = least_squares(f, (x, y), max_nfev=50)
                if 2 * r.cost > 400 or any(np.hypot(*(r.x - q)) < .05 for q in seen): continue
                seen.append(r.x); o, U, m = Nu.numbers(*Nu.lep(kd, Ue, W, nn(r.x)), 0); out.append([2 * r.cost, delta(U, o) % 360, i, j + 1, kd, list(s), list(t), r.x.tolist(), o.tolist()])
out.sort(key=lambda q: q[0]); json.dump(dict(done=done, minima=out), open(os.path.join(ROOT, "data", f"toe_pass13004_delta_{w}.json"), "w"), default=float)
