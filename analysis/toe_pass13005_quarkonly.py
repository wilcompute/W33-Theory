"""Pass 13005, part 4.  Quarks only, no neutrino condition: equal down sizes at points 1 and 2 plus an angle rule; 8 settings against 10 independent quark numbers (9 CKM observables, 6 mass inputs; free fit 7.32 for 5).  Every usable sign choice; loops on and off.   usage: script.py version"""
import json, math, sys
from toe_pass13005_common import *
import toe_pass12999_triangle as T
from toe_pass13003_democratic import rule
from scipy.optimize import least_squares
from scipy.stats import chi2
i = int(sys.argv[1]); x, a = H.start(i); sg = np.sign(x[15]); out = {}; N = list(H.NAM); rows = [k for k, n in enumerate(N) if n not in ("s12", "s13", "s23", "r", "mmu/me", "mtau/mmu", "mtau", "dm31")]
for lp, x0 in (("loops", .6), ("no loops", .02)):
    off = 0. if lp == "loops" else 2 * math.log(.02 / .6)
    for nm, k in (("ninety", 0.), ("democratic", 2 / 3), ("flux", 1.), ("free angle", None)):
        def full(p): z = x.copy(); z[:3] = p[:3]; z[3:6] = p[3:6]; z[6] = z[7] = p[6]; z[8] = p[7]; z[9:15] += 0; z[11:14] += off; z[15] = p[8] if k is None else sg * rule(z, k); return z
        def f(p):
            try: r = H.model(full(p), *a, 1, x0)[rows]; return r if np.all(np.isfinite(r)) else np.full(len(rows), 1e3)
            except (np.linalg.LinAlgError, ValueError): return np.full(len(rows), 1e3)
        z0 = np.r_[x[:3], x[3:6] + off, (x[6] + x[7]) / 2 + off, x[8] + off, [] if k is not None else [x[15]]]; b = least_squares(f, z0, x_scale="jac", max_nfev=80, diff_step=1e-5); b = least_squares(f, b.x, x_scale="jac", max_nfev=40, diff_step=1e-4); t = T.tri(H.model(full(b.x), *a, 1, x0, full=True)[1]); n = 7 - (k is None); r = f(b.x); out[f"{lp} {nm}"] = dict(chi2=2 * b.cost, dof=n, p=float(chi2.sf(2 * b.cost, n)), abg=list(map(float, t)), pulls={N[q]: float(v) for q, v in zip(rows, r)}); print(i, lp, nm, f"chi2 {2*b.cost:.1f}/{n} p {chi2.sf(2*b.cost,n):.3f} excess {2*b.cost-7.32:.1f}", np.round(t, 2), {N[q]: round(float(v), 1) for q, v in zip(rows, r) if abs(v) > 1.3}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13005_quarkonly_{i}.json"), "w"), indent=1)
