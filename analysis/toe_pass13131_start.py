"""Pass 13131d: does 'a beginning with events but no room for records' (13130) survive light, matter, curved space and unequal growth?   8 pi G=1.
Equal growth, event ruler size A, field psi=chi/A with weight 1/6:  chi''=-k chi,  A''=-k A + M/6 (M = matter at rest),  A'^2-chi'^2/6+k(A^2-chi^2/6)=rad/3+M A/3.  Records per area = A^2-chi^2/6.
Go back from today to records=0: size of the event ruler there, and events since then.   unequal: Kasner, exact exponents."""
import json, numpy as np, sympy as sp
from scipy.integrate import solve_ivp


def back(chi0, rad, M, k, A0=1.):
    """today A0, chi0; field speed s chosen, A' from the constraint; run back to records=0"""
    s = -.8; d = s * s / 6 - k * (A0**2 - chi0**2 / 6) + rad / 3 + M * A0 / 3
    if d <= 0: return None
    f = lambda t, y: [y[1], -k * y[0] + M / 6, y[3], -k * y[2], y[0]**4]; ev = lambda t, y: y[0]**2 - y[2]**2 / 6 if t < 0 else 1.; ev.terminal = True; r = solve_ivp(f, (0, -50), [A0, d**.5, chi0, s, 0.], events=ev, rtol=1e-10, atol=1e-12, max_step=.01); y = r.y[:, -1]; c = lambda y: y[1]**2 - y[3]**2 / 6 + k * (y[0]**2 - y[2]**2 / 6) - rad / 3 - M * y[0] / 3
    return dict(field=chi0, light=rad, matter=M, curvature=k, found=bool(r.status == 1), size_at_start=float(y[0]), slope_of_records_at_start=float(2 * y[0] * y[1] - y[2] * y[3] / 3), events_since=float(-y[4]), constraint_error=float(c(y)))


def kasner():
    q, u = sp.symbols("q u", positive=True); lin = sp.Rational(1, 3) - q / sp.sqrt(6); vol = 1 - 4 * q / sp.sqrt(6) + 1; out = []
    for v in (sp.sqrt(sp.Rational(2, 3)), .8, .5, 0): out.append(dict(field_strength=float(v), size_power=round(float(lin.subs(q, v)), 4), events_power=round(float(vol.subs(q, v)), 4)))
    return out


if __name__ == "__main__":
    rows = [back(*x) for x in ((1., 0, 0, 0), (1., .5, 0, 0), (1., .5, .5, 0), (1., .5, .5, .3), (1., .5, .5, -.3), (.2, .5, .5, 0))]; r = np.random.default_rng(0); many = [back(r.uniform(-2.3, 2.3), *r.uniform(0, 2, 2), r.uniform(-.3, .3)) for _ in range(300)]; many = [m for m in many if m and m["found"]]
    out = dict(rows=rows, random_worlds=len(many), smallest_size=min(m["size_at_start"] for m in many), quantiles=np.quantile([m["size_at_start"] for m in many], (.05, .5, .95)).tolist(), smallest_record_slope=min(m["slope_of_records_at_start"] for m in many), worst_constraint=max(abs(m["constraint_error"]) for m in many), unequal=kasner()); json.dump(out, open("data/toe_pass13131_start.json", "w"), indent=1); print(json.dumps(out, indent=0))
