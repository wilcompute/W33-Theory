"""Pass 12997, part 6.  Lifetime of the flat flux-5 vacuum: O(4) bounce to flux 3 (and 1) through one brane wrapped on a CP1, radius mode and 4D gravity included.  Units k = M_Pl = 1; the action scales as M_Pl^2/k.
 Equations: s'' + 3 a'/a s' = V_s/12 ; a'^2 = 1 + a^2 (6 s'^2 - V)/3 ; wall: H jumps by -T/2, 12 s' jumps by dT/ds ; T = t T0 e^{-4s}.
 Action: 4 pi^2 int (a^3 V - 3 a) dr + 2 pi^2 a_w^3 T + 6 pi^2 a_max^2."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T0 = math.sqrt(1.2) * 4 * math.pi ** 2 / (5 * math.pi ** 2); q = 12.
def v(s, nu): y = math.exp(-2 * s); return y * y * (1 - 2 * y + nu * y * y)
def vs(s, nu): y = math.exp(-2 * s); return -2 * y * (2 * y - 6 * y * y + 4 * nu * y ** 3)
def rhs(nu):
    def f(r, Y): s, p, a, I, b = Y; return [p, -3 * b / a * p + vs(s, nu) / q, b, a ** 3 * v(s, nu) - 3 * a, -a * (2 * q * p * p / 2 + v(s, nu)) / 3 * 1.]
    return f
# a'' = -a (sigma'^2 + V)/3, sigma'^2 = q s'^2
def inner(si, nu, rmax):
    e = 1e-5; stop = lambda r, Y: Y[0] - .9; stop.terminal = True
    return solve_ivp(rhs(nu), (e, rmax), [si + vs(si, nu) / q * e * e / 8, vs(si, nu) / q * e / 4, e, -1.5 * e * e, 1.], rtol=1e-9, atol=1e-12, dense_output=True, events=stop, max_step=.05)
def walls(sol, t):
    def g(r): s, p, a, I, b = sol.sol(r); T = t * T0 * math.exp(-4 * s); po = p - 4 * T / q; bo = b - a * T / 2; return bo * bo - 1 - a * a * (q * po * po / 2 - v(s, 1.)) / 3
    R = np.linspace(1e-3, sol.t[-1], 1200); G = np.array([g(r) for r in R]); return [brentq(g, R[i], R[i + 1]) for i in range(len(R) - 1) if G[i] * G[i + 1] < 0]
def outer(sol, r, t):
    s, p, a, I, b = sol.sol(r); T = t * T0 * math.exp(-4 * s); Y = [s, p - 4 * T / q, a, 0., b - a * T / 2]
    up = lambda r, Y: Y[0] - 1.2; up.terminal = True; dn = lambda r, Y: Y[0] + 1.0; dn.terminal = True; cr = lambda r, Y: Y[2] - 1e-4; cr.terminal = True
    o = solve_ivp(rhs(1.), (0, 40), Y, rtol=1e-10, atol=1e-13, events=(up, dn, cr), dense_output=True, max_step=.05); return o, s, T, a, I
def label(o): return np.sign(o.y[0, -1])
def bounce(n, t):
    nu = n * n / 25; y = (6 + math.sqrt(36 - 32 * nu)) / (8 * nu); s0 = -.5 * math.log(y); best = []
    grid = s0 + np.geomspace(2e-3, -s0 + .15, 110)
    def lab(si, k):
        S = inner(si, nu, 5.); w = walls(S, t)
        if len(w) <= k: return None
        return S, w[-1 - k], outer(S, w[-1 - k], t)
    for k in range(2):
        prev = None
        for si in grid:
            L = lab(si, k)
            if L is None: prev = None; continue
            c = label(L[2][0])
            if prev and prev[1] != c:
                lo, hi = prev[0], si
                for _ in range(40):
                    m = .5 * (lo + hi); M = lab(m, k)
                    if M is None: break
                    if label(M[2][0]) == prev[1]: lo = m
                    else: hi = m
                M = lab(lo, k)
                if M:
                    o, s, T, a, I = M[2]; j = int(np.argmin(abs(o.y[0]) + abs(o.y[1]))); am = o.y[2, j]; B = 4 * math.pi ** 2 * (I + o.y[3, j]) + 2 * math.pi ** 2 * a ** 3 * T + 6 * math.pi ** 2 * am ** 2; tail = abs(o.y[0, j]) + abs(o.y[1, j])
                    if tail < 2e-2 and o.y[4, j] > .9: best.append(dict(B=float(B), s_in=float(lo), s_wall=float(s), a_wall=float(a), tail=float(tail), ap=float(o.y[4, j])))
            prev = (si, c)
    return best
if __name__ == "__main__":
    out = {}
    for n in (3, 1):
        for t in (1., .8, .6, .4) if n == 3 else (2., 1.6):   # two units needed for flux 1
            b = bounce(n, t); out[f"{n}_{t}"] = b; print("to flux", n, "tension/extremal(one unit)", t, [{k: round(x, 4) for k, x in z.items()} for z in b], flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12997_decay.json"), "w"), indent=1)
