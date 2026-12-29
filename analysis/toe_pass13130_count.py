"""Pass 13130b: the event ruler from counting alone.  Order (who can influence whom) is the same for both rulers; only the number of events differs.  13129 picked the event ruler by 'zero total curvature'.  Counting version (Benincasa-Dowker 2010):
 take an event; count in its past the events with 0,1,2,3 events in between: N1..N4.   balance = N1 - 9 N2 + 16 N3 - 8 N4 - 1   must vanish on average.
Universe filled with one plain massless field (record ruler: size sqrt(eta)); candidates: record size times F(phi).  The averages are integrals, no dice: P(xi)=1-9xi+8xi^2-4/3xi^3, xi = expected number of events in between.
 mass: the event ruler with some matter at rest added."""
import json, numpy as np, sympy as sp
G = np.polynomial.legendre.leggauss


def between(a4, e1, e0, r, u, n=8):
    """expected (density 1) events between (e1,r) and (e0,0): overlap of two balls, weighted; exact for polynomial a^4 of degree<=11"""
    T = e0 - e1; x, w = G(n); b = [e1, e1 + u / 2, e0 - u / 2, e0]; V = 0.
    for i in range(3):
        h = (b[i + 1] - b[i]) / 2; m = (b[i + 1] + b[i]) / 2
        for xx, ww in zip(x, w): t = m + h * xx; A, B = e0 - t, t - e1; ball = 4 * np.pi / 3 * (((1 + xx) * u / 4)**3 if i == 0 else ((1 - xx) * u / 4)**3) if i != 1 else np.pi * u**2 * (r * r + 2 * r * T - 3 * (A - B)**2) / (12 * np.maximum(r, 1e-300)); V = V + ww * h * a4(t) * ball
    return V


def balance(a4, e0, rho, n=400):
    """sqrt(rho) 4/sqrt6 (N1-9N2+16N3-8N4-1): tends to -R/2.   u=T-r (distance from the light cone, log grid), s=T+r"""
    x, w = G(n); lo, hi = np.log(1e-15), np.log(e0); U = np.exp((hi - lo) / 2 * x + (hi + lo) / 2)[:, None]; wu = (w * (hi - lo) / 2)[:, None] * U; q = (x + 1) / 2; y = (np.exp(12 * q) - 1) / (np.exp(12) - 1); wy = w / 2 * 12 * np.exp(12 * q) / (np.exp(12) - 1); smax = 2 * e0 - U; S = U + (smax - U) * y[None]; ws = (smax - U) * wy[None]
    T, r = (S + U) / 2, (S - U) / 2; xi = rho * between(a4, e0 - T, e0, r, U); P = (1 - 9 * xi + 8 * xi**2 - 4 / 3 * xi**3) * np.exp(-xi); I = rho * (wu * ws * .5 * 4 * np.pi * r**2 * a4(e0 - T) * P).sum(); return float(4 / 6**.5 * rho**.5 * (I - 1))


def begin():
    """isotropic universe with one plain field: event ruler size (1+eta)/2; and direction dependent ones (Kasner)"""
    e, t, x = sp.symbols("eta t x", positive=True); aE = sp.sqrt(e); phi = sp.sqrt(6) * sp.log(aE); aJ = sp.simplify((sp.cosh(phi / sp.sqrt(6)) * aE).rewrite(sp.exp)); q = sp.symbols("q", positive=True); return dict(event_size=str(sp.expand(aJ)), curvature=str(sp.simplify(6 * sp.diff(aJ, e, 2) / aJ**3)), events_since_start=str(sp.integrate(sp.expand(aJ**4), (e, 0, x)).subs(x, 1)), records_per_area="eta", kasner_event_density_power="1-4q/sqrt6 >= -1/3 > -1 for q<=sqrt(2/3): finite number of events since the start")


if __name__ == "__main__":
    P = np.polynomial.Polynomial; ev = lambda a: (lambda t: a(t)**4); U = {"record ruler": (lambda t: t**2, lambda e: .75 / e**3), "event ruler cosh(phi/sqrt6)": (ev(lambda t: (1 + t) / 2), lambda e: 0.), "other ruler: size (1+eta^2)/2": (ev(lambda t: (1 + t * t) / 2), lambda e: -3 / ((1 + e * e) / 2)**3), "other ruler: cosh(phi/2)": (ev(lambda t: np.sqrt(np.maximum(t, 1e-300)) * np.cosh(6**.5 / 4 * np.log(np.maximum(t, 1e-300)))), None), "event ruler + matter at rest (.2)": (ev(lambda t: (1 + t) / 2 + .1 * t * t), lambda e: -.6 / ((1 + e) / 2 + .1 * e * e)**3)}; out = dict(begin=begin(), rows=[])
    s = sp.symbols("s", positive=True); aq = sp.sqrt(s) * sp.cosh(sp.sqrt(6) / 4 * sp.log(s)); Rq = sp.lambdify(s, -3 * sp.diff(aq, s, 2) / aq**3)
    for n, (a4, lim) in U.items():
        for e0 in (1., 2.): lim_ = (lim or Rq)(e0); z = [balance(a4, e0, rho) for rho in (1e3, 1e4, 1e5, 1e6)]; c = balance(a4, e0, 1e5, 600); out["rows"].append(dict(ruler=n, age=e0, balance=z, finer_grid=c, minus_half_curvature=float(lim_))); print(n, e0, np.round(z, 4), "grid", round(c, 4), "-R/2 =", round(float(lim_), 4))
    print(out["begin"]); json.dump(out, open("data/toe_pass13130_count.json", "w"), indent=1)
