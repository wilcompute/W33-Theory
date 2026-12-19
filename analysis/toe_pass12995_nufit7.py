"""Pass 12995, part 3.  Joint fit repeated with NuFIT 7.0 (arXiv:2612.27390, normal ordering, IceCube-23 variant).  Extra imposed relations; errors of every setting; control for the whole structure:
 keep the quark points, replace the four neutrino numbers by random ones (Haar-random PMNS magnitudes, splitting ratio log-uniform 0.01-0.1) with the same errors: how often does the 2-setting real fit reach the same chi2?"""
import json, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12995_joint as Jn, toe_pass12995_real as Re
from toe_pass12995_real import delta
T7, E7 = np.array([.3039, .0224, .480, 7.451e-5 / 2.514e-3]), np.array([.0055, .00055, .03, .0004]); Jn.E0 = E7; Jn.T0 = T7
def predict(x, a):
    p = Jn.parts(x, *a); U, m, o = p[4]; k = 1e3 * np.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)); return np.array([delta(U, o), k * m.sum(), k * m[0], k * abs((U[0] ** 2 * m).sum())])
def fit(a, x0, con=lambda z: z):
    r = least_squares(lambda z: Jn.res(con(z), *a, T=T7), x0, x_scale="jac", max_nfev=200); return r
if __name__ == "__main__":
    D = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_joint.json"))); out = {}
    def args(i): d = D[str(i)]; return (tuple(np.sign(d["up"])), None) and ((np.sign(d["up"]), np.sign(d["down"])), np.sign(d["lepton"]), np.sign(np.array(d["neutrino"])[1:] / d["neutrino"][0]), d["turn"])
    for i in (12, 4, 11, 3):
        a = args(i); r = fit(a, D[str(i)]["x"]); C = np.linalg.pinv(r.jac.T @ r.jac); e = np.sqrt(np.diag(C)); p = predict(r.x, a); G = np.array([(predict(r.x + h, a) - predict(r.x - h, a)) / 2e-5 for h in 1e-5 * np.eye(10)]); s = np.sqrt(np.diag(G.T @ C @ G))
        out[str(i)] = dict(chi2=2 * r.cost, pred=p.tolist(), err=s.tolist(), x=r.x.tolist(), ex=e.tolist(), pulls=dict(zip(Jn.NAMES, r.fun.tolist()))); print(f"{i}: chi2 {2*r.cost:.2f}/4  delta {p[0]:.1f}+-{s[0]:.1f} sum {p[1]:.2f}+-{s[1]:.2f} m1 {p[2]:.2f}+-{s[2]:.2f} mbb {p[3]:.2f}+-{s[3]:.2f}", {k: round(v, 1) for k, v in out[str(i)]["pulls"].items() if abs(v) > .7}); print("   th12 %.2f+-%.2f  th23 %.2f+-%.2f  f %.3f+-%.3f  nu2/nu1 %.3f+-%.3f nu3/nu1 %.2f+-%.2f" % (*np.degrees([r.x[0], e[0], r.x[1], e[1]]), r.x[2], e[2], np.exp(r.x[8]), np.exp(r.x[8]) * e[8], np.exp(r.x[9]), np.exp(r.x[9]) * e[9]), flush=True)
    # leave-one-out predictions of the neutrino numbers (sign choice 12)
    a = args(12); x = out["12"]["x"]
    for j, n in enumerate(Jn.NAMES[10:]):
        r = least_squares(lambda z: np.delete(Jn.res(z, *a, T=T7), 10 + j), x, x_scale="jac", max_nfev=200); v = Jn.parts(r.x, *a)[4][2][j]; C = np.linalg.pinv(r.jac.T @ r.jac); g = [(Jn.parts(r.x + h, *a)[4][2][j] - Jn.parts(r.x - h, *a)[4][2][j]) / 2e-5 for h in 1e-5 * np.eye(10)]; s = float(np.sqrt(np.array(g) @ C @ np.array(g))); out["loo_" + n] = [float(v), s, float(T7[j])]; print(f"left out {n}: predicted {v:.4f}+-{s:.4f}, measured {T7[j]:.4f}", flush=True)
    # control
    rg = np.random.default_rng(2); W = Jn.parts(np.array(x), *a)[1]; c0 = Re.scan(W, T7, E7, 1)[0][0]; C = []
    for _ in range(150):
        q = np.linalg.qr(rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)))[0]; b = abs(q) ** 2; t = np.array([b[0, 1] / (1 - b[0, 2]), b[0, 2], b[1, 2] / (1 - b[0, 2]), np.exp(rg.uniform(np.log(.01), np.log(.1)))]); C.append(Re.scan(W, t, E7, 1)[0][0])
    out["control"] = dict(real_chi2_fixed_points=c0, random=C, p=float(np.mean(np.array(C) <= c0)), p6=float(np.mean(np.array(C) < 6))); print("quark points held fixed: chi2", round(c0, 2), "| random neutrino data as good:", out["control"]["p"], " chi2<6:", out["control"]["p6"])
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12995_nufit7.json"), "w"), indent=1, default=float)
