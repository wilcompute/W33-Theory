"""Pass 13015, part 2.  (a) all good neutrino solutions: v', m1, sum, m_ee, delta.  (b) M_t, unification mismatch and M_U against v' (complete multiplets do not change it at one loop), nu_R masses.  (c) is the down-quark arrow purely imaginary?  M_D = S + mu + (i + s_D |.|)A with s_D free.  (d) projector table of the 10."""
from toe_pass13015_nu import *
import io, contextlib
from scipy.optimize import brentq
def sol():
    R = json.load(open(os.path.join(ROOT, "data", "toe_pass13015_nu.json"))); out = []
    for k, L in R.items():
        if k == "control": continue
        Ls = leptonside(int(k[0])); Q = forms(Ls)[k[2:]]; Qn = Q / np.abs(Q).max()
        for c, p, ob, r, d, w in L:
            if c > 4: continue
            M = mnu(np.array(p), Ls, Qn); ev, V = np.linalg.eigh(M); o = np.argsort(abs(ev)); ev, V = ev[o], V[:, o]; m3 = abs(ev[2]); sc = math.sqrt(2.513e-3 / (ev[2]**2 - ev[0]**2)); z = dict(branch=k, chi2=c, delta=d, m1=abs(ev[0]) * sc * 1e3, sum=abs(ev).sum() * sc * 1e3, mee=abs(M[0, 0]) * sc * 1e3, vprime=174.**2 * Y["u"] * m3 / (2 * 1.5 * 1.25 * m3 * sc * 1e-9), p=p, mT=sorted(abs(np.linalg.eigvalsh(p[0] * np.eye(3) + p[1] * np.diag(Ls["S"]) + p[2] * Qn)))[::-1])
            if not any(abs(z["m1"] - q["m1"]) < .02 and q["branch"] == k for q in out): out.append(z)
    return out
def uni():
    src = open(os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py"), encoding="utf-8").read().split("\nbase = predict(")[0]; G = {"__name__": "x", "__file__": os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py")}
    with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
    O = []
    for v in (9e10, 2e11, 5e11, 1e12, 2e12, 1e13):
        g = lambda m: math.log(math.exp(G["vprime"](m, 0., .118)) * (m - G["OFF3"]) / v); ms = [m for m in np.linspace(170.5, 174, 60) if G["vprime"](m, 0., .118)]; m = brentq(g, ms[0], ms[-1]); e, lU, aU = G["meet"](m, G["vprime"](m, 0., .118), .118); O.append(dict(v=v, Mt=m, mismatch=e / (2 * math.pi), MU=math.exp(lU), aU=aU / 2 / math.pi, nuR2=.625 * Y["c"] * v * v / v if False else .625 * Y["c"] * v, nuR3=.625 * .51 * v))
    return O
def imag():
    O = []
    for sg in SG:
        S = S0(sg)
        def f(y): INV[:] = [1, 1]; M = herm(S + sh(y[0]), sh(y[1:4])) + y[4] * dt(sh(y[1:4])); return obsq(np.diag(S).astype(complex), M, T0)[0][[2, 3, 4, 5, 6, 7]]
        for s0 in (-1., -.3, 0., .3, 1.): b = least_squares(f, np.r_[X0, s0], x_scale="jac", max_nfev=300); J = np.linalg.pinv(b.jac.T @ b.jac); O.append((2 * b.cost, sg, float(b.x[4]), float(math.sqrt(J[4, 4]))))
    return sorted(O)
if __name__ == "__main__":
    s_ = sol(); [print({k: (round(v, 3) if isinstance(v, float) and v < 1e4 else v) for k, v in z.items() if k not in ("p",)}) for z in s_]
    u = uni(); [print(f"v' {o['v']:.0e} M_t {o['Mt']:.2f} mismatch at M_U {o['mismatch']:+.2f} (1/alpha) M_U {o['MU']:.1e} 1/alpha_U {o['aU']:.1f} nu_R2 {o['nuR2']:.1e} nu_R3 {o['nuR3']:.1e}") for o in u]
    i = imag(); print("real admixture of the arrow in M_D: chi2, signs, s_D, error", [(round(a, 2), b, round(c, 3), round(d, 3)) for a, b, c, d in i[:5]])
    json.dump(dict(sol=s_, uni=u, imag=i), open(os.path.join(ROOT, "data", "toe_pass13015_checks.json"), "w"), indent=1, default=float)
