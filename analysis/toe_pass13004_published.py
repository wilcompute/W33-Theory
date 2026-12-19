"""Pass 13004, part 2.  All mass inputs at v' = 9e10 GeV from the published running table arXiv:2510.01312 (Table 1, log interpolation between 1e9 and 1e12 GeV) and B-L loops on.  Flux rule, phases from point 1, versions 3 and 12; free sizes, then powers (7,2,4,-2) imposed (version 3).  Predictions with errors.  usage: script.py version"""
import json, math, os, sys
import numpy as np
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12999_triangle as T, toe_pass13001_check as Ck
from toe_pass12995_real import delta
i = int(sys.argv[1]); F = (math.log10(9e10) - 9) / 3; ip = lambda a, b: math.exp(math.log(a) * (1 - F) + math.log(b) * F); Y = dict(u=ip(3.90e-6, 3.37e-6), d=ip(.87e-5, .75e-5), s=ip(1.72e-4, 1.50e-4), c=ip(1.98e-3, 1.71e-3), b=ip(.844e-2, .719e-2), t=ip(.5838, .5138), e=ip(2.8508e-6, 2.7978e-6), m=ip(6.0056e-4, 5.8939e-4), l=ip(1.0201e-2, 1.0012e-2))
H.MR[:] = [Y["c"] / Y["u"], Y["t"] / Y["c"], Y["s"] / Y["d"], Y["b"] / Y["s"]]; H.LEP = (Y["m"] / Y["e"], Y["l"] / Y["m"]); H.GBL = .31; H.L.YT, H.L.YB, H.L.YTAU = Y["t"], Y["b"], Y["l"]; print("ratios mc/mu mt/mc ms/md mb/ms", np.round(H.MR, 2), "leptons", np.round(H.LEP, 2), "yt yb ytau", round(Y["t"], 4), round(Y["b"], 5), round(Y["l"], 5))
l3 = math.log(3); _, a = H.start(i); x = np.array(json.load(open(os.path.join(ROOT, "data", f"toe_pass13003_predict_{i}.json")))["PDG"]["x"]); sg = np.sign(json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.5.json")))["split_c1_flux"]["x"][15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]; out = dict(inputs=dict(H_MR=list(H.MR), LEP=list(H.LEP)))
def ob(p, B=ru): z = B(p); r, V, U, m, o = H.model(z, *a, 0, full=True); t = T.tri(V); q = Ck.nums(H.run(Ck.mats(z, *a, 0), .6, 6e16)); return np.array([t[2], t[1], t[0], abs(delta(U, o)), 1e3 * m.sum(), 1e3 * m[0], q[7], *o[:3], math.degrees(abs(z[15]))])
N = ["gamma", "alpha", "sin2beta", "delta_abs", "sum", "m1", "mbb", "s12sq", "s13sq", "s23sq", "angle"]
def rep(nm, B, p0, dof):
    c = H.solve(lambda p: H.model(B(p), *a, 0), p0); n = len(c.x); C = np.linalg.pinv(c.jac.T @ c.jac); J = np.array([(ob(c.x + h, B) - ob(c.x - h, B)) / 2e-4 for h in 1e-4 * np.eye(n)]); v, e = ob(c.x, B), np.sqrt(np.diag(J.T @ C @ J)); r = H.model(B(c.x), *a, 0); out[nm] = dict(chi2=2 * c.cost, dof=dof, p=float(chi2.sf(2 * c.cost, dof)), pred={k: [float(s), float(t)] for k, s, t in zip(N, v, e)}, pulls=dict(zip(H.NAM, r.tolist())), x=c.x.tolist()); print(i, nm, f"chi2 {2*c.cost:.1f}/{dof} p {out[nm]['p']:.3f}", {k: f"{s:.4g}+-{t:.2g}" for k, s, t in zip(N, v, e)}, "pulls", {k: round(float(w), 1) for k, w in zip(H.NAM, r) if abs(w) > 1}, flush=True); return c
f = rep("flux", ru, x, 8); z = f.x; C = np.linalg.pinv(f.jac.T @ f.jac); G = np.zeros((8, 15))
for k, (p, q) in enumerate(((3, 5), (6, 8), (11, 13), (None, 10), (4, 5), (7, 8), (12, 13), (9, 10))): G[k, q] -= 1; G[k, p if p is not None else q] += 1 if p is not None else 0
e = G @ z / l3; cv = G @ C @ G.T / l3 ** 2; s = np.sqrt(np.diag(cv)); out["exponents"] = dict(value=e.tolist(), err=s.tolist(), cov=cv.tolist()); print("   exponents of 3: point 1", e[:4].round(3), "+-", s[:4].round(3), "| point 2", e[4:].round(3), "+-", s[4:].round(3)); cc = cv[:4, :4] / np.outer(s[:4], s[:4]); print("   correlations", cc.round(2).tolist())
if i == 3:
    for th in (0., .01, .02, .03): d = e[:4] - np.array([7, 2, 4, -2]); t = float(d @ np.linalg.solve(cv[:4, :4] + th ** 2 * np.eye(4), d)); out[f"integer_test_{th}"] = [t, float(chi2.sf(t, 4))]; print(f"   four integers, extra theory error {th}: chi2 {t:.1f}/4 p {chi2.sf(t,4):.1e}")
    B = lambda p: ru(np.r_[p[:3], p[4] + 7 * l3, p[3], p[4], p[6] + 2 * l3, p[5], p[6], p[7], 2 * l3, p[9] + 4 * l3, p[8], p[9], p[10]]); rep("powers", B, np.r_[z[:3], z[4], z[5], z[7], z[8], z[9], z[12], z[13], z[14]], 12)
    # fair chance with the true covariance: random true exponents (same correlated errors are irrelevant), statistic with covariance, 12 bases, 3 pairs
    rg = np.random.default_rng(8); BA = np.log([2, 3, 4, 5, 6, 7, 8, 9, 10, math.e, math.pi, 1 / .225]); n = 40000; sc = e * l3; L = sc * np.exp(rg.normal(size=(n, 8)) * .35); best = np.full(n, 1e9)
    for sel in (np.eye(8)[:4], np.eye(8)[4:], np.eye(8)[:4] - np.eye(8)[4:]):
        W = np.linalg.inv(sel @ cv @ sel.T * l3 ** 2 + (.02 * l3) ** 2 * np.eye(4)); d = L @ sel.T
        for b in BA: v = d - np.round(d / b) * b; best = np.minimum(best, np.einsum("ij,jk,ik->i", v, W, v))
    ob_ = out["integer_test_0.02"][0]; out["chance_covariance"] = float(np.mean(best <= ob_)); print("   chance with covariance and 2% theory error, 12 bases, 3 pairs, one version:", out["chance_covariance"])
json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13004_published_{i}.json"), "w"), indent=1)
