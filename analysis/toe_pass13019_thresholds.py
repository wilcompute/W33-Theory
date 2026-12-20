"""Pass 13019, part 1.  Proton lifetime and the strip of Pass 13018 with unification-scale thresholds.
 Heavy gauge bosons (arXiv:2506.20708, eqs. 2.10, 2.19-2.21): r = M(3,1,1)/M(3,2,2) <= 2, matching at M_X = M(3,2,2):  1/alpha_a(M_X) = 1/alpha_G - c_a,  c_3 = (5 - 21 ln r)/(12 pi), c_2 = 6/(12 pi), c_1 = (8 - 84 ln r)/(12 pi).
 Further thresholds (scalars, split fermions): independent Gaussian shifts of the two differences with width s.
 Unknowns per point: M_D (log-uniform 1e4 to M_X), M_t = 172.60 +- 0.27 +- 0.2, alpha_s = 0.1180 +- 0.0009.  M_X and r are then solved.  Cosmology: (A) low temperature with wash-in, (B) hot start, M_D > 3e9 (M_X/1e16)^(4/5) (M_L/100)^(6/5) (2407.01696 eq. 3.9).  With and without the dark-matter 10."""
import json, math, os, sys
import numpy as np
from multiprocessing import Pool
from scipy.interpolate import RegularGridInterpolator as RGI
from scipy.integrate import solve_ivp
from toe_pass13018_dark10 import W0, ROOT, P16
from toe_pass13018_window import tau_p, xmin, tau_D
from toe_pass13018_strip import MN, V0
MT = np.linspace(171.6, 173.6, 11); AS = np.linspace(.1153, .1207, 7)
def low(q):
    """couplings 1/alpha_(BL,2,3) at W_R matching and v', with or without the light doublets (D is added analytically)"""
    Mt, a3, dm = q; G = dict(W0); b = G["beta_sm"]; off = G["OFF3"]; tl = math.log(1100. / (Mt - off))
    def f(t, y):
        d = np.array(b(*y), float)
        if dm and t > tl: d[0] += 2/3 * y[0]**3 / P16; d[1] += 2/3 * y[1]**3 / P16
        return d
    s = solve_ivp(f, (0, 34), G["initial"](Mt, a3=a3), rtol=1e-8, atol=1e-11, dense_output=True, max_step=.5).sol; gl = G["vprime"].__globals__; old = gl["traj"]; gl["traj"] = lambda m, a: s
    try: v = G["vprime"](Mt, 0., a3)
    finally: gl["traj"] = old
    if v is None: return [np.nan] * 8
    g = s(v)[1]; tw = v + math.log(g / math.sqrt(2)); gY, g2, g3, _, _ = s(tw); p = lambda x: 4 * math.pi / x**2; bb = np.array(G["b0"], float) + (np.array([0, 2/3, 2/3, 0]) if dm else 0.); y0 = 2 * math.pi * np.array([5/2 * (3/5 * p(gY) - 3/5 * p(g2) + 1/10 / 2 / math.pi), p(g2), p(g2), p(g3)]); z = solve_ivp(lambda u, y: -(bb + G["B0"] @ (1 / y) / 2), (0, 9), y0, rtol=1e-8, atol=1e-8).y[:, -1]
    return [v + math.log(Mt - off), tw + 9 + math.log(Mt - off), *(z[[0, 1, 3]] / 2 / math.pi), *(bb[[0, 1, 3]] + (G["B0"] @ (1 / z) / 2)[[0, 1, 3]])]
def tables():
    with Pool(8) as P: R = P.map(low, [(m, a, d) for d in (1, 0) for m in MT for a in AS])
    R = np.array(R).reshape(2, len(MT), len(AS), 8); return [[RGI((MT, AS), R[d, :, :, k], bounds_error=False) for k in range(8)] for d in (0, 1)]      # index 0: with dark matter
def solve(T, Mt, a3, lMD, dm=True, d1=0., d3=0.):
    """returns v', M_X, r, 1/alpha_G.  D contributes 2/3 to b_3 and b_BL above M_D."""
    x = np.array([np.ones_like(Mt) * f(np.c_[Mt, a3]) for f in T[0 if dm else 1]]); lv, l0, a1, a2, a3_, b1, b2, b3 = x; k = 1 / (2 * math.pi); D = 2/3 * k if dm else 0.
    # 1/alpha_i(M) = a_i - b_i k (l - l0) - D * max(l, l0) part; D part measured from max(lMD, l?) : total logs l - lMD, the piece below l0 also counts (1/alpha_3 at l0 without D)
    c = 1 / (12 * math.pi); s1 = a1 + (b1 * k) * l0 + D * lMD + 8 * c + d1; s2 = a2 + b2 * k * l0 + 6 * c; s3 = a3_ + b3 * k * l0 + D * lMD + 5 * c + d3; m1, m2, m3 = b1 * k + D, b2 * k, b3 * k + D
    # s1 - m1 l - 84 c L = s2 - m2 l = s3 - m3 l - 21 c L
    A = np.array([[m2 - m1, -84 * c * np.ones_like(m1)], [m2 - m3, -21 * c * np.ones_like(m1)]]); B = np.array([s2 - s1, s2 - s3]); det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]; l = (B[0] * A[1, 1] - A[0, 1] * B[1]) / det; Lr = (A[0, 0] * B[1] - A[1, 0] * B[0]) / det; return np.exp(lv), np.exp(l), np.exp(Lr), s2 - m2 * l
if __name__ == "__main__":
    T = tables(); O = {}; one = np.ones(1)
    print("central M_t, alpha_s; M_D scan (with dark matter):")
    for lg in (5, 6, 7, 7.3, 8, 9, 10, 11, 12): v, M, r, a = solve(T, 172.6 * one, .118 * one, np.array([lg * math.log(10)])); print(f"  M_D 1e{lg}: v' {v[0]:.1e} M_X {M[0]:.1e} r {r[0]:.2f} 1/alpha {a[0]:.1f} tau_p {tau_p(M[0], a[0]):.1e}")
    v, M, r, a = solve(T, 172.6 * one, .118 * one, np.array([30.]), dm=False); print(f"  no dark matter: v' {v[0]:.1e} M_X {M[0]:.1e} r {r[0]:.2f} tau_p {tau_p(M[0], a[0]):.1e}")
    rng = np.random.default_rng(0); n = 400000
    for s in (0., .5, 1., 2.):
        Mt = np.clip(rng.normal(172.6, math.hypot(.27, .2), n), MT[0], MT[-1]); a3 = np.clip(rng.normal(.118, .0009, n), AS[0], AS[-1]); lMD = rng.uniform(math.log(1e4), math.log(1e15), n)
        v, M, r, a = solve(T, Mt, a3, lMD, True, rng.normal(0, 1, n) * s, rng.normal(0, 1, n) * s); ok = np.isfinite(v) & (r < 2) & (r > 1/8) & (np.exp(lMD) < M); tp = np.where(ok, tau_p(np.where(ok, M, 1e16), np.where(ok, a, 40.)), 0); MD = np.exp(lMD); alive = ok & (tp > 2.4e34)
        # approximate T_max/M_D from a table in M_D, M_X
        idx = np.where(alive)[0][:60000]; Tm = np.array([MD[i] / xmin(MD[i], M[i]) for i in idx]); A = Tm > np.maximum(1e5, MN * v[idx] / V0); Bc = MD[idx] > 3e9 * (M[idx] / 1e16)**.8 * 11**1.2; q = lambda S: [float(x) for x in np.percentile(S, [5, 16, 50, 84, 95])] if len(S) > 20 else None
        O[str(s)] = dict(unify=float(ok.mean()), alive=float(alive.mean()), A=float(A.mean()), B=float(Bc.mean()), tauA=q(tp[idx][A]), tauB=q(tp[idx][Bc]), vA=q(v[idx][A]), rA=q(r[idx][A]), MtA=q(Mt[idx][A]), HK_A=float((tp[idx][A] < 1.3e35).mean()) if A.any() else None, HK_B=float((tp[idx][Bc] < 1.3e35).mean()) if Bc.any() else None); print("extra thresholds", s, {k: ([f"{x:.3g}" for x in z] if isinstance(z, list) else z and round(z, 4)) for k, z in O[str(s)].items()})
        v, M, r, a = solve(T, Mt, a3, np.full(n, 30.), False, rng.normal(0, 1, n) * s, rng.normal(0, 1, n) * s); ok = np.isfinite(v) & (r < 2) & (r > 1/8); tp = tau_p(M[ok], a[ok]); O[str(s)]["noDM"] = dict(unify=float(ok.mean()), tau=q(tp), HK=float(((tp > 2.4e34) & (tp < 1.3e35)).mean()), excluded=float((tp < 2.4e34).mean())); print("     no dark matter:", {k: ([f"{x:.2g}" for x in z] if isinstance(z, list) else round(z, 3)) for k, z in O[str(s)]["noDM"].items()})
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13019_thresholds.json"), "w"), indent=1)
