"""Pass 12995, part 6.  Stricter control: random neutrino data NEAR the measured ones (s12^2 0.15-0.5, s13^2 0.005-0.05, s23^2 0.3-0.7, ratio 0.015-0.06), (fixed) quark-only points held fixed; (joint) points may move in a joint fit.  NuFIT 7.0 errors."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12995_nufit7 as Nf, toe_pass12995_real as Re
from toe_pass12994_predict import quark
from scipy.optimize import least_squares
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_joint.json")))["12"]; q = (np.sign(D["up"]), np.sign(D["down"])); X = least_squares(lambda z: Nf.Jn.pulls(z, *q, (1., D["turn"])), D["x"][:8], x_scale="jac").x; W = quark(X, *q, (1., D["turn"]))[3]; seed = int(sys.argv[1])
Re.G = np.linspace(-3.5, 3.5, 9); real = Re.scan(W, Nf.T7, Nf.E7, 1)[0][0]; rg = np.random.default_rng(seed); C = [Re.scan(W, np.array([rg.uniform(.15, .5), rg.uniform(.005, .05), rg.uniform(.3, .7), np.exp(rg.uniform(np.log(.015), np.log(.06)))]), Nf.E7, 1)[0][0] for _ in range(60)]
def joint(T):
    b = 9e9
    for row in Re.scan(W, T, Nf.E7, 3):
        n = np.array(row[9:12]); n = n / n[0]; a = (q, np.sign(row[12:15]), np.sign(n[1:]), D["turn"])
        try: b = min(b, 2 * least_squares(lambda z: Nf.Jn.res(z, *a, T=T), np.r_[X, np.log(abs(n[1:]))], x_scale="jac", max_nfev=40).cost)
        except ValueError: pass
    return b
rg = np.random.default_rng(seed); Ts = [np.array([rg.uniform(.15, .5), rg.uniform(.005, .05), rg.uniform(.3, .7), np.exp(rg.uniform(np.log(.015), np.log(.06)))]) for _ in range(60)]; n = int(sys.argv[2]); rj = joint(Nf.T7); J = [joint(t) for t in Ts[:n]]
json.dump(dict(real=real, random=C, joint_real=rj, joint_random=J), open(os.path.join(ROOT, "data", f"toe_pass12995_near_{seed}.json"), "w")); print("joint", round(rj, 2), "as good", int(np.sum(np.array(J) <= rj + .01)), "of", n, np.percentile(J, [5, 25, 50]).round(1), "| fixed", seed, "real", round(real, 2), "as good", int(np.sum(np.array(C) <= real)), "of", len(C), np.percentile(C, [5, 25, 50]).round(1))
