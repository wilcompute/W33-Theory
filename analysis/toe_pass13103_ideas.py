"""Pass 13103. (a) charges of the aligned model with left-right parity: texture and anomalies; (b) size of the step from radiative breaking along the conic; (c) M_KK for explicit homogeneous geometries."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def texture(eps=math.exp(-6.25)):
    """Z12: S = 6,8,10, partners -(3,4,5): entry ij has weight eps^((i+j)/2), i,j = 0,1,2.  Fitted entries of M_D/(r M1) from u_only.json"""
    fit = {"12": .247, "13": .0105, "23": .0010, "33": .00085}; w = {"12": .5, "13": 1, "23": 1.5, "33": 2}; return {k: dict(charge=eps**w[k], fit=fit[k], ratio=fit[k] / eps**w[k]) for k in w}
def anomalies(q=(3, 4, 5), X=8, N=12):
    s = sum(q); S = [2 * x for x in q]; return dict(colour=(2 * s + s + s - 2 * s - 2 * s) % N, weak=(3 * s + s - 2 * s) % N, gravity=(6 * s + 6 * s + 2 * s + 2 * s - 6 * s - 6 * s - 4 * s + sum(S) + X) % N, gravity_needed_mod=N // 2)
def logs(k, n, g=0.):
    """ln(start/S) where the squared mass of S turns negative; n coloured or weak copies; Yukawa coupling runs, constant gauge coupling g with Casimir 4/3"""
    c = 8 * math.pi**2
    def f(l, y): K, S, D = y; X = K * (S + 2 * D); return [-K * (2 * (n + 2) * K - 16 / 3 * g * g * 1.) / c, -n * X / c, -X / c]
    e = lambda l, y: y[1]; e.terminal = True; s = solve_ivp(f, (0, 3000), [k * k, 1., 1.], events=e, rtol=1e-9); return float(s.t_events[0][0]) if len(s.t_events[0]) else None
def geometry(alpha_inv=(42.1, 46.4), MX=(1.53e16, 1.38e16)):
    """1/l = alpha M_P/sqrt(4 pi), l^4 = V_S, V_B = l^6.  mass*l of the first gauge-boson excitation and of the lightest vector charged under the flux"""
    G = {"T4 square": (2 * math.pi, None), "P1xP1": (math.sqrt(2) * math.sqrt(4 * math.pi), math.sqrt(4 * math.pi)), "P2": (math.sqrt(12) * (math.pi**2 / 2)**.25, None)}; o = []
    for a, m in zip(alpha_inv, MX):
        L = 2.435e18 / a / math.sqrt(4 * math.pi)
        for k, (x, y) in G.items(): o.append(dict(space=k, alpha_inv=a, M_KK=x * L, over_MX=x * L / m, G_off=(x * L / m)**2, stretch=x * L / m * 1., charged=y and y * L, charged_over_MX=y and y * L / m))
    return o
if __name__ == "__main__":
    o = dict(texture=texture(), anomalies=anomalies(), size={f"n={n}": {f"k={k}": logs(k, n, .55) for k in (.6, .8, 1., 1.5, 3.)} for n in (3, 5, 8)}, kappa={n: {str(g): (brentq(lambda k: logs(k, n, g) - 6.25, .3, 6) if logs(6, n, g) < 6.25 else None) for g in (0., .55)} for n in (3, 5, 8)}, geometry=geometry())
    for k, v in o.items(): print(k, v)
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13103_ideas.json"), "w"), indent=1)
