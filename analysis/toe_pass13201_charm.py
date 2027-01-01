"""Pass 13201 A: can one effect give the charm quark AND the neutrinos their mass?  start from class N of pass 13200 and turn the five missing terms on with size e, alone and in pairs.
 if the Higgs pair is lost, one of the two terms is solved for.  recorded: ratios of the up table and the neutrino table, and how they scale with e."""
import itertools, json
import numpy as np
import toe_pass13200_class as C
import toe_pass13200_slope as Z
def point(seed, on, j, e, eps=.03):
    c, q = Z.coefs(seed); c[C.SMALL] *= eps
    for t in C.FIVE: c[t] = c[t] * e if t in on else 0
    if j is not None:
        c[j] = 0; z = Z.solve(c, q, j)
        if not z: return None
        c[j] = z[0]
    T = Z.tables(c, q); g = T["up_gap"]; return None if g[0] > 1e-8 else dict(solved=float(abs(c[j])) if j else None, up=(T["up"][1:] / T["up"][0]).tolist(), nu=(T["neutrino"] / T["up"][0]).tolist(), down=(T["down"][1:] / T["down"][0]).tolist(), lepton=(T["lepton"][1:] / T["lepton"][0]).tolist())
if __name__ == "__main__":
    o = []
    for k in (1, 2):
        for on in itertools.combinations(C.FIVE, k):
            for j in ((None,) if k == 1 else (None,) + on):
                for s in (5, 6):
                    a, b = point(s, on, j, 1e-2), point(s, on, j, 1e-3)
                    if a and b: f = lambda n, i: float(np.log10(max(a[n][i], 1e-16) / max(b[n][i], 1e-16))); o.append(dict(on=[C.FIVE.index(t) for t in on], solved=C.FIVE.index(j) if j else None, seed=s, big=a, small=b, up_slope=f("up", 0), nu_slope=f("nu", 0)))
    json.dump(o, open("../data/toe_pass13201_charm.json", "w"), indent=1)
    for x in o: print(x["on"], x["solved"], x["seed"], "up %.0e %.0e (%.1f)" % (*x["big"]["up"], x["up_slope"]), "nu", " ".join("%.0e" % v for v in x["big"]["nu"]), "(%.1f)" % x["nu_slope"], "sol", x["big"]["solved"] and "%.0e" % x["big"]["solved"])
