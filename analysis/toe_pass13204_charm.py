"""Pass 13204 G: charm over top alone (fast half of the size programme).  which of the four optional terms of F makes charm light, and as which power?
 kappa multiplies all optional terms, or just one.  output: median and quartiles of second/first singular value of the up table."""
import sys, json
import numpy as np
import toe_pass13204_size as Z
FIX = [(0, 1, 0, 3, 0), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2)]; OPT = [(0, 0, 0, 0, 4), (0, 0, 0, 3, 1), (0, 0, 1, 1, 2), (0, 1, 0, 0, 3)]
def up(w, seed):
    r = np.random.default_rng(seed); F = {m: r.normal() * k for m, k in zip(FIX + OPT, w) if k}; s = Z.M(F, r); t = {c: s.tens(c) for c in (1, 2)}
    U = np.array([[sum(a * b * s.F.get(Z.add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]]); S = np.linalg.svd(U, compute_uv=False); return S[1] / S[0], S[2] / S[0]
if __name__ == "__main__":
    n = int(sys.argv[1]); o = {}
    jobs = {"all": lambda k: (1, 1, 1, k, k, k, k), "z5^4": lambda k: (1, 1, 1, k, 1, 1, 1), "z4^3 z5": lambda k: (1, 1, 1, 1, k, 1, 1), "z3 z4 z5^2": lambda k: (1, 1, 1, 1, 1, k, 1), "z2 z5^3": lambda k: (1, 1, 1, 1, 1, 1, k), "fixed z2 z4^3": lambda k: (k, 1, 1, 1, 1, 1, 1), "fixed z2^2 z5^2": lambda k: (1, k, 1, 1, 1, 1, 1), "fixed z1 z3 z5^2": lambda k: (1, 1, k, 1, 1, 1, 1)}
    for name, f in jobs.items():
        for k in (.01, .1, 1, 10, 100, 1000):
            v = np.array([up(f(k), i) for i in range(n)]); q = np.quantile(v[:, 0], (.25, .5, .75)); o[name + " %g" % k] = dict(q=q.tolist(), zero=float(v[:, 1].max())); print(name, k, "%.4f %.4f %.4f" % tuple(q), "third %.0e" % v[:, 1].max(), flush=True)
    json.dump(o, open("../data/toe_pass13204_charm.json", "w"), indent=1)
