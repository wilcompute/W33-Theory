"""Pass 13018, part 2.  Dark matter from the triplets of an extra real 45 (or three-plet with a Z2): a Majorana weak triplet chi_L = (1,3,1)_0, thermal mass 2.7-2.9 TeV, parity partner chi_R = (1,1,3)_0.
 Effects: b_2 -> b_2 + 4/3 above M_chi.  (a) quartic coupling -> parity scale v' for given M_t;  (b) unification mismatch at M_U;  options for chi_R: at v' (parity), at M_chi (singlet under the Standard Model apart from W_R).
 Two-loop Standard Model running of Pass 12976 plus the one-loop triplet term; one-loop threshold of the quartic."""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P16 = 16 * math.pi**2
src = open(os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py"), encoding="utf-8").read().split("\nbase = predict(")[0]
def world(Mchi=None, nL=1, nc=0, bc=(0., 0., 0.)):
    """Mchi: triplet mass (GeV); extra multiplets can be given as bc = (b_Y', b_2, b_3) from Mchi"""
    G = {"__name__": "x", "__file__": os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py")}
    with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
    beta = G["beta_sm"]; init = G["initial"]; off = G["OFF3"]; cache = {}
    def traj(Mt, a3):
        k = (round(Mt, 7), a3)
        if k not in cache:
            tx = math.log(Mchi / (Mt - off)) if Mchi else 99.
            def f(t, y):
                d = np.array(beta(*y), float)
                if t > tx: d[1] += (4/3 * nL + bc[1]) * y[1]**3 / P16; d[0] += bc[0] * y[0]**3 / P16; d[2] += bc[2] * y[2]**3 / P16
                return d
            cache[k] = solve_ivp(f, (0, 34), init(Mt, a3=a3), rtol=1e-9, atol=1e-12, dense_output=True, max_step=.5).sol
        return cache[k]
    G["traj"] = traj
    if Mchi: G["b0"] = np.array(G["b0"], float); G["b0"][1] += 4/3 * nL + bc[1]; G["b0"][2] += 4/3 * nL + bc[1]; G["b0"][3] += bc[2]
    return G
def row(G, Mt, a3=.118):
    v = G["vprime"](Mt, 0., a3)
    if v is None: return None
    try: e, lU, aU = G["meet"](Mt, v, a3)
    except Exception: return dict(Mt=Mt, v=math.exp(v) * (Mt - G["OFF3"]), mismatch=None)
    return dict(Mt=Mt, v=math.exp(v) * (Mt - G["OFF3"]), mismatch=e / 2 / math.pi, MU=math.exp(lU), aU=aU / 2 / math.pi)
if __name__ == "__main__":
    O = {}
    for nm, kw in (("no triplet", {}), ("one triplet 2.8 TeV", dict(Mchi=2800.))):
        G = world(**kw); L = [row(G, m) for m in (172.0, 172.3, 172.6, 172.9, 173.2, 173.6, 174.)]; O[nm] = L; print(nm)
        for r in L: print("   ", None if r is None else {k: (f"{v:.3g}" if v is not None else None) for k, v in r.items()})
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13018_dark.json"), "w"), indent=1)
def octet(Mt, Mchi=2800., a3=.118, octets=1, Mr=None):
    """colour octet (8,1,1) of the same 45 at mass M_G: b_3 -> b_3 + 2.  Returns list over M_G of mismatch, M_U."""
    out = []
    for lg in np.linspace(5, 16, 23):
        MG = 10**lg; G = world(Mchi)
        beta0 = G["traj"]
        # octet below v' : rebuild the trajectory
        G2 = world(Mchi); init = G2["initial"]; b = G2["beta_sm"]; off = G2["OFF3"]; tx, tg = math.log(Mchi / (Mt - off)), math.log(MG / (Mt - off))
        def f(t, y):
            d = np.array(b(*y), float)
            if t > tx: d[1] += 4/3 * y[1]**3 / P16
            if t > tg: d[2] += 2 * octets * y[2]**3 / P16
            return d
        s = solve_ivp(f, (0, 34), init(Mt, a3=a3), rtol=1e-8, atol=1e-11, dense_output=True, max_step=.5).sol; G2["traj"] = lambda m, a: s
        v = G2["vprime"](Mt, 0., a3)
        if v is None: continue
        g = s(v)[1]; tw = v + math.log(g / math.sqrt(2)); gY, g2, g3, _, _ = s(tw); p = lambda x: 8 * math.pi**2 / x**2; y = np.array([5/2 * (3/5 * p(gY) - 3/5 * p(g2) + 1/10), p(g2), p(g2), p(g3)]); bb = np.array(G2["b0"], float); B0 = G2["B0"]
        def rhs(u, y): c = bb.copy(); c[3] += 2 * octets if tw + u > tg else 0.; return -(c + B0 @ (1 / y) / 2)
        ev = lambda u, y: y[1] - y[3]; ev.terminal = True; q = solve_ivp(rhs, (0, 30), y, rtol=1e-8, atol=1e-8, events=ev, max_step=.3)
        if not len(q.t_events[0]): out.append((MG, math.exp(v) * (Mt - off), None, None, None)); continue
        e = q.y_events[0][0]; out.append((MG, math.exp(v) * (Mt - off), (e[0] - e[1]) / 2 / math.pi, math.exp(tw + q.t_events[0][0]) * (Mt - off), e[1] / 2 / math.pi))
    return out
def solve_octet(L):
    L = [z for z in L if z[2] is not None]
    for a, b in zip(L, L[1:]):
        if a[2] * b[2] < 0: w = a[2] / (a[2] - b[2]); ip = lambda i: math.exp(math.log(a[i]) * (1 - w) + math.log(b[i]) * w); return dict(MG=ip(0), v=ip(1), MU=ip(3), aU=a[4] * (1 - w) + b[4] * w)
    return None
def proton(MU, aU): return 1.0e35 * (MU / 1e16)**4 * (aU / 45.)**2 * 1.0      # years, e+ pi0, gauge boson mass = M_U; normalised to 2506.20708 Fig. 8 (2e16 GeV about 1e36), factor ~3 uncertain
if __name__ == "__main__":
    O = json.load(open(os.path.join(ROOT, "data", "toe_pass13018_dark.json"))); O["octet"] = []
    for Mt in (172.1, 172.33, 172.6, 172.87, 173.1):
        r = solve_octet(octet(Mt)); O["octet"].append(dict(Mt=Mt, sol=r)); print("M_t", Mt, "exact unification with octet:", None if r is None else {k: f"{v:.3g}" for k, v in r.items()} | {"tau_p": f"{proton(r['MU'], r['aU']):.1e}"})
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13018_dark.json"), "w"), indent=1)
