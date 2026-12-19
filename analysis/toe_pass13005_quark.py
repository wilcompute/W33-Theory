"""Pass 13005, part 1.  The quark flux rule alone: masses and |Vus|, |Vcb|, |Vub| only -> predicted CP phase (gamma, alpha, sin2beta), for every usable sign choice and three rules (90 deg, democratic 2/3, flux).  9 settings, 9 inputs; all CP information left out.   usage: script.py version"""
import json, math, sys
from toe_pass13005_common import *
import toe_pass12999_triangle as T
from toe_pass13003_democratic import rule
from scipy.optimize import least_squares
i = int(sys.argv[1]); x, a = H.start(i); sg = np.sign(x[15]); q = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8]); rows = [H.NAM.index(n) for n in ("Vus", "Vcb", "Vub", "mc/mu", "mt/mc", "mt", "ms/md", "mb/ms", "mb")]; out = {}
for nm, k in (("ninety", 0.), ("democratic", 2 / 3), ("flux", 1.)):
    def full(p): z = x.copy(); z[q] = p; z[15] = sg * rule(z, k); return z
    def f(p):
        try: r = H.model(full(p), *a, 1)[rows]; return r if np.all(np.isfinite(r)) else np.full(9, 1e3)
        except (np.linalg.LinAlgError, ValueError): return np.full(9, 1e3)
    b = least_squares(f, x[q], x_scale="jac", max_nfev=80, diff_step=1e-5); b = least_squares(f, b.x, x_scale="jac", max_nfev=40, diff_step=1e-4); ob = lambda p: (lambda s: np.array([s[2], s[1], s[0]]))(T.tri(H.model(full(p), *a, 1, full=True)[1])); C = np.linalg.pinv(b.jac.T @ b.jac); J = np.array([(ob(b.x + h) - ob(b.x - h)) / 2e-4 for h in 1e-4 * np.eye(9)]); e = np.sqrt(np.diag(J.T @ C @ J)); v = ob(b.x); out[nm] = dict(chi2=2 * b.cost, gamma=[v[0], e[0]], alpha=[v[1], e[1]], sin2b=[v[2], e[2]]); print(i, nm, f"chi2 {2*b.cost:.2f} gamma {v[0]:.1f}+-{e[0]:.1f} alpha {v[1]:.1f}+-{e[1]:.1f} sin2b {v[2]:.3f}+-{e[2]:.3f}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13005_quark_{i}.json"), "w"), indent=1, default=float)
