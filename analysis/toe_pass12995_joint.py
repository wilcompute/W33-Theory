"""Pass 12995, part 2.  Joint fit of ALL fermion masses and mixings: three CP2 points with a right angle at point 2, equal down sizes at points 1 and 2, real sizes everywhere.
 Settings: 3 shape + 5 quark sizes + 3 charged-lepton sizes + 3 neutrino sizes = 14 for 18 measured numbers (masses: 6 quark, 3 charged lepton, 2 splittings; mixings 4 + 3).  Charged-lepton masses and the overall neutrino scale are solved exactly.
 Control: same 14-setting structure with all data angles replaced by random ones."""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_predict import ang, pulls, quark
from toe_pass12994_leptons import sizes
from toe_pass12995_real import E0, T0, delta, lep
from toe_pass12994_rays import I
NAMES = ["Vus", "Vcb", "Vub", "gamma", "mu/mc", "mc/mt", "mt", "md/ms", "ms/mb", "mb", "s12", "s13", "s23", "r"]
def parts(x, q, ls, t, turn):
    V, mu, md, W = quark(x[:8], *q, (1., turn)); c = sizes(W, np.array(ls))
    if c is None: return None
    e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Ue = U0[:, np.argsort(-abs(e))]; n = np.array([1, t[0] * np.exp(x[8]), t[1] * np.exp(x[9])]); return V, W, c, n, lep(Ue, W, n)
def res(x, q, ls, t, turn, T=T0):
    p = parts(x, q, ls, t, turn); return np.r_[pulls(x[:8], *q, (1., turn)), (p[4][2] - T) / E0] if p else np.full(14, 50.)
if __name__ == "__main__":
    D = json.load(open(os.path.join(ROOT, "data", "toe_pass12994_predict.json"))); R = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_real.json"))); out = {}
    for i in (12, 3, 4, 11):
        c = D[f"constrained_{i}"]; q = [np.array(s, float) for s in I.PAIRS[i]]; best = None
        from toe_pass12994_rays import rays, shape
        from toe_pass12994_patterns import feat
        W0, a, b = rays(I.mixing(), I.PAIRS[i]); q = (np.sign(a), np.sign(b)); an = np.radians(c["angles"])
        for turn in (np.pi / 2, -np.pi / 2):
            for row in R[f"branch_{i}"][:2]:
                n = np.array(row[9:12]); n = n / n[0]; ls = np.sign(row[12:15])
                x0 = np.r_[an, feat(I.mixing(), I.PAIRS[i], I.M)[2], np.log(abs(a)), np.log(abs(b[0])), np.log(abs(b[2])), np.log(abs(n[1:]))]
                for th in (x0, np.r_[x0[:1], np.radians(shape(W0)[0][2]), x0[2:]]):
                    try: r = least_squares(res, th, args=(q, ls, np.sign(n[1:]), turn), x_scale="jac", max_nfev=200)
                    except ValueError: continue
                    if best is None or r.cost < best[0].cost: best = (r, ls, np.sign(n[1:]), turn)
        r, ls, t, turn = best; V, W, cl, n, (U, m, o) = parts(r.x, q, ls, t, turn); k = 1e3 * np.sqrt(2.534e-3 / (m[2] ** 2 - m[0] ** 2)); d = delta(U, o)
        cov = np.linalg.pinv(r.jac.T @ r.jac); g = []
        P = lambda x: (lambda p: np.array([delta(p[4][0], p[4][2]), *(1e3 * np.sqrt(2.534e-3 / (p[4][1][2] ** 2 - p[4][1][0] ** 2)) * np.array([p[4][1].sum(), p[4][1][0], abs((p[4][0][0] ** 2 * p[4][1]).sum())]))]))(parts(x, q, ls, t, turn))
        for j in range(10): h = np.zeros(10); h[j] = 1e-5; g.append((P(r.x + h) - P(r.x - h)) / 2e-5)
        sg = np.sqrt(np.diag(np.array(g).T @ cov @ np.array(g))); p0 = P(r.x)
        out[str(i)] = dict(chi2=2 * r.cost, dof=4, pulls=dict(zip(NAMES, r.fun.tolist())), delta_sum_m1_mbb=p0.tolist(), errors=sg.tolist(), angles=[float(np.degrees(r.x[0])), float(np.degrees(r.x[1])), float(r.x[2])], up=(q[0] * np.exp(r.x[3:6])).tolist(), down=np.exp(r.x[[6, 6, 7]]).tolist(), lepton=cl.tolist(), neutrino=(n / abs(n).max()).tolist(), Vus=abs(V[0, 1]), gamma=float(ang(V)[1]), alpha=float(ang(V)[0]), nu=o.tolist(), x=r.x.tolist(), turn=turn)
        print(f"sign choice {i}: chi2 {2*r.cost:.2f} / 4 | delta {p0[0]:.1f}+-{sg[0]:.1f}  sum {p0[1]:.2f}+-{sg[1]:.2f}  m1 {p0[2]:.2f}+-{sg[2]:.2f}  mbb {p0[3]:.2f}+-{sg[3]:.2f} meV"); print("   pulls", {k_: round(v, 1) for k_, v in out[str(i)]["pulls"].items()}); print("   points", np.round(out[str(i)]["angles"], 3), "down", np.round(out[str(i)]["down"], 1), "up", np.round(out[str(i)]["up"], 1), "lep", np.round(cl, 1), "nu", np.round(n / abs(n).max(), 3), flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12995_joint.json"), "w"), indent=1, default=float)
