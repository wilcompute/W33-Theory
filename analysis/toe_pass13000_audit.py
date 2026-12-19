"""Pass 13000, parts 1-2.  Audit: every standard quark flavour observable in one fit.  Added to Pass 12999: |Vtd/Vts| and |Vts| from B mixing, epsilon_K, and PDG 2026 lattice mass ratios with small errors.
 Then a fixed list of candidate second relations for version 12, with the number of trials counted."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2, norm
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12999_triangle as T, toe_pass12997_loops as L, toe_pass12996_sizes as S
from toe_pass12995_real import delta
r0 = T.r0; OBS = ["Vus", "Vcb", "Vub", "gamma", "sin2b", "alpha", "Vtd/Vts", "Vts", "epsK"]
def eps(V):   # arXiv:1911.06822 form, inputs kappa .94, C 3.635e4, B_K .7625, eta_tt .55, S(x_t) 2.31, eta_ut S(x_c,x_t) -> .402*1.983e-3
    vcb = abs(V[1, 2]) / r0; lam = abs(V[0, 1]); z = -V[0, 0] * V[0, 2].conj() / (V[1, 0] * V[1, 2].conj()); return .94 * 3.635e4 * .7625 * vcb ** 2 * lam ** 2 * abs(z.imag) * (vcb ** 2 * (1 - z.real) * .55 * 2.31 + .402 * 1.983e-3)
def ck(V): a = abs(V); return np.r_[T.ck(V, T.G["LHCb"]), (a[2, 0] / a[2, 1] - .207) / .0032, (a[2, 1] / r0 - .0415) / .0009, np.log(eps(V) / 2.228e-3) / .05]
MS = dict(mc_mu=(502, .05), ms_md=(20.07, .018), mb_ms=(53.95 / r0, .018)); print("targets at v': mb/ms %.2f (was 50), ms/md 20.07 (was 20.2), mc/mu 502 (was 600)" % (53.95 / r0)); IDX = {"mc_mu": (4, 600, .2), "ms_md": (7, 20.2, .05), "mb_ms": (8, 50, .04)}
def masses(r):
    r = r.copy()
    for k, (j, v, e) in IDX.items(): r[j] = (r[j] * e + math.log(v / MS[k][0])) / MS[k][1]
    return r
def build(a, fr, extra=None):
    def f(u, full=False):
        r, V, nu = T.full(u[:13], a, u[13] if fr else 0.); q = np.r_[ck(V), masses(r)[4:]]
        if extra is not None: q = np.r_[q, extra(u) / .002]
        return (q, V, nu) if full else q
    return f
def solve(f, z0, n=(40, 20)): b = least_squares(f, z0, x_scale="jac", max_nfev=n[0], diff_step=1e-5); return least_squares(f, b.x, x_scale="jac", max_nfev=n[1], diff_step=1e-4)
REL = {  # fixed before running; u = th12, th23, f, ln u1..u3, ln d(pair), ln d3, ln nu ratios (2), ln lepton 1..3, eq = ln d1/d2
    "th12 = 2 th23": lambda u: u[0] - 2 * u[1], "f^2 = 1/2": lambda u: u[2] ** 2 - .5, "d1/d2 = cos th12": lambda u: u[13] - math.log(math.cos(u[0])), "d1/d2 = cos^2 th12": lambda u: u[13] - 2 * math.log(math.cos(u[0])),
    "sin th23 = sin^2 th12": lambda u: math.sin(u[1]) - math.sin(u[0]) ** 2, "ln u equally spaced": lambda u: u[3] + u[5] - 2 * u[4], "ln lepton equally spaced": lambda u: u[10] + u[12] - 2 * u[11], "d1 = d2": lambda u: u[13],
    "u1/u2 = (e1/e2)^(4/3)": lambda u: (u[3] - u[4]) - 4 / 3 * (u[10] - u[11]), "e2/e3 = (u2/u3)^(1/3)": lambda u: (u[11] - u[12]) - (u[4] - u[5]) / 3, "nu2/nu1 = u-type root": lambda u: u[8] - (u[3] - u[4]) / 5, "th12 = 26.57 (tan = 1/2)": lambda u: math.tan(u[0]) - .5}
if __name__ == "__main__":
    P = json.load(open(os.path.join(ROOT, "data", "toe_pass12998_patterns.json"))); out = {}
    sys.path.insert(0, os.path.join(ROOT, "research", "coherent_pencil_20261218")); from inverse import mixing
    b = least_squares(lambda p: ck(mixing(*p[:3], delta=p[3])), [.225, .0407 * r0, .0039 * r0, 1.15], x_scale=[.001, .001, .0001, .05]); V = mixing(*b.x[:3], delta=b.x[3]); sm = 2 * b.cost; out["SM"] = dict(chi2=sm, dof=5, p=float(chi2.sf(sm, 5)), angles=T.tri(V), eps=eps(V)); print(f"free CKM: chi2 {sm:.2f}/5 p {chi2.sf(sm,5):.3f}", np.round(T.tri(V), 2), dict(zip(OBS, np.round(b.fun, 1))), "eps %.2e" % eps(V), flush=True)
    for i in (12, 4):
        for fr in (1, 0):
            f = build(S.args(i), fr); b = solve(f, np.array(P[f"{i}_1_{'eq' if fr else 'none'}"]["z"])); q, V, (U, m, o) = f(b.x, True); n = 9 - fr; k = 1e3 * np.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)); C = np.linalg.pinv(b.jac.T @ b.jac)
            out[f"{i}_{fr}"] = dict(chi2=2 * b.cost, dof=n, p=float(chi2.sf(2 * b.cost, n)), excess=2 * b.cost - sm, p_excess=float(chi2.sf(2 * b.cost - sm, n - 5)), angles=T.tri(V), pulls=dict(zip(OBS + L.NAM[4:], q.tolist())), x=b.x.tolist(), err=np.sqrt(np.diag(C)).tolist(), delta=float(delta(U, o)), sum=float(k * m.sum())); print(f"version {i} equal sizes {'free' if fr else 'imposed'}: chi2 {2*b.cost:.2f}/{n} p {chi2.sf(2*b.cost,n):.4f} | over free CKM {2*b.cost-sm:.2f}/{n-5} p {chi2.sf(2*b.cost-sm,n-5):.4f}", np.round(T.tri(V), 2), {a_: round(v, 1) for a_, v in out[f"{i}_{fr}"]["pulls"].items() if abs(v) > 1}, f"delta {delta(U,o):.1f}", flush=True)
            if i == 12 and fr == 1:
                R = {}
                for nm, g in REL.items():
                    J = np.array([(g(b.x + h) - g(b.x - h)) / 2e-5 for h in 1e-5 * np.eye(14)]); s = math.sqrt(J @ C @ J); R[nm] = dict(miss=float(g(b.x)), err=s, pull=float(g(b.x) / s))
                ps = sorted((abs(v["pull"]), k) for k, v in R.items()); out["relations"] = R; print("   relations (miss/err):", [(k, round(R[k]["pull"], 2), "err %.3f" % R[k]["err"]) for _, k in ps], flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13000_audit.json"), "w"), indent=1, default=float)
