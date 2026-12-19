"""Pass 13003, part 7.  Version 3: ln(size at point 1 / size at point 3) / ln 3 = 7, 2, 4, -2.  (a) stability under x, center, angle rule; (b) fair chance: random ratios, best over bases, pairs of points and the two versions; (c) joint fit with only these four imposed; (d) does it survive the changed heavy scale (6e16 -> 2e16, 1.3e17)?"""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12999_triangle as T
out = {}; l3 = math.log(3)
def rat(z): return np.array([[z[3], z[4], z[5]], [z[6], z[7], z[8]], [z[11], z[12], z[13]], [0, z[9], z[10]]])
print("(a) exponents of 3, point 1 / point 3 (u d e nu) | point 2 / point 3")
for f, ks in (("toe_pass13001_threshold_3_0.5", ("split_c2_flux", "split_c1_flux")), ("toe_pass13001_threshold_3_0.6", ("split_c2_free", "split_c2_flux", "split_c1_free")), ("toe_pass13001_threshold_3_0.7", ("split_c2_flux", "split_c1_flux")), ("toe_pass13003_predict_3", ("PDG", "rhorho")), ("toe_pass13001_threshold_12_0.6", ("split_c2_flux",))):
    d = json.load(open(os.path.join(ROOT, "data", f + ".json")))
    for k in ks: q = rat(np.array(d[k]["x"])); v = ((q[:, 0] - q[:, 2]) / l3).round(3).tolist(); w = ((q[:, 1] - q[:, 2]) / l3).round(3).tolist(); out[f"{f}_{k}"] = [v, w]; print("  ", f[10:], k, v, "|", w)
E3 = json.load(open(os.path.join(ROOT, "data", "toe_pass13003_three_3.json")))["exponents"]; E12 = json.load(open(os.path.join(ROOT, "data", "toe_pass13003_three_12.json")))["exponents"]; BASES = [2, 3, 4, 5, 6, 7, 8, 9, 10, math.e, math.pi, 1 / .225]
def stat(L, er, bases, pairs):  # L (4,3) ln sizes
    b = 1e9
    for (p, q) in pairs:
        d = L[..., p] - L[..., q]
        for B in bases: u = d / math.log(B); b = np.minimum(b, (((u - np.round(u)) * math.log(B) / er) ** 2).sum(-1))
    return b
def L_(E): v = np.array(E["value"]).reshape(4, 2) * l3; return np.c_[v, np.zeros(4)]
PA = [(0, 2), (1, 2), (0, 1)]; er = .045; R = [stat(L_(E), er, [3], [(0, 2)]) for E in (E3, E12)]; best = [stat(L_(E), er, BASES, PA) for E in (E3, E12)]; rg = np.random.default_rng(2); n = 200000; sc = np.array([[8, 3.4], [2.2, 2.3], [4.6, 1.3], [2.1, 1.]]); rnd = lambda: np.concatenate([sc * np.exp(rg.normal(size=(n, 4, 2)) * .35), np.zeros((n, 4, 1))], 2)
c1 = stat(rnd(), er, [3], [(0, 2)]); cA = np.minimum(stat(rnd(), er, BASES, PA), stat(rnd(), er, BASES, PA)); c3 = np.minimum(stat(rnd(), er, [3], PA), stat(rnd(), er, [3], PA)); out["chance"] = dict(stat=float(R[0]), single=float(np.mean(c1 <= R[0])), base3_all_pairs_two_versions=float(np.mean(c3 <= R[0])), all_bases_pairs_versions=float(np.mean(cA <= R[0])), best_observed=[float(v) for v in best]); print("(b)", out["chance"])
i = 3; _, a = H.start(3); x = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass13003_predict_3.json")))["PDG"]["x"]); sg = np.sign(json.load(open(os.path.join(ROOT, "data", "toe_pass13001_threshold_3_0.5.json")))["split_c1_flux"]["x"][15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]
B = lambda p: ru(np.r_[p[:3], p[4] + 7 * l3, p[3], p[4], p[6] + 2 * l3, p[5], p[6], p[7], 2 * l3, p[9] + 4 * l3, p[8], p[9], p[10]]); p0 = np.r_[x[:3], x[4], x[5], x[7], x[8], x[9], x[12], x[13], x[14]]
for lam in (6e16, 2e16, 1.3e17):
    g = lambda p: H.model(B(p), *a, 0, .6, lam); c = H.solve(g, p0); f = lambda v: H.model(ru(v), *a, 0, .6, lam); fr = H.solve(f, x); q = rat(fr.x); s = T.tri(H.model(B(c.x), *a, 0, .6, lam, full=True)[1]); out[f"fit_{lam:.1e}"] = dict(chi2=2 * c.cost, dof=12, p=float(chi2.sf(2 * c.cost, 12)), free=2 * fr.cost, exponents=((q[:, 0] - q[:, 2]) / l3).tolist(), abg=list(map(float, s)), x=c.x.tolist(), pulls=dict(zip(H.NAM, g(c.x).tolist()))); print(f"(c,d) scale {lam:.1e}: four ratios imposed chi2 {2*c.cost:.1f}/12 p {chi2.sf(2*c.cost,12):.2f}  free {2*fr.cost:.1f}/8  exponents", np.round(out[f"fit_{lam:.1e}"]["exponents"], 3), "angles", np.round(s, 2), flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13003_point1.json"), "w"), indent=1)
