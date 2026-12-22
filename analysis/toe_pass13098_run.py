"""Pass 13098: one-loop couplings with the fitted partner masses but only the singlet up-type partner (3,1,1)_{4/3} instead of a full 45;
and the loop mechanism for S with gauge loops."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); U = json.load(open(os.path.join(R, "research/flavour_check/u_only.json"))); U = min(U, key=lambda q: q[0])[1]["th"]; J = dict(MU=U["u"], MD=U["d"], MDelta=U["e"])
gp2 = (.534498 * .6**.5)**2; A0 = (4 * math.pi / gp2, 4 * math.pi / .55157**2, 4 * math.pi / .6052**2)
def inv(mu, vp=1e12, pairs=0):
    """pairs: extra vectorlike lepton-doublet pairs (H_L and H_R multiplets, Dirac) at v'"""
    L = lambda m: max(0, math.log(mu / max(m, vp))) / (2 * math.pi); Y = A0[0] + (19 / 6 - 3) * L(vp); a2 = A0[1] + 19 / 6 * L(vp); a3 = A0[2] + 7 * L(vp)
    for m in J["MU"]: Y -= 16 / 9 * L(m); a3 -= 2 / 3 * L(m)
    for m in J["MD"]: Y -= 4 / 9 * L(m); a3 -= 2 / 3 * L(m)
    for m in J["MDelta"]: Y -= 2 / 3 * L(m); a2 -= 2 / 3 * L(m)
    Y -= pairs * (2 / 3 + 4 / 3) * L(vp); a2 -= pairs * 2 / 3 * L(vp); return Y, a2, a3
def flat(k, g=0., x=0.):
    """as in 13097 with gauge coupling g (constant) for all charged partners and gaugino mass x (units of the initial scalar mass); Casimir 4/3 for D, D^c, 3/4 for H, Hbar"""
    c = 8 * math.pi**2
    def f(l, m):
        S, D, C, H, G = m; X = k * k * (S + D + C); Z = k * k * (S + H + G); q = 4 * g * g * x * x; return [-(3 * X + 2 * Z) / c, -(X - 4 / 3 * q) / c, -(X - 4 / 3 * q) / c, -(Z - 3 / 4 * q) / c, -(Z - 3 / 4 * q) / c]
    e = lambda l, m: m[0]; e.terminal = True; s = solve_ivp(f, (0, 200), [1.] * 5, events=e, rtol=1e-9); return float(s.t_events[0][0]) if len(s.t_events[0]) else None
if __name__ == "__main__":
    out = dict(run=[dict(mu=mu, pairs=p, inv=inv(mu, pairs=p)) for p in (0, 1, 3) for mu in (3e15, 1e16, 3e16, 1e17)], flat=[dict(k=k, g=g, x=x, ln=flat(k, g, x)) for k, g, x in ((1, 0, 0), (1, .55, .5), (1, .55, 1), (1, .55, 2), (.7, .55, 1), (.7, 0, 0))])
    for o in out["run"]: print("%.0e pairs %d" % (o["mu"], o["pairs"]), np.round(o["inv"], 1), "3/5 Y: %.1f" % (.6 * o["inv"][0]))
    for o in out["flat"]: print(o)
    json.dump(out, open(os.path.join(R, "data", "toe_pass13098_run.json"), "w"), indent=1)
