"""Pass 12994, part 4. (A) quarks with both patterns imposed (b1 = b2, right angle at point 2): 8 settings for 10 numbers.
 (B) leptons on the quark points, physical coupling only: L ~ 3, N ~ 3bar, so M_N = sum n v v^T, m_nu ~ M_N^-1 and U_PMNS = U_e^dagger R with N = R D R^T. Outputs delta, sum, m_bb.  (C) control: random rays."""
import itertools, json, os, sys, math
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_rays import rays, shape, I
from toe_pass12994_patterns import inputs, feat
from toe_pass12994_leptons import sizes
rg = np.random.default_rng(6); out = {}
def ang(V):
    a = abs(V); c = math.sqrt(1 - a[0, 2] ** 2); J = (V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag
    al = np.degrees(np.angle(-V[2, 0] * V[2, 2].conj() / (V[0, 0] * V[0, 2].conj()))); ga = np.degrees(np.angle(-V[0, 0] * V[0, 2].conj() / (V[1, 0] * V[1, 2].conj()))); return al, ga
def quark(x, su, sd, rel=(1., np.pi / 2)):
    t12, t23, f = x[:3]; w2 = np.array([1, 0, 0]); w1 = np.array([np.cos(t12), np.sin(t12), 0]); w3 = np.array([np.cos(t23), np.sin(t23) * f * np.exp(1j * rel[1]), np.sin(t23) * np.sqrt(max(1 - f * f, 0))]); W = np.stack([w1, w2, w3], 1).astype(complex)
    o = []
    for c in (su * np.exp(x[3:6]), sd * np.exp([x[6], x[6] - np.log(rel[0]), x[7]])):
        e, u = np.linalg.eigh((W * c) @ W.conj().T); k = np.argsort(-abs(e)); o.append((abs(e[k]), u[:, k]))
    return o[0][1].conj().T @ o[1][1], o[0][0], o[1][0], W
def pulls(x, su, sd, rel=(1., np.pi / 2)):
    V, mu, md, _ = quark(x, su, sd, rel); a = abs(V); return np.array([np.log(a[0, 1] / .225) / .004, np.log(a[1, 2] / .0435) / .02, np.log(a[0, 2] / .0039) / .05, (ang(V)[1] - 65.9) / 3, np.log(mu[0] / mu[1] / 600) / .2, np.log(mu[1] / 290 / mu[2]) / .05, np.log(mu[2]) / .01, np.log(md[0] / md[1] / 20.2) / .05, np.log(md[1] / 50 / md[2]) / .04, np.log(md[2]) / .01])
if __name__ == "__main__":
    for i in (3, 4, 11, 12):
        s = I.PAIRS[i]; W, a, b = rays(I.mixing(), s); an = np.radians(shape(W)[0]); f = feat(I.mixing(), s, I.M); su, sd = np.sign(a), np.sign(b); x0 = np.r_[an[0], an[2], f[2], np.log(abs(a)), np.log(abs(b[0])), np.log(abs(b[2]))]
        best = None
        for sg in (1, -1):
            r = least_squares(pulls, x0, args=(su, sd, (1., sg * np.pi / 2)), x_scale="jac"); best = r if best is None or r.cost < best.cost else best; bs = sg if best is r else bs
        V = quark(best.x, su, sd, (1., bs * np.pi / 2))[0]; al, ga = ang(V); n = []
        for skip in (0, 3):  # predictions: drop one input at a time
            r = least_squares(lambda x: np.delete(pulls(x, su, sd, (1., bs * np.pi / 2)), skip), best.x, x_scale="jac"); U = quark(r.x, su, sd, (1., bs * np.pi / 2))[0]; n.append(abs(U[0, 1]) if skip == 0 else ang(U)[1])
        out[f"constrained_{i}"] = dict(chi2=2 * best.cost, dof=2, pulls=best.fun.tolist(), Vus_pred=float(n[0]), gamma_pred=float(n[1]), alpha=float(al), angles=np.degrees(best.x[:2]).tolist(), down=np.exp(best.x[[6, 7]]).tolist(), up=np.exp(best.x[3:6]).tolist())
        print("(A)", i, f"chi2 {2*best.cost:.2f}/2  V_us predicted {n[0]:.4f} (0.2250)  gamma predicted {n[1]:.1f} (65.9+-3)  alpha {al:.1f}", "points", np.degrees(best.x[:2]).round(2), flush=True)
    re = np.array([16.8 * 207, 16.8, 1.]); T0, E0 = np.array([.309, .0222, .48, .0298]), np.array([.009, .0007, .04, .001])
    def lep(Ue, W, p):
        z = W * np.array([1, np.exp(p[0] + 1j * p[1]), np.exp(p[2] + 1j * p[3])]); R, d, _ = np.linalg.svd(z @ W.T); N = z @ W.T; ph = np.exp(.5j * np.angle(np.diag(R.conj().T @ N @ R.conj()))); R = R * ph; m = 1 / d; U = Ue.conj().T @ R; a = abs(U) ** 2; e3 = a[0, 2]; c = 1 - e3; dm = m[2] ** 2 - m[0] ** 2; return U, m, np.array([a[0, 1] / c, e3, a[1, 2] / c, (m[1] ** 2 - m[0] ** 2) / dm])
    def scan(W, n, T, E):
        rows = []
        for s in itertools.product((1, -1), (1, -1), (1,)):
            c = sizes(W, np.array(s))
            if c is None: continue
            e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Ue = U0[:, np.argsort(-abs(e))]
            for _ in range(n):
                r = least_squares(lambda p: (lep(Ue, W, p)[2] - T) / E, np.r_[rg.normal() * 2.5, rg.uniform(0, 6.3), rg.normal() * 2.5, rg.uniform(0, 6.3)], max_nfev=60)
                if 2 * r.cost > .1: continue
                U, m, o = lep(Ue, W, r.x); k = np.sqrt(2.534e-3 / (m[2] ** 2 - m[0] ** 2)); s12, s13, s23 = np.sqrt(o[0]), np.sqrt(o[1]), np.sqrt(o[2]); c12, c13, c23 = np.sqrt(1 - o[0]), np.sqrt(1 - o[1]), np.sqrt(1 - o[2])
                J = (U[0, 1] * U[1, 2] * U[0, 2].conj() * U[1, 1].conj()).imag; sd_ = J / (s12 * c12 * s23 * c23 * s13 * c13 ** 2); cd = (s12 ** 2 * s23 ** 2 + c12 ** 2 * c23 ** 2 * s13 ** 2 * 0 + (c12 * c23) ** 2 - (c12 * c23) ** 2) * 0 + (abs(U[2, 0]) ** 2 - s12 ** 2 * s23 ** 2 - c12 ** 2 * c23 ** 2 * s13 ** 2) / (-2 * s12 * s23 * c12 * c23 * s13)
                rows.append((math.degrees(math.atan2(sd_, cd)) % 360, 1e3 * k * m.sum(), 1e3 * k * m[0], 1e3 * k * abs((U[0] ** 2 * m).sum()), sd_ ** 2 + cd ** 2, *s[:2], *(np.log10(abs(np.r_[1, np.exp(r.x[0]), np.exp(r.x[2])]) / max(1, np.exp(r.x[0]), np.exp(r.x[2])))), *c))
        u = []
        for q in rows:
            if not any(abs((q[0] - v[0] + 180) % 360 - 180) < 1 and abs(q[1] - v[1]) < .3 and q[5:7] == v[5:7] for v in u): u.append(q)
        return u
    for i in (12, 4, 3, 11):
        W = rays(I.mixing(), I.PAIRS[i])[0]; u = sorted(scan(W, 60, T0, E0)); out[f"leptons_{i}"] = [list(map(float, q)) for q in u]; print("(B) branch", i, "distinct solutions", len(u), "| delta, sum, m1, mbb [meV], check, signs, log10 n1 n2 n3, charged sizes"); [print("   ", np.round(np.array(q, float), 2).tolist()) for q in u]; sys.stdout.flush()
    A = []
    for k in range(40):
        V, m = inputs(); R = rays(V, I.PAIRS[12], m)
        if R is not None: A += scan(R[0], 4, T0 + E0 * rg.normal(size=4), E0)
    A = np.array(A, float); out["branch12_mc"] = A.tolist(); print("(B) branch 12 with input errors:", len(A)); print("   delta hist (45 deg bins)", np.histogram(A[:, 0], 8, (0, 360))[0].tolist()); [print("  ", n, np.percentile(A[:, j], [5, 16, 50, 84, 95]).round(1).tolist()) for n, j in (("sum", 1), ("m1", 2), ("mbb", 3))]
    C = []
    for _ in range(25): w = rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)); C += scan(w / np.linalg.norm(w, axis=0), 4, T0, E0)
    C = np.array(C, float); out["control"] = C.tolist(); print("(C) random rays:", len(C), "delta hist", np.histogram(C[:, 0], 8, (0, 360))[0].tolist(), "sum", np.percentile(C[:, 1], [5, 16, 50, 84, 95]).round(1).tolist(), "mbb", np.percentile(C[:, 3], [5, 50, 95]).round(1).tolist())
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12994_predict.json"), "w"), indent=1, default=float)
