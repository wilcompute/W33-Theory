"""Pass 12996, part 1.  Are the charged-lepton sizes the down-type sizes times powers of -3 (B-L ratio lepton : quark)?  Pattern seen in the Pass 12995 output: (9, -1/3, 1), common factor free.
 (a) recovered ratios and errors; (b) joint fit with the relation imposed: 12 settings for 18 numbers; (c) all exponent choices k1, k2 in -3..3 compared; (d) controls: random charged-lepton masses;
 (e) small-integer relations between the log sizes of the four sectors against random sizes."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12995_nufit7 as N, toe_pass12994_leptons as Lp
Jn = N.Jn; T7 = N.T7; D = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_nufit7.json"))); J = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_joint.json"))); out = {}
def args(i): d = J[str(i)]; return ((np.sign(d["up"]), np.sign(d["down"])), np.sign(d["lepton"]), np.sign(np.array(d["neutrino"])[1:] / d["neutrino"][0]), d["turn"])
def ratio(x, a): c = Jn.parts(x, *a)[2]; d = np.exp(x[[6, 6, 7]]); r = c / d; return np.log(abs(r[:2] / r[2]))
def fit(x0, a, k=None, w=.01):
    f = (lambda z: Jn.res(z, *a, T=T7)) if k is None else (lambda z: np.r_[Jn.res(z, *a, T=T7), (ratio(z, a) - np.array(k) * math.log(3)) / w])
    return least_squares(f, x0, x_scale="jac", max_nfev=150)
if __name__ == "__main__":
    for i in (12, 4):
        a, x = args(i), np.array(D[str(i)]["x"]); r = fit(x, a); C = np.linalg.pinv(r.jac.T @ r.jac); g = np.array([(ratio(r.x + h, a) - ratio(r.x - h, a)) / 2e-5 for h in 1e-5 * np.eye(10)]); s = np.sqrt(np.diag(g.T @ C @ g)); L = ratio(r.x, a); sg = np.sign(Jn.parts(r.x, *a)[2])
        out[f"ratios_{i}"] = dict(exponents=(L / math.log(3)).tolist(), err=(s / math.log(3)).tolist(), signs=sg.tolist()); print(f"(a) sign choice {i}: exponents of 3: {np.round(L/math.log(3),3)} +- {np.round(s/math.log(3),3)}  lepton signs {sg}", flush=True)
        R = []
        for k in itertools.product(range(-1, 4), range(-3, 2)):
            if abs(k[0] - L[0] / math.log(3)) > 1.2 or abs(k[1] - L[1] / math.log(3)) > 1.2: continue
            q = fit(r.x, a, k); p = N.predict(q.x, a); R.append((2 * q.cost, k, p.tolist(), q.x.tolist(), dict(zip(Jn.NAMES, q.fun[:14].tolist())), abs(q.fun[14:]).max()))
        R.sort(key=lambda z: z[0]); out[f"fits_{i}"] = R; [print(f"   k = {z[1]}: chi2 {z[0]:.2f} / 6  delta {z[2][0]:.1f} sum {z[2][1]:.2f} mbb {z[2][3]:.2f}", {n: round(v, 1) for n, v in z[4].items() if abs(v) > 1}) for z in R[:4]]; sys.stdout.flush()
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12996_sizes.json"), "w"), indent=1, default=float)
    # (d) control: quark + neutrino points fixed; random m_e/m_mu, m_mu/m_tau within factor 3; does any (k1,k2) with the sign (-1)^k match within the same distance?
    a, x = args(12), np.array(D["12"]["x"]); W = Jn.parts(x, *a)[1]; d = np.exp(x[[6, 6, 7]]); rg = np.random.default_rng(3)
    def dist(re):
        Lp.re = re; b = 9.
        for s in itertools.product((1, -1), (1, -1), (1,)):
            c = Lp.sizes(W, np.array(s))
            if c is None: continue
            e = np.log(abs(c / d)); e = (e[:2] - e[2]) / math.log(3); k = np.round(e); sc = [(q if (-1) ** int(q) == t else (q + (1 if v > q else -1))) for q, v, t in zip(k, e, s)]; b = min(b, float(np.hypot(*(e - np.array(sc)))))
        return b
    r0 = np.array([16.8 * 207, 16.8, 1.]); real = dist(r0); C = np.array([dist(np.array([r0[0] * np.exp(rg.uniform(-1, 1) * 1.1) * (f := np.exp(rg.uniform(-1, 1) * 1.1)), 16.8 * f, 1.])) for _ in range(400)]); Lp.re = r0
    out["control"] = dict(real=real, p=float(np.mean(C <= real))); print("(d) distance to nearest signed power of -3:", round(real, 3), " random lepton masses as close:", out["control"]["p"])
    # (e) integer relations
    c = Jn.parts(x, *a); S = np.array([np.exp(x[3:6]), d, abs(c[2]), abs(c[3])]); V = np.diff(np.log(S), axis=1); K = [k for k in itertools.product(range(-2, 3), repeat=4) if any(k) and next(z for z in k if z) > 0]
    def best(V): return min((float(np.linalg.norm(np.array(k) @ V) / np.linalg.norm(k)), k) for k in K)
    b = best(V); B = []
    for _ in range(2000): U = rg.uniform(-1, 1, size=V.shape) * abs(V).max(); U[1, 0] = 0; B.append(best(U)[0])
    out["integer"] = dict(best=b, p=float(np.mean(np.array(B) <= b[0])), logdiff=V.tolist()); print("(e) best small-integer relation", b, "chance", out["integer"]["p"])
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12996_sizes.json"), "w"), indent=1, default=float)
