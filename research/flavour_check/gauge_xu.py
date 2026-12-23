"""Pass 13102: singlet-only fit when x_u at 3e16 GeV equals the gauge coupling there (bulk field: 16 . 16bar_H . 45 is a gauge-type coupling, normalised root vectors).
Both steps free.  Also: the same with k = 1 (lepton and down partners of one 10 exactly degenerate), and with both steps equal to 2 pi."""
import json, math, os, sys, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import u_only as U
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "analysis"))
B = json.load(open("u_only.json"))
def job(q):
    x, sp, k1, eq = q; o = next(o for c, o in B if o["xu"] == .6 and o["sp"] == sp); p = np.array(o["p"]); t0 = time.time(); idx = [0, 3, 4, 5, 6, 7, 9] + ([] if k1 else [8]) + ([] if eq else [1, 2]); s = np.array([.1, .1, .1, .003, .003, .006, .02, .1, .1, .05])[idx]
    if k1: p[8] = 0.
    def full(z):
        a = p.copy(); a[idx] = z
        if eq: a[1], a[2] = a[0] - 2 * math.pi, a[0] - 4 * math.pi
        return a
    def f(z):
        if time.time() - t0 > 60: return np.full(13, 1e3)
        try: v = U.residuals(full(z), x, sp); return v if np.isfinite(v).all() else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    b = least_squares(f, p[idx], x_scale=s, diff_step=1e-5, max_nfev=30); a = full(b.x); C = np.linalg.pinv(b.jac.T @ b.jac); J = np.zeros((2, len(idx)))
    if not eq: J[0, 0], J[0, idx.index(1)], J[1, idx.index(1)], J[1, idx.index(2)] = 1, -1, 1, -1
    e = np.sqrt(np.diag(J @ C @ J.T)); return dict(xu=x, sign=sp, k1=k1, equal2pi=eq, chi2=2 * b.cost, steps=[a[0] - a[1], a[1] - a[2]], err=e.tolist(), M=np.exp(a[:3]).tolist(), xd=math.exp(a[9]), r=math.exp(a[7]), k=math.exp(a[8]), res=f(b.x).round(2).tolist())
if __name__ == "__main__":
    import toe_pass13098_run as G
    inv = G.inv(3e16); g = [math.sqrt(4 * math.pi / v) for v in inv[1:]]; print("g2, g3 at 3e16 GeV:", np.round(g, 4)); m = round(sum(g) / 2, 4)
    Q = [(x, sp, False, False) for x in (g[0], m, g[1]) for sp in (-1, 1)] + [(m, sp, True, False) for sp in (-1, 1)] + [(x, -1, False, True) for x in (g[0], m, g[1])]
    with Pool(8) as P: O = P.map(job, Q, chunksize=1)
    for o in O: print({k: ([float("%.4g" % z) for z in v] if isinstance(v, list) else float("%.4g" % v) if isinstance(v, float) else v) for k, v in o.items()})
    json.dump(dict(g=g, runs=O), open("gauge_xu.json", "w"), indent=1, default=float)
