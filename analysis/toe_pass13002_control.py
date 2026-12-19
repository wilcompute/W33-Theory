"""Pass 13002, part 2.  Control for the Pass 13001 fit (flux rule, neutrino running, center 2): replace the four neutrino numbers by random ones near the data (box of Pass 12995: s12^2 .15-.5, s13^2 .005-.05, s23^2 .3-.7, ratio .015-.06), keep all quark data, refit 14 settings with every sign choice, versions 12 and 3, best of the two.  How often is chi2 <= the real value (11.1)?   usage: script.py worker nworkers nsamples"""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12995_real as Re, toe_pass12997_loops as L
from toe_pass13000_reopen import center
w, nw, ns = map(int, sys.argv[1:4]); rg = np.random.default_rng(13002); D = rg.uniform([.15, .005, .3, .015], [.5, .05, .7, .06], (ns, 4)); res = []
base = {}
for i in (12, 3): d = json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.6.json")))["split_c2_flux"]; base[i] = (np.array(d["x"]), H.start(i)[1])
def fit(i, T):
    x, a = base[i]; W = center(L.points(x, x[15]), 1); best = 1e9; keep = Re.scan(W, T, H.L.E7, keep=2)
    for q in keep:
        n = np.array(q[9:12]) / q[9]; ls = np.sign(np.array(q[12:15])); z = x.copy(); z[9:11] = np.log(abs(n[1:])); z[11:14] = x[13] + np.log(abs(np.array(q[12:15])) / abs(q[14])); aa = (a[0], ls, np.sign(n[1:])); sg = np.sign(x[15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]
        z[14] += 0.; g = lambda v: H.model(ru(v), *aa, 1)
        try:
            m = H.model(ru(z[:15]), *aa, 1, full=True)[3]; z[14] += math.log(math.sqrt((m[2] ** 2 - m[0] ** 2) / 2.514e-3)); s = lambda v: np.nan_to_num(g(v), nan=1e3, posinf=1e3, neginf=-1e3); b = least_squares(s, z[:15], x_scale="jac", max_nfev=25, diff_step=1e-4); best = min(best, 2 * b.cost)
        except (np.linalg.LinAlgError, ValueError): pass
    return best
L.T7 = H.L.T7
real = L.T7.copy()
if w == 0: c = {i: fit(i, real) for i in (12, 3)}; print("pipeline on the real data:", c, flush=True); res.append(["real", c[12], c[3]])
for k in range(w, ns, nw):
    H.L.T7 = D[k]; c = [fit(i, D[k]) for i in (12, 3)]; res.append([D[k].tolist(), *c]); print(k, D[k].round(3), np.round(c, 1), flush=True); json.dump(res, open(os.path.join(ROOT, "data", f"toe_pass13002_control_{w}.json"), "w"))
