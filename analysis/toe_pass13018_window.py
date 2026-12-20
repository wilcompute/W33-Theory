"""Pass 13018, part 4.  One consistent cosmology?  Extra 10 (dark matter chi 1.1 TeV, coloured partner D at M_D from exact unification), flavour model (nu_R1 from the neutrino fit, v'), wash-in leptogenesis.
 Conditions:  T_max > M_nuR1 (wash-in) and > 1e5 ; D not overproduced: Y_D < 3.6e-13 (dark matter) and, for lifetimes above 1 s, M_D Y_D < 1e-14 GeV (hadronic nucleosynthesis bound, order of magnitude) ; proton lifetime > 2.4e34 yr.
 Lifetime of D: Gamma = M_D^5/(128 pi^3 M_U^4) (2407.01696 eq. 3.6).  Proton: own estimate, g^4 m_p/(32 pi M^4) A^2 W^2 x 8 with A = 2.7, W = 0.131 GeV^2 (factor 2-3 uncertain)."""
import json, math, os
import numpy as np
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HB = 6.582e-25; YR = 3.156e7
def tau_p(M, aU): g2 = 4 * math.pi / aU; return HB / (.938 / (32 * math.pi) * .96 * (g2 / M**2)**2 * 2.7**2 * .131**2 * 8) / YR
def tau_D(MD, MU): return HB / (MD**5 / (128 * math.pi**3 * MU**4))
def Yeq(x): return 45 / (4 * math.pi**4) * 2 * 2 * 3 / 110 * math.sqrt(math.pi / 2) * x**1.5 * math.exp(-x)     # Dirac colour triplet, g* = 110
def xmin(MD, MU): lim = min(3.6e-13, 1e-14 / MD if tau_D(MD, MU) > 1 else 1.); return brentq(lambda x: math.log(Yeq(x) / lim), 3, 200)
if __name__ == "__main__":
    R = json.load(open(os.path.join(ROOT, "data", "toe_pass13018_dark10.json"))); nu = [z for z in json.load(open(os.path.join(ROOT, "data", "toe_pass13015_checks.json")))["sol"]]; MN = json.load(open(os.path.join(ROOT, "data", "toe_pass13017_washin.json")))["solutions"]["3 d opposite"]["MR"][0]; v0 = [z["vprime"] for z in nu if z["branch"] == "3 d opposite"][0]; O = []
    for z in R:
        s = z["sol"]
        if not s: continue
        tp, tD = tau_p(s["MU"], s["aU"]), tau_D(s["MD"], s["MU"]); Tm = s["MD"] / xmin(s["MD"], s["MU"]); M1 = MN * (s["v"] / v0); o = dict(Mt=z["Mt"], a3=z["a3"], **s, tau_p=tp, tau_D=tD, T_max=Tm, nuR1=M1, window=Tm > max(M1, 1e5), proton=tp > 2.4e34, HK=tp < 1.3e35); O.append(o); print(f"M_t {z['Mt']} a_s {z['a3']}: v' {s['v']:.1e} M_D {s['MD']:.1e} M_U {s['MU']:.1e} tau_p {tp:.1e} yr; D lives {tD:.0e} s -> T < {Tm:.1e}; nu_R1 {M1:.1e}; wash-in window {'OPEN' if o['window'] else 'closed'}, proton {'ok' if o['proton'] else 'excluded'}{' (Hyper-K reach)' if o['proton'] and o['HK'] else ''}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13018_window.json"), "w"), indent=1)
