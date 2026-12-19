"""Pass 12999, part 1.  Out-of-sample test: sin 2beta and alpha were never used in the fits of Passes 12994-12998.
 PDG 2026 direct values: |Vus| .22517(68), |Vcb| .0407(13), |Vub| .00389(16), sin2beta .710(11), alpha 84.1(+3.7-3.0), gamma 66.4(2.8); LHCb arXiv:2611.26449 gamma 63.2(2.3).
 |Vcb|, |Vub| scaled to v' with one-loop top running; angles do not run at this accuracy.  Loops above v' as in Pass 12997 (x = 0.6, 6e16 GeV)."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L, toe_pass12996_sizes as S
from toe_pass12994_predict import ang
def scale():
    t, y, g3, g2, g1, I = 0., .935, 1.165, .648, .358, 0.; T = math.log(L.VP / 173); n = 4000; h = T / n; c = 1 / (16 * math.pi ** 2)
    for _ in range(n): I += h * 1.5 * y * y * c; y += h * c * y * (4.5 * y * y - 8 * g3 ** 2 - 2.25 * g2 ** 2 - 17 / 12 * g1 ** 2); g3 -= h * c * 7 * g3 ** 3; g2 -= h * c * 19 / 6 * g2 ** 3; g1 += h * c * 41 / 6 * g1 ** 3
    return math.exp(I), y
r0, yt = scale(); print("V_cb(v')/V_cb(m_t) =", round(r0, 4), " y_t(v') =", round(yt, 3)); G = dict(LHCb=(63.2, 2.3), PDG=(66.4, 2.8)); OBS = ["Vus", "Vcb", "Vub", "gamma", "sin2b", "alpha"]
def tri(V): al, ga = ang(V); b = 180 - al - ga; return math.sin(2 * math.radians(b)), al, ga
def ck(V, g): s, al, ga = tri(V); a = abs(V); return np.array([np.log(a[0, 1] / .22517) / .003, (a[1, 2] / r0 - .0407) / .0013, (a[0, 2] / r0 - .00389) / .00016, (ga - g[0]) / g[1], (s - .710) / .011, (al - 84.1) / (3.7 if al > 84.1 else 3.0)])
def full(z, a, q): r, X, K, xn, nu = L.res(z, a, None, .6, 6e16, 1., True, eq=q); return r, L.eig(K["u"])[1].conj().T @ L.eig(K["d"])[1], nu
if __name__ == "__main__":
    P = json.load(open(os.path.join(ROOT, "data", "toe_pass12998_patterns.json"))); out = dict(scale=r0)
    sys.path.insert(0, os.path.join(ROOT, "research", "coherent_pencil_20261218")); from inverse import mixing
    for g in G: b = least_squares(lambda p: ck(mixing(*p[:3], delta=p[3]), G[g]), [.225, .0407 * r0, .0039 * r0, 1.15], x_scale=[.001, .001, .0001, .05]); V = mixing(*b.x[:3], delta=b.x[3]); out[f"SM_{g}"] = dict(chi2=2 * b.cost, dof=2, obs=tri(V)); print("free CKM", g, f"chi2 {2*b.cost:.2f}/2  sin2b, alpha, gamma", np.round(tri(V), 3), "pulls", np.round(b.fun, 1))
    for i in (12, 4):
        a = S.args(i)
        for fr in (0, 1):
            z0 = np.array(P[f"{i}_1_{'eq' if fr else 'none'}"]["z"]); un = lambda u: (u[:13], a, u[13] if fr else 0.); r_, V, _ = full(*un(z0)); print(f"choice {i}, equal sizes {'free' if fr else 'imposed'}: BEFORE refit sin2b {tri(V)[0]:.3f} alpha {tri(V)[1]:.1f} gamma {tri(V)[2]:.1f}"); out[f"{i}_{fr}_before"] = tri(V)
            for g in G:
                def f(u, drop=()): r, V, _ = full(*un(u)); return np.r_[np.delete(ck(V, G[g]), list(drop)), r[4:]]
                b = least_squares(f, z0, x_scale="jac", max_nfev=40, diff_step=1e-5); b = least_squares(f, b.x, x_scale="jac", max_nfev=20, diff_step=1e-4); V = full(*un(b.x))[1]; q = dict(chi2=2 * b.cost, dof=6 - fr, obs=tri(V), pulls=dict(zip(OBS + L.NAM[4:], b.fun.tolist()))); C = {}
                if g == "LHCb":
                    for nm, dr in (("angles", (3, 4, 5)), ("gamma", (3,))):
                        c = least_squares(f, b.x, args=(dr,), x_scale="jac", max_nfev=40, diff_step=1e-4); T = lambda u: np.array(tri(full(*un(u))[1])); J = np.array([(T(c.x + h) - T(c.x - h)) / 2e-4 for h in 1e-4 * np.eye(len(c.x))]); cv = np.linalg.pinv(c.jac.T @ c.jac); C[nm] = dict(value=T(c.x).tolist(), err=np.sqrt(np.diag(J.T @ cv @ J)).tolist())
                q["pred"] = C; out[f"{i}_{fr}_{g}"] = q; print(f"   {g}: chi2 {2*b.cost:.2f}/{6-fr} sin2b {tri(V)[0]:.3f} alpha {tri(V)[1]:.1f} gamma {tri(V)[2]:.1f}", {n: round(v, 1) for n, v in q["pulls"].items() if abs(v) > 1}, {n: (np.round(v["value"], 3).tolist(), np.round(v["err"], 3).tolist()) for n, v in C.items()}, flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12999_triangle.json"), "w"), indent=1, default=float)
