"""Pass 12997, part 1.  Do loops of the family Yukawa coupling x repair the pattern  lepton size / down size = (9, -1/3, 1)  imposed at the unification scale?  (Pass 12996: chi2 28.6 and 14.3 for 6 without loops.)
 One-loop running from LAM to v' of x_f (Q H f_R and mirror), partner masses M_f and the operators K_f = x M^-1 x^dagger left after each partner decouples.  x universal at LAM.  Flavour-dependent running starts only when partners decouple one by one.
   16 pi^2 dx_u = [3/2 (uu-dd) + T - 8 g3^2 - 9/4 g2^2] x_u ;  dM = M x^+x + x^+x M - 8 g3^2 M ;  dK_u = {1/2 uu - 3/2 dd, K_u} + (2T - 8 g3^2 - 9/2 g2^2) K_u ; same with leptons, no g3.
 Neglected: B-L gauge loops, finite matching, two loops; the neutrino partners (> 2e14 GeV) taken as one threshold."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12995_nufit7 as N, toe_pass12996_sizes as S
from toe_pass12994_predict import ang
from toe_pass12995_real import lep
VP, YT, YB, YTAU, MN = 9e10, .49, .0085, .0103, 1e15; I3 = np.eye(3); T7, E7 = N.T7, N.E7
def points(x, turn): t12, t23, f = x[:3]; return np.stack([[np.cos(t12), np.sin(t12), 0], [1, 0, 0], [np.cos(t23), np.sin(t23) * f * np.exp(1j * turn), np.sin(t23) * np.sqrt(max(1 - f * f, 0))]], 1).astype(complex)
def run(M, x0, lam, on=1., nstep=70):
    """M: dict u,d,e of Hermitian partner masses in GeV at lam.  Returns K (times v') at v'.  on=0 switches the Yukawa loops off."""
    X = {f: x0 * I3.astype(complex) for f in "ude"}; XN = x0; K = {f: np.zeros((3, 3), complex) for f in "ude"}; Ms = {f: M[f].copy() for f in "ude"}; n = {f: 3 for f in "ude"}
    L0, L1 = math.log(lam), math.log(VP); h = (L1 - L0) / nstep; c = 1 / (16 * math.pi ** 2)
    def rhs(L, X, Ms, K, xn):
        u, d, e = [X[f] @ X[f].conj().T for f in "ude"]; nn = xn ** 2 * I3 * (L > math.log(MN)); T = np.trace(3 * u + 3 * d + e + nn).real; s = (L - L1) / (math.log(6e16) - L1); g3, g2 = .50 + s * (.31 - .50), .33 + s * (.31 - .33); ga = dict(u=(8 * g3, u, d), d=(8 * g3, d, u), e=(0, e, nn)); dX, dM, dK = {}, {}, {}
        for f in "ude":
            q, a, b = ga[f]; w = X[f].conj().T @ X[f]; dX[f] = c * ((on * 1.5 * (a - b)) @ X[f] + (on * T - q - 2.25 * g2) * X[f]); dM[f] = c * (on * (Ms[f] @ w + w @ Ms[f]) - q * Ms[f]); G = on * (.5 * a - 1.5 * b); dK[f] = c * (G @ K[f] + K[f] @ G + (2 * on * T - q - 4.5 * g2) * K[f])
        return dX, dM, dK, c * xn * (on * (1.5 * np.trace(nn - e).real / 3 + T) - 2.25 * g2)
    def add(A, B, s): return {f: A[f] + s * B[f] for f in "ude"}
    L = L0
    for _ in range(nstep):
        a = rhs(L, X, Ms, K, XN); b = rhs(L + h / 2, add(X, a[0], h / 2), add(Ms, a[1], h / 2), add(K, a[2], h / 2), XN + h / 2 * a[3]); X, Ms, K, XN = add(X, b[0], h), add(Ms, b[1], h), add(K, b[2], h), XN + h * b[3]; L += h
        for f in "ude":
            if n[f] == 0: continue
            e, U = np.linalg.eigh(Ms[f]); heavy = abs(e) > math.exp(L)
            if heavy.any():
                # smooth threshold: decouple and correct for the overshoot by leaving the leading-log error O(h c x^2) ~ 1e-3
                Y = X[f] @ U; K[f] = K[f] + (Y[:, heavy] / e[heavy]) @ Y[:, heavy].conj().T; X[f] = Y[:, ~heavy]; Ms[f] = np.diag(e[~heavy]).astype(complex); n[f] = int((~heavy).sum())
    for f in "ude":
        if n[f]: K[f] = K[f] + X[f] @ np.linalg.inv(Ms[f]) @ X[f].conj().T
    return {f: K[f] * VP for f in "ude"}, X, XN
def eig(K): e, U = np.linalg.eigh(K); k = np.argsort(abs(e)); return abs(e[k]), U[:, k]
def res(z, a, k, x0, lam, on, full=False, eq=0.):
    """z: 3 shape, log up (3), log down (2: pair, third), 2 neutrino ratios, log N"""
    q, ls, t, turn = a; W = points(z, turn); cu = q[0] * np.exp(z[3:6]); cd = np.exp(z[[6, 6, 7]] + np.array([eq / 2, -eq / 2, 0])); ce = math.exp(z[10]) * cd * np.array([(-1.) ** k[0] * 3. ** k[0], (-1.) ** k[1] * 3. ** k[1], 1.]) if k is not None else ls * np.exp(z[10:13])
    M = {f: (W * c) @ W.conj().T * 1e11 for f, c in (("u", cu), ("d", cd), ("e", ce))}; K, X, xn = run(M, x0, lam, on); yu, Uu = eig(K["u"]); yd, Ud = eig(K["d"]); ye, Ue = eig(K["e"]); V = Uu.conj().T @ Ud; b = abs(V); U, m, o = lep(Ue, W, np.array([1, t[0] * np.exp(z[8]), t[1] * np.exp(z[9])]))
    r = np.array([np.log(b[0, 1] / .225) / .004, np.log(b[1, 2] / .0435) / .02, np.log(b[0, 2] / .0039) / .05, (ang(V)[1] - 65.9) / 3, np.log(yu[1] / yu[0] / 600) / .2, np.log(yu[2] / 290 / yu[1]) / .05, np.log(yu[2] / YT) / .01, np.log(yd[1] / yd[0] / 20.2) / .05, np.log(yd[2] / 50 / yd[1]) / .04, np.log(yd[2] / YB) / .01, *((o - T7) / E7), np.log(ye[1] / ye[0] / 207) / .01, np.log(ye[2] / ye[1] / 16.8) / .01, np.log(ye[2] / YTAU) / .01])
    return (r, X, K, xn, (U, m, o)) if full else r
NAM = ["Vus", "Vcb", "Vub", "gamma", "mc/mu", "mt/mc", "mt", "ms/md", "mb/ms", "mb", "s12", "s13", "s23", "r", "mmu/me", "mtau/mmu", "mtau"]
if __name__ == "__main__":
    D = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_nufit7.json"))); out = {}
    for i in (12, 4):
        a = S.args(i); base = np.array(D[str(i)]["x"])
        for x0, lam, on in ((.6, 6e16, 0.), (.5, 6e16, 1.), (.6, 6e16, 1.), (.7, 6e16, 1.), (.6, 1.2e16, 1.), (1., 6e16, 1.)):
            sc = math.log(x0 ** 2 * VP / 1e11); z0 = np.r_[base[:3], base[3:6] + sc - math.log(YT), base[6:8] + sc - math.log(YB), base[8:10], math.log(YB / YTAU)]
            b = None
            for k in ((2, -1),):
                r = least_squares(res, z0, args=(a, k, x0, lam, on), x_scale="jac", max_nfev=40, diff_step=1e-5); r = least_squares(res, r.x, args=(a, k, x0, lam, on), x_scale="jac", max_nfev=20, diff_step=1e-4); f, X, K, xn, _ = res(r.x, a, k, x0, lam, on, True); xt = float(np.linalg.norm(X["u"], axis=0).max()) if X["u"].size else 0
                out[f"{i}_{x0}_{lam:.1e}_{on:.0f}"] = dict(chi2=2 * r.cost, x_top_at_vprime=xt, pulls=dict(zip(NAM, f.tolist())), z=r.x.tolist()); print(f"sign choice {i} x0={x0} LAM={lam:.1e} loops={on:.0f}: chi2 {2*r.cost:.1f}/6  x_top(v')={xt:.2f}", {n: round(v, 1) for n, v in zip(NAM, f) if abs(v) > 1}, flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12997_loops.json"), "w"), indent=1, default=float)
