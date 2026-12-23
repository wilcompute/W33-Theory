"""Pass 13107. (a) loop mechanism when the family cubic is x^3 + y^3 + z^3: every vacuum value gives mass to one family only; (b) which inputs carry the error of the V_us prediction."""
import json, math, os
import numpy as np
C = 8 * math.pi**2; HERE = os.path.dirname(os.path.abspath(__file__))
def logs(k, m, n=5, g=.55, h=.05, top=60.):
    """ln(start / S) for arrays: coupling k at the start, m = initial squared masses (S, F, F^c), n copies of the pair F, F^c; one-loop, coupling runs, constant gauge coupling"""
    K = np.full(len(m), k * k); S, F, G = m.T.copy(); out = np.full(len(m), np.inf); f = lambda K, S, F, G: (-K * (2 * (n + 2) * K - 16 / 3 * g * g) / C, -n * K * (S + F + G) / C, -K * (S + F + G) / C, -K * (S + F + G) / C)
    for i in range(int(top / h)):
        d = f(K, S, F, G); e = f(*(a + h / 2 * b for a, b in zip((K, S, F, G), d))); S2 = S + h * e[1]; hit = (S2 < 0) & np.isinf(out); out[hit] = h * (i + S[hit] / (S[hit] - S2[hit])); K, S, F, G = K + h * e[0], S2, F + h * e[2], G + h * e[3]
    return out
def scan(k, spread, trials=20000, seed=0, target=(6.27, 6.30), tol=.2, **kw):
    """same coupling for the three families (x^3 + y^3 + z^3); soft masses uniform in [1 - spread, 1 + spread]"""
    m = np.random.default_rng(seed).uniform(1 - spread, 1 + spread, (3 * trials, 3)); L = np.sort(logs(k, m, **kw).reshape(-1, 3), 1); ok = np.isfinite(L).all(1); s = np.diff(L[ok], axis=1); return dict(finite=float(ok.mean()), median=np.median(s, axis=0).tolist() if ok.any() else None, both_steps=float((np.abs(s / np.array(target) - 1) < tol).all(1).sum() / trials), equal=float((np.abs(s[:, 0] / s[:, 1] - 1) < .05).sum() / trials))
def budget():
    o = next(x for x in json.load(open(os.path.join(HERE, "..", "research", "flavour_check", "rebuild_two.json"))) if x["name"] == "no theta12"); n = "u c t d s b e mu tau th12 th23 th13 phase".split(); return dict(zip(n, [v / math.cos(.2255) * math.cos(.2255)**2 for v in o["sensitivity"]])), o["pred"]
if __name__ == "__main__":
    o = dict(equal_masses={k: float(logs(k, np.ones((1, 3)))[0]) for k in (.7, 1., 1.5)}, scan={f"kappa {k}, spread {s}": scan(k, s) for k in (.7, .85, 1., 1.5) for s in (.5, .9)}, budget=budget())
    for k, v in o["scan"].items(): print(k, v)
    print(o["equal_masses"]); print(o["budget"]); json.dump(o, open(os.path.join(HERE, "..", "data", "toe_pass13107_ideas.json"), "w"), indent=1)
