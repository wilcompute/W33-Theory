"""Pass 13131a: why should the count of 13130 balance?
Take the whole history: TOTAL = (events) - N1 + 9 N2 - 16 N3 + 8 N4, all pairs with 0..3 events in between (Benincasa-Dowker action).  Principle: keep the order, let only the NUMBER of events vary; the total must not care (stationary).
 indifferent : add events in a bump (size a -> a(1+eps b)); d total/d eps against 2 int a^4 B b, B=-R/2 the local imbalance.  Zero for the event ruler only.
 grow : as a rule of growth: each new layer gets the number of events that balances its own past count.  Past = record ruler sqrt(eta) up to eta=1; smooth theory: size goes on as a straight line, 1+(eta-1)/2."""
import json, numpy as np
from toe_pass13130_count import balance

J = lambda t: (1 + t) / 2
E = lambda t: np.sqrt(np.maximum(t, 0))
GRID = 420
b = lambda t: np.exp(-((t - 1.7) / .3)**2)


def total(a, eps, rho, lo=.8, hi=3., n=22):
    x, w = np.polynomial.legendre.leggauss(n); q = lambda t: (a(t) * (1 + eps * b(t)))**4; T = (hi - lo) / 2 * x + (hi + lo) / 2; return float(sum(ww * (hi - lo) / 2 * q(t) * balance(q, t, rho, GRID) for t, ww in zip(T, w)))


def grow(rho, step, end=2.):
    ts = list(np.linspace(0, 1, 201)); v = [float(E(np.array(t))) for t in ts]; out = []
    while ts[-1] < end - 1e-9:
        t = ts[-1] + step; g = lambda y: balance(lambda s: np.interp(s, ts + [t], v + [y])**4, t, rho, GRID); y0 = v[-1]; y1 = y0 * (1 + step / 2); f0, f1 = g(y0), g(y1)
        for _ in range(6):
            if abs(f1 - f0) < 1e-14: break
            y0, y1, f0 = y1, y1 - f1 * (y1 - y0) / (f1 - f0), f1; f1 = g(y1)
            if abs(y1 - y0) < 1e-6: break
        ts.append(t); v.append(float(y1)); out.append([t, float(y1), 1 + (t - 1) / 2, float(E(t))])
        if not 0 < y1 < 50: break
    return out


if __name__ == "__main__":
    out = dict(indifferent=[], grow={})
    for n, a, B in (("event ruler", J, lambda t: 0 * t), ("record ruler", E, lambda t: .75 / t**3)):
        for rho in (3e3, 3e4): d = (total(a, .02, rho) - total(a, -.02, rho)) / .04; t = np.linspace(.8, 3, 4001); th = float(2 * (a(t)**4 * B(t) * b(t)).sum() * (t[1] - t[0])); out["indifferent"].append(dict(ruler=n, rho=rho, change=d, theory=th)); print(n, rho, flush=True, *[ "d total/d eps", round(d, 4), "theory", round(th, 4)])
    for rho, st in ((1e4, .1), (1e5, .06)): g = grow(rho, st); out["grow"][f"{rho:g},{st}"] = g; print("grow", rho, st, flush=True, *[[(round(x[0], 2), round(x[1], 3), round(x[2], 3)) for x in g][-3:]])
    json.dump(out, open("data/toe_pass13131_why.json", "w"), indent=1)
