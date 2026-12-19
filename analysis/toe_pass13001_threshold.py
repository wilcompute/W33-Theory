"""Pass 13001, part 3.  Joint fit with the three neutrino partners decoupled one at a time (before: one common threshold at 1e15 GeV).  No new setting: the overall neutrino scale is now fitted to Delta m^2_31.
 16 pi^2 dx_n = [3/2 (nn - ee) + T - 9/4 g2^2] x_n ; dM_N = M_N x^+x + (x^+x)^T M_N ; dK_n = (1/2 nn - 3/2 ee) K_n + transpose + (2T' ...) ; charged leptons feel nn of the partners still present.
 usage: script.py version [rule: free|flux|90] [x0]"""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13000_audit as Au, toe_pass12999_triangle as T, toe_pass12997_loops as L
from toe_pass13000_reopen import center
from toe_pass12995_real import delta
I3 = np.eye(3, dtype=complex); c0 = 1 / (16 * math.pi ** 2); VEW = 174.; GBL = 0.; LEP = (207., 16.8); MR = [502., 290., 20.07, Au.MS['mb_ms'][0]]   # Pass 13004: g_{B-L}^2 and running lepton mass ratios can be set from outside
def run(M, x0, lam, split=True, nstep=80):
    F = "uden"; X = {f: x0 * I3.copy() for f in F}; Ms = {f: M[f].copy() for f in F}; K = {f: np.zeros((3, 3), complex) for f in F}; n = dict.fromkeys(F, 3); L0, L1 = math.log(lam), math.log(L.VP); h = (L1 - L0) / nstep
    def rhs(t, X, Ms, K):
        g = {f: X[f] @ X[f].conj().T for f in F}; s = (t - L1) / (math.log(6e16) - L1); g3, g2 = .50 + s * (.31 - .50), .33 + s * (.31 - .33); Tr = np.trace(3 * g["u"] + 3 * g["d"] + g["e"] + g["n"]).real; A = {}, {}, {}
        for f, o in zip(F, "dune"):
            q = 8 * g3 if f in "ud" else 0.; w = X[f].conj().T @ X[f]; A[0][f] = c0 * ((1.5 * (g[f] - g[o])) @ X[f] + (Tr - q - 2.25 * g2) * X[f]); G = .5 * g[f] - 1.5 * g[o]
            if f == "n": A[1][f] = c0 * (Ms[f] @ w + w.T @ Ms[f]); A[2][f] = c0 * (G @ K[f] + K[f] @ G.T + (2 * Tr - 4.5 * g2 + 1.5 * GBL) * K[f])
            else: A[1][f] = c0 * (Ms[f] @ w + w @ Ms[f] - q * Ms[f]); A[2][f] = c0 * (G @ K[f] + K[f] @ G + (2 * Tr - q - 4.5 * g2 - 1.5 * GBL) * K[f])
        return A
    add = lambda P, Q, s: {f: P[f] + s * Q[f] for f in F}; t = L0
    for _ in range(nstep):
        a = rhs(t, X, Ms, K); b = rhs(t + h / 2, add(X, a[0], h / 2), add(Ms, a[1], h / 2), add(K, a[2], h / 2)); X, Ms, K = add(X, b[0], h), add(Ms, b[1], h), add(K, b[2], h); t += h; mu = math.exp(t)
        for f in F:
            if not n[f]: continue
            if f == "n":
                U, e, Vh = np.linalg.svd(Ms[f])   # Takagi: M = U* e U^+  with unitary Q so that Q^T M Q = e
                Q = Vh.conj().T; ph = np.diag(Q.T @ Ms[f] @ Q); Q = Q * np.exp(-.5j * np.angle(ph)); hv = (e > mu) if split else np.full(len(e), mu < 1e15)
                if hv.any(): Y = X[f] @ Q; K[f] = K[f] + (Y[:, hv] / e[hv]) @ Y[:, hv].T; X[f] = Y[:, ~hv]; Ms[f] = np.diag(e[~hv]).astype(complex); n[f] = int((~hv).sum())
            else:
                e, U = np.linalg.eigh(Ms[f]); hv = abs(e) > mu
                if hv.any(): Y = X[f] @ U; K[f] = K[f] + (Y[:, hv] / e[hv]) @ Y[:, hv].conj().T; X[f] = Y[:, ~hv]; Ms[f] = np.diag(e[~hv]).astype(complex); n[f] = int((~hv).sum())
    for f in "ude":
        if n[f]: K[f] = K[f] + X[f] @ np.linalg.inv(Ms[f]) @ X[f].conj().T
    return K
def model(u, sg, ls, t, j, x0=.6, lam=6e16, split=True, full=False):
    """u: th12 th23 f, 3 ln up, 3 ln down, 2 neutrino ratios, 3 ln lepton, ln n1 [1e14 GeV], turn"""
    W = L.points(u, u[15]); Wc = center(W, j).conj(); M = {f: (W * c) @ W.conj().T * 1e11 for f, c in (("u", sg[0] * np.exp(u[3:6])), ("d", sg[1] * np.exp(u[6:9])), ("e", ls * np.exp(u[11:14])))}; M["n"] = (Wc * (np.exp(u[14]) * 1e14 * np.array([1, t[0] * np.exp(u[9]), t[1] * np.exp(u[10])]))) @ Wc.T
    K = run(M, x0, lam, split); yu, Uu = L.eig(K["u"] * L.VP); yd, Ud = L.eig(K["d"] * L.VP); ye, Ue = L.eig(K["e"] * L.VP); V = Uu.conj().T @ Ud; R, m, _ = np.linalg.svd(K["n"] * VEW ** 2 * 1e9); R, m = R[:, ::-1], m[::-1]; U = Ue.conj().T @ R; a = abs(U) ** 2; c = 1 - a[0, 2]; d31 = m[2] ** 2 - m[0] ** 2; o = np.array([a[0, 1] / c, a[0, 2], a[1, 2] / c, (m[1] ** 2 - m[0] ** 2) / d31])
    r = np.r_[Au.ck(V), np.log(yu[1] / yu[0] / MR[0]) / .05, np.log(yu[2] / MR[1] / yu[1]) / .05, np.log(yu[2] / L.YT) / .01, np.log(yd[1] / yd[0] / MR[2]) / .018, np.log(yd[2] / yd[1] / MR[3]) / .018, np.log(yd[2] / L.YB) / .01, (o - L.T7) / L.E7, np.log(ye[1] / ye[0] / LEP[0]) / .01, np.log(ye[2] / ye[1] / LEP[1]) / .01, np.log(ye[2] / L.YTAU) / .01, np.log(d31 / 2.514e-3) / .01]
    return (r, V, U, m, o) if full else r
NAM = Au.OBS + L.NAM[4:] + ["dm31"]
def start(i):
    import toe_pass13000_joint as J
    f = f"toe_pass13000_joint_{i}.json" if i else "toe_pass13000_zero.json"; d = json.load(open(os.path.join(ROOT, "data", f))); x = np.array((d[f"{i}_center2_free"] if i else d)["x"]); q = J.R[str(i)]; n = np.array(q["chi2"][1]); return np.r_[x[:14], math.log(50.), x[14]], ((np.sign(q["up"]), np.sign(q["down"])), np.sign(n[12:15]), np.sign(n[10:12] / n[9]))
def solve(g, z):
    def s(v):
        try: r = g(v); return r if np.all(np.isfinite(r)) else np.full(23, 1e3)
        except (np.linalg.LinAlgError, ValueError): return np.full(23, 1e3)
    b = least_squares(s, z, x_scale="jac", max_nfev=40, diff_step=1e-5); return least_squares(s, b.x, x_scale="jac", max_nfev=25, diff_step=1e-4)
if __name__ == "__main__":
    i = int(sys.argv[1]); x0 = float(sys.argv[2]) if len(sys.argv) > 2 else .6; sm = json.load(open(os.path.join(ROOT, "data", "toe_pass13000_audit.json")))["SM"]["chi2"]; z0, a = start(i); sg = np.sign(z0[15]); out = {}
    r, _, _, m, _ = model(z0, *a, 1, x0, full=True); z0[14] += math.log(math.sqrt((m[2] ** 2 - m[0] ** 2) / 2.514e-3)); rule = dict(free=None, flux=lambda z: sg * math.acos(-z[2] * math.tan(z[0]) * math.tan(z[1])), ninety=lambda z: sg * math.pi / 2)
    for split in (False, True):
        for j in ((1, 0) if split else (1,)):
            for nm, ru in rule.items():
                if not split and nm != "free": continue
                g = (lambda z: model(z, *a, j, x0, split=split)) if ru is None else (lambda z: model(np.r_[z, ru(z)], *a, j, x0, split=split)); b = solve(g, z0 if ru is None else z0[:15]); z = b.x if ru is None else np.r_[b.x, ru(b.x)]; r, V, U, m, o = model(z, *a, j, x0, split=split, full=True); z0 = z if ru is None else z0; dof = 7 + (ru is not None); ex = 2 * b.cost - sm
                N = np.linalg.svd((center(L.points(z, z[15]), j) * (np.exp(z[14]) * 1e14 * np.array([1, np.exp(z[9]) * a[2][0], np.exp(z[10]) * a[2][1]]))) @ center(L.points(z, z[15]), j).T, compute_uv=False)
                q = dict(chi2=2 * b.cost, dof=dof, p=float(chi2.sf(2 * b.cost, dof)), excess=ex, p_excess=float(chi2.sf(max(ex, 0), dof - 5)), angle=math.degrees(abs(z[15])), abg=list(map(float, T.tri(V))), delta=float(delta(U, o)), masses_meV=(1e3 * m).tolist(), mbb=float(1e3 * abs((U[0] ** 2 * m).sum())), partners=N.tolist(), pulls=dict(zip(NAM, r.tolist())), x=z.tolist()); out[f"{'split' if split else 'single'}_c{j+1}_{nm}"] = q
                print(i, "x0", x0, "partners split" if split else "single threshold", f"center {j+1} {nm}: chi2 {q['chi2']:.1f}/{dof} p {q['p']:.3f} excess {ex:.1f}/{dof-5} p {q['p_excess']:.3f} angle {q['angle']:.1f} abg {np.round(q['abg'],2)} delta {q['delta']:.1f} sum {sum(q['masses_meV']):.1f} mbb {q['mbb']:.2f} N {['%.1e' % v for v in N]}", {k: round(v, 1) for k, v in q["pulls"].items() if abs(v) > 1.2}, flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_{x0}.json"), "w"), indent=1)
