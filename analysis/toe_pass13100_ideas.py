"""Pass 13100.  (a) slopes of ln|Phi| along a long torus: (2 pi / 12) x integer.  (b) down partners on the fibres y_P = 0.  (c) light adjoints and unification."""
import json, math, os
import numpy as np
import toe_pass13099_long as G, toe_pass13099_masses as M, toe_pass13098_run as C
def slopes(n=40, T=60.):
    out = []; t = 1j * T
    for s in range(n):
        r = np.random.default_rng(s); x, a, y = G.pts(r, 2, t), G.pts(r, 4, t), G.pts(r, 3, t); cx, ca, cy = np.exp(r.normal(0, 1, 3))
        def L(b): X, A, Y = cx * G.sec(b, t, x), ca * G.sec(b, t, a), cy * G.sec(b, t, y); return .5 * math.log(M.area(A, Y * Y - X**3 - A * X))
        for u in np.linspace(-.47, .47, 40):
            z = .3 + 1j * u * T; h = .5; p, q, w = L(z - 1j * h), L(z), L(z + 1j * h)
            if abs(p + w - 2 * q) < 1e-6: out.append((w - p) / (2 * h) * 12 / (2 * math.pi))
    out = np.array(out); return dict(points=len(out), max_distance_to_integer=float(abs(out - np.round(out)).max()), frac_within_002=float((abs(out - np.round(out)) < .02).mean()), values=sorted({int(k) for k in np.round(out)}))
def fibre():
    """degree-0 bundles on the elliptic fibre as points of the group (order-2 point p): h0 = 1 iff the point is 0.  a = P|_F, spin twist N with 2N = 0"""
    r = {}
    for name, a in (("2P = O, y_P = 0", (1, 2)), ("generic", (1, 5))):
        from fractions import Fraction as Q
        A = Q(*a); r[name] = {str(N): dict(D=int((N + A) % 1 == 0), Dc=int((N - A) % 1 == 0), doublets=int(N % 1 == 0)) for N in (Q(0), Q(1, 2))}
    return r
def unify(kind):
    """two copies of light adjoints (8,1,1)+(1,3,1)+(1,1,3) at one mass; exact unification at one scale M with no other threshold: solve for m, M, 1/alpha"""
    X, LQ, g = np.array([26 / 3, 6, 4]), np.array([8 / 3, 0, 1]), np.array([5 / 3, 1, 1]); T = np.array([2., 2., 3.]) * 2 * (2 / 3 if kind == "fermions" else 1.); res = []
    for lm in np.linspace(12.1, 16, 40):
        mu = 3e16; A = np.array(C.inv(mu)) - T * math.log(mu / 10**lm) / (2 * math.pi); k = 12 * math.pi; q = np.linalg.solve(np.c_[g, -21 * X / k, -21 * LQ / k], A + (X + LQ) / k); res.append((lm, q[0], math.log10(mu) - q[1] / math.log(10), math.log10(mu) - q[2] / math.log(10)))
    r = np.array(res); d = r[:, 2] - r[:, 3]; i = int(np.argmin(abs(d))); show = {("%.1f" % a[0]): [round(float(v), 2) for v in a[1:]] for a in r[::6]}; return dict(best=dict(log_m=r[i, 0], alpha_inv=r[i, 1], log_MX=r[i, 2], log_MLQ=r[i, 3]), table=show)
if __name__ == "__main__":
    o = dict(slopes=slopes(), fibre=fibre(), unify={k: unify(k) for k in ("fermions", "superfields")}); [print(k, v) for k, v in o.items()]; json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13100_ideas.json"), "w"), indent=1, default=float)
