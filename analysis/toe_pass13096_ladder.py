"""Pass 13096: a relativistic tower of fermion masses with step 2 pi.  Ladder gap equation (Landau gauge, x = p^2):
(x^2 M')' + a x M/(x + M^2) = 0, a = alpha/(4 alpha_c); UV condition (x M)' = 0 at x = Lambda^2.  Asymptotic step ln(m_n/m_{n+1}) = pi/sqrt(alpha/alpha_c - 1).
Exact nonlinear solution: M(0) = 1 once; every zero of the UV condition is one level."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def levels(r, n=5):   # t = ln x;  M'' + M' + a M x/(x + M^2) = 0
    a = r / 4; step = math.pi / math.sqrt(r - 1); t0 = -16.; tmax = 2 * (n + 1.5) * step
    f = lambda t, u: [u[1], -u[1] - a * u[0] * math.exp(t) / (math.exp(t) + u[0]**2)]
    ev = lambda t, u: u[0] + u[1]; s = solve_ivp(f, (t0, tmax), [1., -a * math.exp(t0) / 2], events=ev, rtol=1e-11, atol=1e-30, method="DOP853"); return s.t_events[0] / 2          # ln(Lambda/m_n)
if __name__ == "__main__":
    out = []
    for r in (1.25, 1.2, 1.3, 2.0):
        z = levels(r); d = np.diff(z); out.append(dict(ratio=r, asymptotic=math.pi / math.sqrt(r - 1), ln_cut_over_m=z.tolist(), steps=d.tolist())); print(r, "asymptotic %.4f" % out[-1]["asymptotic"], "first level %.3f" % z[0], "steps", np.round(d, 4))
    g = lambda s: 1 + (math.pi / s)**2; lo, hi = g(6.292), g(6.242); print("alpha/alpha_c for step 6.267 +- 0.025: %.4f to %.4f" % (lo, hi)); out.append(dict(window=[lo, hi]))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13096_ladder.json"), "w"), indent=1)
