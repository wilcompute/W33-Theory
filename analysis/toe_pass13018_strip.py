"""Pass 13018, part 5.  The strip in (M_t, alpha_s) where exact unification, proton lifetime, D abundance and wash-in hold together; effect of a factor 3 in the proton rate and of a factor 2 in M_nuR1."""
import json, math, os
import numpy as np
from toe_pass13018_dark10 import run, ROOT
from toe_pass13018_window import tau_p, tau_D, xmin
from scipy.optimize import brentq
MN = json.load(open(os.path.join(ROOT, "data", "toe_pass13017_washin.json")))["solutions"]["3 d opposite"]["MR"][0]; V0 = [z["vprime"] for z in json.load(open(os.path.join(ROOT, "data", "toe_pass13015_checks.json")))["sol"] if z["branch"] == "3 d opposite"][0]
def unify(Mt, a3):
    f = lambda l: run(Mt, math.exp(l), a3)["mismatch"]; xs = np.log(np.geomspace(3e4, 1e13, 7)); v = [f(x) for x in xs]
    for a, b, p, q in zip(xs, xs[1:], v, v[1:]):
        if p * q < 0: return run(Mt, math.exp(brentq(f, a, b, xtol=.02)), a3)
def ok(s, fp=1., fn=1.): T = s["MD"] / xmin(s["MD"], s["MU"]); return tau_p(s["MU"], s["aU"]) * fp > 2.4e34, T > max(1e5, fn * MN * s["v"] / V0)
if __name__ == "__main__":
    O = {"points": []}
    for a3 in (.1171, .118, .1189):
        c = 172.6 + (a3 - .118) * 400
        for Mt in c + np.arange(-.16, .241, .04):
            s = unify(Mt, a3)
            if s: O["points"].append(dict(Mt=float(Mt), a3=a3, **s, tau=tau_p(s["MU"], s["aU"]), T=s["MD"] / xmin(s["MD"], s["MU"])))
    for nm, fp, fn in (("central", 1, 1), ("proton rate / 3", 3, 1), ("nu_R1 / 2", 1, .5), ("both", 3, .5)):
        O[nm] = {}
        for a3 in (.1171, .118, .1189): g = [p for p in O["points"] if p["a3"] == a3 and all(ok(p, fp, fn))]; O[nm][str(a3)] = [min(p["Mt"] for p in g), max(p["Mt"] for p in g), min(p["tau"] for p in g) * fp, max(p["tau"] for p in g) * fp, min(p["v"] for p in g), max(p["v"] for p in g)] if g else None
        print(nm, {k: v and [f"{x:.5g}" for x in v] for k, v in O[nm].items()})
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13018_strip.json"), "w"), indent=1)
