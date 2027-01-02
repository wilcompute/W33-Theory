"""Pass 13204 N: which way of making charm light does NOT make a coloured partner light?  each direction in the space of the seven terms (powers of k for each term);  charm/top and the lightest heavy five per clock charge at k = 1, 10, 100."""
import sys, json
import numpy as np
import toe_pass13204_size as Z
import toe_pass13204_charm as C
from toe_pass13204_follow import mass
N = ["z2z4^3", "z2^2z5^2", "z1z3z5^2", "z5^4", "z4^3z5", "z3z4z5^2", "z2z5^3"]
def probe(w, seeds):
    a, b = [], []
    for sd in seeds: r = np.random.default_rng(sd); F = {m: r.normal() * x for m, x in zip(C.FIX + C.OPT, w)}; s = Z.M(F, r); b.append([mass(s, c)[0][-1] for c in range(3)]); a.append(C.up(w, sd)[0])
    return float(np.median(a)), np.median(b, 0).tolist()
if __name__ == "__main__":
    part, parts = int(sys.argv[1]), int(sys.argv[2]); D = [tuple(int(i == j) * s for j in range(7)) for i in (0, 2, 4, 5) for s in (1, -1)] + [(0, 0, 0, 0, 1, 1, 0), (1, 0, 0, 0, 0, 1, 0), (1, 0, 0, 0, 1, 0, 0), (0, 0, 1, 0, 1, 0, 0), (0, 0, 1, 0, 0, 1, 0), (1, 0, 1, 0, 0, 0, 0)]; o = []
    for d in D[part::parts]:
        x = dict(power=d, name=" ".join("%s^%+d" % (N[i], p) for i, p in enumerate(d) if p), rows=[]);
        for k in (1, 10, 100): c, l = probe([float(k) ** p for p in d], range(6)); x["rows"].append(dict(k=k, ct=c, low=l))
        o.append(x); print("%-34s" % x["name"], [("%.4f" % y["ct"], ["%.0e" % v for v in y["low"]]) for y in x["rows"]], flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/price_%d.json" % part, "w"))
