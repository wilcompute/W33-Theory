"""Pass 12998, part 1.  With one-loop running (Pass 12997), which of the two imposed patterns costs the fit: equal down sizes at points 1 and 2, or the right angle at point 2?  Each is released in turn.  eq = ln(d1/d2); turn in degrees."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L, toe_pass12996_sizes as S
from toe_pass12995_real import delta
R = json.load(open(os.path.join(ROOT, "data", "toe_pass12997_refit.json"))); out = {}
def fit(a, z0, x0, lam, on, free):
    def un(u): e = dict(zip(free, u[13:])); return u[:13], (a[0], a[1], a[2], a[3] + e.get("turn", 0.)), e.get("eq", 0.)
    f = lambda u: (lambda z, b, q: L.res(z, b, None, x0, lam, on, eq=q))(*un(u)); r = least_squares(f, np.r_[z0, [.01] * len(free)], x_scale="jac", max_nfev=60, diff_step=1e-5); r = least_squares(f, r.x, x_scale="jac", max_nfev=30, diff_step=1e-4)
    er = np.sqrt(np.diag(np.linalg.pinv(r.jac.T @ r.jac)))[13:]; z, b, q = un(r.x); U, m, o = L.res(z, b, None, x0, lam, on, True, eq=q)[4]; k = 1e3 * np.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)); return r, er, [float(v) for v in (delta(U, o), k * m.sum(), k * abs((U[0] ** 2 * m).sum()))]
if __name__ == "__main__":
    for i in (12, 4):
        a = S.args(i)
        for x0, on in ((.6, 0.), (.6, 1.)):
            for free in ((), ("eq",), ("turn",), ("eq", "turn")):
                r, er, p = fit(a, np.array(R[f"{i}_0.6_6.0e+16_{on:.0f}"]["z"]), x0, 6e16, on, free); v = {n: (float(x * (180 / math.pi if n == "turn" else 1)), float(e * (180 / math.pi if n == "turn" else 1))) for n, x, e in zip(free, r.x[13:], er)}
                out[f"{i}_{on:.0f}_{'+'.join(free) or 'none'}"] = dict(chi2=2 * r.cost, dof=4 - len(free), released=v, pred=p, z=r.x.tolist(), pulls=dict(zip(L.NAM, r.fun.tolist()))); print(i, "loops", int(on), "released", free, f"chi2 {2*r.cost:.2f}/{4-len(free)}", {n: (round(q[0], 3), round(q[1], 3)) for n, q in v.items()}, "delta sum mbb", np.round(p, 2), {n: round(float(q), 1) for n, q in zip(L.NAM, r.fun) if abs(q) > 1}, flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12998_patterns.json"), "w"), indent=1)
