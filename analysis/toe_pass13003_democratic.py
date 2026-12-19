"""Pass 13003, part 3.  ONE phase convention without a special point: the phases at the three points are those of one charged condensate linking all points equally, so each side of the triangle carries a third of the flux phase psi.
 Consequences fixed before the fit: (i) neutrino sizes real in this frame; (ii) right angle Re<e1|e3> = 0 in this frame: t = 90 deg + (2/3) psi, psi = arg(1 + r e^{it}).   usage: script.py version"""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares, brentq
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12999_triangle as T, toe_pass13001_check as Ck
from toe_pass13000_reopen import center
from toe_pass12995_real import delta
def frame(W, j):
    if j < 3: return center(W, j)
    G = W.conj().T @ W; P = np.angle(G[0, 1] * G[1, 2] * G[2, 0]); return W * np.exp(1j * np.array([0, P / 3 - np.angle(G[0, 1]), np.angle(G[2, 0]) - P / 3]))
H.center = Ck.center = frame
def rule(z, k): r = z[2] * math.tan(z[0]) * math.tan(z[1]); g = lambda t: t - math.pi / 2 - k * math.atan2(r * math.sin(t), 1 + r * math.cos(t)); return brentq(g, 1., 2.2)
if __name__ == "__main__":
    i = int(sys.argv[1]); d = json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.6.json"))); _, a = H.start(i); x = np.array(d["split_c2_free"]["x"]); sg = np.sign(x[15]); out = {}; sm = 7.32
    for nm, k in (("free", None), ("democratic", 2 / 3), ("flux", 1.), ("ninety", 0.)):
        g = (lambda v: H.model(v, *a, 3)) if k is None else (lambda v: H.model(np.r_[v, sg * rule(v, k)], *a, 3)); b = H.solve(g, x if k is None else x[:15]); z = b.x if k is None else np.r_[b.x, sg * rule(b.x, k)]; r, V, U, m, o = H.model(z, *a, 3, full=True); q = Ck.nums(H.run(Ck.mats(z, *a, 3), .6, 6e16)); dof = 7 + (k is not None); s = T.tri(V); C = np.linalg.pinv(b.jac.T @ b.jac)
        def ob(v): y = v if k is None else np.r_[v, sg * rule(v, k)]; R = H.model(y, *a, 3, full=True); t_ = T.tri(R[1]); return np.array([t_[2], t_[1], t_[0], delta(R[2], R[4]), 1e3 * R[3].sum(), math.degrees(abs(y[15]))])
        Gm = np.array([(ob(b.x + h) - ob(b.x - h)) / 2e-4 for h in 1e-4 * np.eye(len(b.x))]); e = np.sqrt(np.diag(Gm.T @ C @ Gm)); p = ob(b.x); out[nm] = dict(chi2=2 * b.cost, dof=dof, p=float(chi2.sf(2 * b.cost, dof)), excess=2 * b.cost - sm, pred=dict(zip(["gamma", "alpha", "sin2beta", "delta", "sum", "angle"], zip(p.tolist(), e.tolist()))), mbb=float(q[7]), m1=float(1e3 * m[0]), x=z.tolist(), pulls=dict(zip(H.NAM, r.tolist()))); print(i, nm, f"chi2 {2*b.cost:.1f}/{dof} p {out[nm]['p']:.3f}", {k_: f"{u:.2f}+-{w:.2f}" for k_, (u, w) in out[nm]["pred"].items()}, f"mbb {q[7]:.2f}", {n: round(v, 1) for n, v in out[nm]["pulls"].items() if abs(v) > 1.2}, flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13003_democratic_{i}.json"), "w"), indent=1)
