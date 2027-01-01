"""Pass 13201 B: size of the charm term.  many spaces, term FIVE[4] = e, a partner term solved for so that the Higgs pair stays.  e is chosen by charm / top = .0027 (high energy value of pass 13198 scripts, one loop running) and the rest is read off:
 up / charm, neutrino couplings, down and lepton ratios, and the exact rank of every fourth order matter coupling (mod p)."""
import json, sys
import numpy as np
import toe_pass13200_class as C
import toe_pass13201_charm as A
if __name__ == "__main__":
    o = []
    for s in range(20, 44):
        for j in range(4):
            p = A.point(s, (C.FIVE[4], C.FIVE[j]), C.FIVE[j], 3e-3)
            if p: o.append(dict(seed=s, partner=j, e=3e-3 * .0027 / p["up"][0], partner_size=p["solved"] * .0027 / p["up"][0], up_over_charm=p["up"][1] / p["up"][0], nu_over_charm=[v / p["up"][0] for v in p["nu"]], down=p["down"], lepton=p["lepton"]))
    json.dump(o, open("../data/toe_pass13201_fit.json", "w"), indent=1); q = lambda f: np.percentile([f(x) for x in o], [10, 50, 90])
    for j in range(4):
        z = [x for x in o if x["partner"] == j]; print(j, len(z), "e", np.median([x["e"] for x in z]), "u/c", np.median([x["up_over_charm"] for x in z]))
    f = lambda a: " ".join("%.1e" % v for v in a); print("e", f(q(lambda x: x["e"]))); print("partner", f(q(lambda x: x["partner_size"]))); print("u/c (measured .002)", f(q(lambda x: x["up_over_charm"])))
    for i in range(3): print("nu%d/charm" % i, f(q(lambda x: x["nu_over_charm"][i])))
