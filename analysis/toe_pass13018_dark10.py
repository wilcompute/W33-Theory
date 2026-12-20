"""Pass 13018, part 3.  Dark matter from ONE extra 10 (arXiv:2407.01696): (1,2,2)_0 at M_L = 1.1 TeV (higgsino-like thermal mass), coloured half D (3,1,1) at M_D.  Odd under a Z2, so it does not mix with families.
 b (Standard Model): doublets  b_Y (g') +2/3, b_2 +2/3 ; D: g'  +4/9, b_3 +2/3.   Left-right: doublets b_2L, b_2R +2/3 ; D: b_3 +2/3, b_BL(GUT norm.) +2/3.
 For each M_t and alpha_s: the M_D that gives exact one-step unification, then v', M_U, proton lifetime (2506.20708 normalisation), second neutrino mass scale 0.4 y_c v^2/v'."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from toe_pass13018_dark import world, proton, P16, ROOT
W0 = world()
def run(Mt, MD, a3=.118, ML=1100., D=(0, 0, 0)):
    G = dict(W0); b = G["beta_sm"]; off = G["OFF3"]; tl, td = math.log(ML / (Mt - off)), math.log(MD / (Mt - off))
    def f(t, y):
        d = np.array(b(*y), float)
        if t > tl: d[0] += 2/3 * y[0]**3 / P16; d[1] += 2/3 * y[1]**3 / P16
        if t > td: d[0] += 4/9 * y[0]**3 / P16; d[2] += 2/3 * y[2]**3 / P16
        return d
    s = solve_ivp(f, (0, 34), G["initial"](Mt, a3=a3), rtol=1e-8, atol=1e-11, dense_output=True, max_step=.5).sol
    import types
    glob = G["vprime"].__globals__; old = glob["traj"]; glob["traj"] = lambda m, a: s
    try: v = G["vprime"](Mt, 0., a3)
    finally: glob["traj"] = old
    if v is None: return None
    g = s(v)[1]; tw = v + math.log(g / math.sqrt(2)); gY, g2, g3, _, _ = s(tw); p = lambda x: 8 * math.pi**2 / x**2; y = np.array([5/2 * (3/5 * p(gY) - 3/5 * p(g2) + 1/10), p(g2), p(g2), p(g3)]); bb = np.array(G["b0"], float) + np.array([0, 2/3, 2/3, 0]); B0 = G["B0"]
    rhs = lambda u, y: -(bb + (np.array([2/3, 0, 0, 2/3]) if tw + u > td else 0.) + B0 @ (1 / y) / 2); ev = lambda u, y: y[1] - y[3]; ev.terminal = True; q = solve_ivp(rhs, (0, 32), y, rtol=1e-8, atol=1e-8, events=ev, max_step=.3)
    if not len(q.t_events[0]): return None
    e = q.y_events[0][0]; return dict(MD=MD, v=math.exp(v) * (Mt - off), mismatch=(e[0] - e[1]) / 2 / math.pi, MU=math.exp(tw + q.t_events[0][0]) * (Mt - off), aU=e[1] / 2 / math.pi)
def solve(Mt, a3):
    L = [r for r in (run(Mt, 10**x, a3) for x in np.linspace(4, 15, 12)) if r]
    for a, b in zip(L, L[1:]):
        if a["mismatch"] * b["mismatch"] < 0:
            lo, hi = math.log(a["MD"]), math.log(b["MD"])
            for _ in range(12):
                m = .5 * (lo + hi); r = run(Mt, math.exp(m), a3)
                if r["mismatch"] * a["mismatch"] > 0: lo = m
                else: hi = m
            return r, L
    return None, L
if __name__ == "__main__":
    O = []; yc = .001700
    for a3 in (.1171, .118, .1189):
        for Mt in (172.06, 172.33, 172.6, 172.87, 173.14):
            r, L = solve(Mt, a3); z = dict(Mt=Mt, a3=a3, sol=r, scan=[(q["MD"], q["mismatch"], q["v"], q["MU"]) for q in L]); O.append(z)
            print(f"alpha_s {a3} M_t {Mt}:", "no exact unification; mismatch %.1f .. %.1f, v' %.1e" % (L[0]["mismatch"], L[-1]["mismatch"], L[-1]["v"]) if r is None else f"M_D {r['MD']:.1e} v' {r['v']:.1e} M_U {r['MU']:.1e} 1/alpha_U {r['aU']:.1f} tau_p {proton(r['MU'], r['aU']):.1e} yr, m_nu2 scale {.4 * yc / 1.7 * 174.**2 / r['v'] * 1e12 / 1.25:.0f} meV")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13018_dark10.json"), "w"), indent=1)
