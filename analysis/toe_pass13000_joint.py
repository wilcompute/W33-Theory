"""Pass 13000, part 4.  Joint fits (one-loop running, all observables) of the reopened sign choices, all sizes free, angle free or 90 deg, phase center 2 or 1.  Free angle: 15 settings for 22 numbers; the quark part then fits like a free CKM matrix, so the excess over it tests only the real neutrino sizes (2 degrees of freedom)."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13000_audit as Au, toe_pass12999_triangle as T, toe_pass12997_loops as L
from toe_pass13000_reopen import center
from toe_pass12995_real import delta, lep
A = json.load(open(os.path.join(ROOT, "data", "toe_pass13000_audit.json"))); R = json.load(open(os.path.join(ROOT, "data", "toe_pass13000_reopen.json"))); x12 = np.array(A["12_1"]["x"]); sm = A["SM"]["chi2"]
def model(u, sg, ls, t, j, full=False):
    """u: th12 th23 f, 3 ln up, ln d1 ln d2 ln d3, 2 neutrino, 3 ln lepton, turn"""
    W = L.points(u, u[14]); M = {f: (W * c) @ W.conj().T * 1e11 for f, c in (("u", sg[0] * np.exp(u[3:6])), ("d", sg[1] * np.exp(u[6:9])), ("e", ls * np.exp(u[11:14])))}
    K, X, xn = L.run(M, .6, 6e16, 1.); yu, Uu = L.eig(K["u"]); yd, Ud = L.eig(K["d"]); ye, Ue = L.eig(K["e"]); V = Uu.conj().T @ Ud; nu = lep(Ue, center(W, j), np.array([1, t[0] * np.exp(u[9]), t[1] * np.exp(u[10])]))
    r = np.r_[Au.ck(V), np.log(yu[1] / yu[0] / 502) / .05, np.log(yu[2] / 290 / yu[1]) / .05, np.log(yu[2] / L.YT) / .01, np.log(yd[1] / yd[0] / 20.07) / .018, np.log(yd[2] / yd[1] / Au.MS["mb_ms"][0]) / .018, np.log(yd[2] / L.YB) / .01, (nu[2] - L.T7) / L.E7, np.log(ye[1] / ye[0] / 207) / .01, np.log(ye[2] / ye[1] / 16.8) / .01, np.log(ye[2] / L.YTAU) / .01]
    return (r, V, nu) if full else r
NAM = Au.OBS + L.NAM[4:]
if __name__ == "__main__":
    up12, dn12 = np.array(R["12"]["up"]), np.array(R["12"]["down"]); out = {}
    for i in [int(v) for v in sys.argv[1:]] or (12, 3, 0, 4, 11, 8):   # one file per sign choice, so they can run in parallel
        out = {}
        q = R[str(i)]; o = np.array(q["overlaps"]); u, d = np.array(q["up"]), np.array(q["down"]); c1, c2, c3 = o; s1, s2 = math.sqrt(1 - c1 ** 2), math.sqrt(1 - c2 ** 2); tn = math.radians(q["turning"][1])
        # |o13|^2 = |c1 c2 + s1 s2 f e^{it}|^2
        f = (-c1 * c2 * math.cos(tn) + math.sqrt((c1 * c2 * math.cos(tn)) ** 2 + c3 ** 2 - (c1 * c2) ** 2)) / (s1 * s2)
        for j in (1, 0):
            n = np.array(q["chi2"][j]); nn = n[9:12] / n[9]; ls = np.sign(n[12:15]); lt = np.log(abs(n[12:15])); best = None
            for sgn in (1, -1):
                x0 = np.r_[math.acos(c1), math.acos(c2), f, x12[3:6] + np.log(abs(u / up12)), x12[[6, 6, 7]] + np.log(abs(d / dn12)), np.log(abs(nn[1:])), lt + (x12[12] - math.log(31.)), sgn * tn]
                for fix in (0, 1):
                    g = (lambda z: model(z, (np.sign(u), np.sign(d)), ls, np.sign(nn[1:]), j)) if not fix else (lambda z: model(np.r_[z, sgn * math.pi / 2], (np.sign(u), np.sign(d)), ls, np.sign(nn[1:]), j)); z0 = x0 if not fix else (b.x if b is not None else x0)[:14]
                    b = least_squares(g, z0, x_scale="jac", max_nfev=40, diff_step=1e-5); b = least_squares(g, b.x, x_scale="jac", max_nfev=20, diff_step=1e-4); z = b.x if not fix else np.r_[b.x, sgn * math.pi / 2]; r, V, (U, m, oo) = model(z, (np.sign(u), np.sign(d)), ls, np.sign(nn[1:]), j, True); dof = 7 + fix; k = 1e3 * np.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)); row = dict(chi2=2 * b.cost, dof=dof, p=float(chi2.sf(2 * b.cost, dof)), excess=2 * b.cost - sm, p_excess=float(chi2.sf(max(0, 2 * b.cost - sm), dof - 5)), angle=float(math.degrees(abs(z[14]))), angles=list(map(float, T.tri(V))), delta=float(delta(U, oo)), sum=float(k * m.sum()), mbb=float(k * abs((U[0] ** 2 * m).sum())), pulls=dict(zip(NAM, r.tolist())), x=z.tolist(), d12=float(np.exp(z[6] - z[7])))
                    key = f"{i}_center{j+1}_{'90' if fix else 'free'}"
                    if key not in out or row["chi2"] < out[key]["chi2"]: out[key] = row
            for e in ("free", "90"):
                w = out[f"{i}_center{j+1}_{e}"]; print(i, "center", j + 1, e, f"chi2 {w['chi2']:.1f}/{w['dof']} p {w['p']:.4f} | excess {w['excess']:.1f}/{w['dof']-5} p {w['p_excess']:.4f} angle {w['angle']:.1f} abg {np.round(w['angles'],2)} delta {w['delta']:.1f} sum {w['sum']:.1f} mbb {w['mbb']:.2f} d1/d2 {w['d12']:.3f}", {a: round(v, 1) for a, v in w["pulls"].items() if abs(v) > 1.5}, flush=True)
            json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13000_joint_{i}.json"), "w"), indent=1)
