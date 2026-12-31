"""Pass 13162c: the border law and its numbers.
At the border the world has no length of its own.  Then a price  c |e|^p  must cost the same per factor of distance:  p = D/(D-1) in D directions of space (3/2 for three).
Its strength is known from the 'large charge' theory of the same border: D(Q) = c Q^1.5 / sqrt(4 pi) + ..., c = 1.195 (Banerjee, Chandrasekharan, Orlando 2018), times the noise.
Two sources: pull = noise x [D(Q1+Q2) - D(Q1) - D(Q2)] / r;  Milgrom's law for weak pulls: (2/3) sqrt(G a0) [(M+m)^1.5 - M^1.5 - m^1.5] / r : the same function.
If one dares to equate them, with the noise of a growing world (hbar H / 2 pi), the unit weight per unit of flow follows."""
import glob
import json

import numpy as np

KNOWN = [0.519, 1.236, 2.109]
hbar, c, G, eV, a0 = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19, 1.2e-10
H = 67.4e3 / 3.0856775814913673e22
big = 1.195 / np.sqrt(4 * np.pi)
noise = hbar * H / (2 * np.pi)
unit = (big * noise * 1.5) ** 2 / (G * a0)
MeV = unit ** (1 / 3) * c**2 / eV / 1e6
wein = (hbar**2 * H / G / c) ** (1 / 3) * c**2 / eV / 1e6
out = dict(unit_weight_MeV=float(MeV), weinberg_MeV=float(wein), a0_over_cH=float(a0 / c / H))
if __name__ == "__main__":
    allz = []
    for p in ("1", "2", "4"):
        R = {L: [json.load(open(f))["ratios"] for f in glob.glob(f"../data/toe_pass13162_size_{p}_{L}_*.json")] for L in (8, 12, 16, 24)}
        x = np.concatenate([[np.log(L)] * len(v) for L, v in R.items()])
        y = np.log(np.concatenate([v for v in R.values()]))
        w = np.array([1.0 for _ in x])
        d = np.cumsum([-np.polyfit(x, y[:, q], 1, w=w)[0] / 2 for q in range(3)])
        boot = []
        g = np.random.default_rng(0)
        for _ in range(300):
            k = np.concatenate([g.choice(np.flatnonzero(x == z), (x == z).sum()) for z in np.unique(x)])
            boot.append(np.cumsum([-np.polyfit(x[k], y[k, q], 1)[0] / 2 for q in range(3)]))
        out[f"border_{p}"] = dict(D=d.tolist(), err=np.std(boot, 0).tolist())
        allz.append(d)
    out["mean"] = np.mean(allz, 0).tolist()
    out["known"] = KNOWN
    col = {}
    for f in glob.glob("../data/toe_pass13162_colour_*_8_[345].json"):
        for r in json.load(open(f)):
            col[("light" if "u1" in f else "colour") + f" {r['beta']}"] = [r["string3"] / r["string"], r["error3"] / r["string"]]
    out["shape_ratio"] = dict(sorted(col.items()))
    print(json.dumps(out, indent=1))
    json.dump(out, open("../data/toe_pass13162_border.json", "w"), indent=1)
