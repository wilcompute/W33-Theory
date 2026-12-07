r"""Pass 12797 (1): is the kappa-dependence of g^2(q) genuine vacuum polarisation, or contact dipole noise?
Virtual pairs sitting on single links carry one unit of link flux whose transverse projection is k-independent: S_T(k) = |k|/(2 g^2) + s0
(model B: coupling unchanged, white-noise offset).  Genuine polarisation of a gapped medium rescales the photon: S_T = eps |k|/(2 g0^2) with eps
constant for k << gap (model A), or with a k-dependent eps(k) = 1 + chi k^2/(k^2 + m^2)-type running (model C, not fitted here).
Fits weighted least squares to S_T(q) = |k|/(2 g2(q)) from the matter runs.  usage: py -3 analysis/explore_pass12797_vacpol.py [glob]"""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
pat = sys.argv[1] if len(sys.argv) > 1 else "explore_pass12796_matter_*_L*_nw*.json"
out = []
for p in sorted(glob.glob(os.path.join(ROOT, "data", pat))):
    r = json.load(open(p)); Lx = r["L"]; nq = len(r["g2_by_q"]); q = 2 * np.pi * np.arange(1, nq + 1) / Lx; k = 2 * np.sin(q / 2)
    g2 = np.array(r["g2_by_q"]); ge = np.array(r["g2_err"]); ST = k / (2 * g2); se = ST * ge / g2; w = 1 / se ** 2
    # model A: ST = a k  (a = 1/(2 g2_eff))
    a = (w * k * ST).sum() / (w * k * k).sum(); chiA = float((w * (ST - a * k) ** 2).sum())
    # model B: ST = a k + s0
    X = np.vstack([k, np.ones_like(k)]).T; Wm = np.diag(w); cov = np.linalg.inv(X.T @ Wm @ X); ab = cov @ X.T @ Wm @ ST
    chiB = float((w * (ST - X @ ab) ** 2).sum())
    out.append(dict(file=os.path.basename(p), L=Lx, M=r["M"], kappa=r["kappa"], n2=r["n2_per_site"], g2_A=float(1 / (2 * a)), chi2_A=chiA, dof_A=nq - 1,
                    g2_B=float(1 / (2 * ab[0])), g2_B_err=float(np.sqrt(cov[0, 0]) / (2 * ab[0] ** 2)), s0=float(ab[1]), s0_err=float(np.sqrt(cov[1, 1])), chi2_B=chiB, dof_B=nq - 2))
for o in out:
    print("L%d M%.0f k%.1f n2 %.3f | A: g2 %.3f chi2 %.2f/%d | B: g2 %.3f+-%.3f s0 %.3f+-%.3f chi2 %.2f/%d" % (o["L"], o["M"], o["kappa"], o["n2"], o["g2_A"], o["chi2_A"], o["dof_A"], o["g2_B"], o["g2_B_err"], o["s0"], o["s0_err"], o["chi2_B"], o["dof_B"]))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12797_vacpol.json"), "w"), indent=1)
