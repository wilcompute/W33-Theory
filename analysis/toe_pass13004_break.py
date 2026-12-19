"""Pass 13004, part 1.  Attempts to break the powers of 3 (version 3, flux rule, phases from point 1).  Each variation: refit with free sizes -> exponents of 3 at point 1 / point 3 and at point 2 / point 3; then chi2 with (7, 2, 4, -2) imposed.
 Corrections that were missing: (A) lepton mass ratios running at v' (QED): m_mu/m_e 211.1, m_tau/m_mu 17.0 instead of pole values; (B) B-L gauge loops, g^2 = .31: the operators Q H_L H_R Q^c run by -6 q_H^2 g^2 more than x^2/M (derived in Landau gauge; +6 q^2 g^2 for L L H H).
 Variations of inputs: y_t, m_t/m_c, m_c/m_u, m_s/m_d, m_b/m_s, x, alpha input.   usage: script.py worker"""
import json, math, os, sys
import numpy as np
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass13000_audit as Au, toe_pass12999_triangle as T
l3 = math.log(3); w = int(sys.argv[1]); _, a = H.start(3); x = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass13003_predict_3.json")))["PDG"]["x"]); sg = np.sign(json.load(open(os.path.join(ROOT, "data", "toe_pass13001_threshold_3_0.5.json")))["split_c1_flux"]["x"][15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]; I0 = (7, 2, 4, -2)
B = lambda p: ru(np.r_[p[:3], p[4] + I0[0] * l3, p[3], p[4], p[6] + I0[1] * l3, p[5], p[6], p[7], -I0[3] * l3, p[9] + I0[2] * l3, p[8], p[9], p[10]]); P0 = np.r_[x[:3], x[4], x[5], x[7], x[8], x[9], x[12], x[13], x[14]]; N = H.NAM; BASE = (211.1, 17.0)
VAR = {"old inputs": {}, "A lepton running": dict(LEP=BASE), "A+B (new standard)": dict(LEP=BASE, GBL=.31), "new, g_BL^2 doubled": dict(LEP=BASE, GBL=.62), "new, x = .5": dict(LEP=BASE, GBL=.31, x0=.5), "new, x = .75": dict(LEP=BASE, GBL=.31, x0=.75), "new, y_t .535": dict(LEP=BASE, GBL=.31, YT=.535), "new, m_t/m_c +5%": dict(LEP=BASE, GBL=.31, sh={"mt/mc": 1.}), "new, m_c/m_u +5%": dict(LEP=BASE, GBL=.31, sh={"mc/mu": 1.}), "new, m_b/m_s -2%": dict(LEP=BASE, GBL=.31, sh={"mb/ms": -1.}), "new, m_s/m_d +2%": dict(LEP=BASE, GBL=.31, sh={"ms/md": 1.}), "new, no alpha": dict(LEP=BASE, GBL=.31, drop="alpha"), "new, scale 2e16": dict(LEP=BASE, GBL=.31, lam=2e16)}
out = {}
for k, (nm, v) in enumerate(VAR.items()):
    if k % 7 != w: continue
    H.LEP = v.get("LEP", (207., 16.8)); H.GBL = v.get("GBL", 0.); H.L.YT = v.get("YT", .49); s0 = np.zeros(23)
    for q, e in v.get("sh", {}).items(): s0[N.index(q)] = e
    m = np.ones(23);
    if "drop" in v: m[N.index(v["drop"])] = 0
    g = lambda z: (H.model(z, *a, 0, v.get("x0", .6), v.get("lam", 6e16)) - s0) * m; f = H.solve(lambda p: g(ru(p)), x); z = f.x; c = H.solve(lambda p: g(B(p)), P0)
    C = np.linalg.pinv(f.jac.T @ f.jac); e1 = np.array([z[3] - z[5], z[6] - z[8], z[11] - z[13], -z[10]]) / l3; e2 = np.array([z[4] - z[5], z[7] - z[8], z[12] - z[13], z[9] - z[10]]) / l3; G = np.zeros((4, 15)); G[0, [3, 5]] = 1, -1; G[1, [6, 8]] = 1, -1; G[2, [11, 13]] = 1, -1; G[3, 10] = -1; er = np.sqrt(np.diag(G @ C @ G.T)) / l3; cov = G @ C @ G.T / l3 ** 2; dv = e1 - np.array(I0); t2 = float(dv @ np.linalg.solve(cov, dv)); dof = 12 - ("drop" in v)
    out[nm] = dict(free=2 * f.cost, imposed=2 * c.cost, dof=dof, p=float(chi2.sf(2 * c.cost, dof)), exp1=e1.tolist(), err=er.tolist(), exp2=e2.tolist(), test4=t2, p4=float(chi2.sf(t2, 4)), x_free=z.tolist(), x_imposed=c.x.tolist(), cov=cov.tolist()); print(f"{nm:24s} free {2*f.cost:5.1f}/8 imposed {2*c.cost:5.1f}/{dof} p {out[nm]['p']:.2f} | pt1/pt3", np.round(e1, 3), "+-", np.round(er, 3), "| pt2/pt3", np.round(e2, 3), "| four integers: chi2 %.1f/4 p %.2f" % (t2, out[nm]["p4"]), flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13004_break_{w}.json"), "w"), indent=1)
