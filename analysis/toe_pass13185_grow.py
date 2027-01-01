"""Pass 13185 C: can the size of the circle drive fast growth?  balance of 13184 in the frame with fixed gravity: V = C/R0^4 (r^-6 - 5 r^-2 + 4 r^-1), r = R/R0, field phi = sqrt(3/2) ln r in units of M_P.
 start near the top with a displacement H/(2 pi) and below; count e-folds down to the stable size."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
k = np.sqrt(1.5); v = lambda f: np.exp(-6 * f / k) - 5 * np.exp(-2 * f / k) + 4 * np.exp(-f / k); dv = lambda f: (-6 * np.exp(-6 * f / k) + 10 * np.exp(-2 * f / k) - 4 * np.exp(-f / k)) / k; d2 = lambda f: (36 * np.exp(-6 * f / k) - 20 * np.exp(-2 * f / k) + 4 * np.exp(-f / k)) / k ** 2
def folds(x):                                                            # equation in e-folds: f'' + (3 - f'^2/2)(f' + v'/v) = 0
    e = lambda N, y: y[0] - .05; e.terminal = True; o = solve_ivp(lambda N, y: [y[1], -(3 - y[1] ** 2 / 2) * (y[1] + dv(y[0]) / v(y[0]))], (0, 500), [top - x, 0], events=e, rtol=1e-9, atol=1e-12); end = next((n for n, y in zip(o.t, o.y[1]) if y * y / 2 > 1), o.t[-1]); return dict(displacement=x, folds_of_growth=float(end), finished=bool(o.t_events[0].size), ok=bool(o.success))
top = brentq(dv, .3, 3)
if __name__ == "__main__":
    c = json.load(open("../data/toe_pass13184_tension.json"))["12,8"]["C"]; iR = 3.12e17; MP = 2.435e18; V = c * iR ** 4 * v(top); H = np.sqrt(V / 3) / MP; eta = d2(top) / v(top); o = dict(size_at_top=float(np.exp(top / k)), eta=float(eta), tilt_from_this_field=float(1 + 2 * eta), scale_GeV=float(V ** .25), H_GeV=float(H), H_allowed_GeV=5e13, runs=[folds(x) for x in (.3, .1, H / 2 / np.pi / MP, 1e-5, 1e-8)], folds_needed_for_magnetic_charges=float(np.log(1e26) / 3), growth_rate_of_shift=float((-3 + np.sqrt(9 - 12 * eta)) / 2)); print(json.dumps(o)); json.dump(o, open("../data/toe_pass13185_grow.json", "w"), indent=1)
