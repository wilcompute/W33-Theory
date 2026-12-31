"""Pass 13163c: the border law on 175 real galaxies (SPARC, Lelli, McGaugh, Schombert 2016; copy at zenodo.org/records/16284118, CC-BY).
Nothing is fitted: light-to-mass .5 (disk) and .7 (bulge) from star models as in the literature; a0 either measured (1.2e-10) or c H / 2 pi.
Price lists:  square only -> pull = Newton;   3/2 only -> pull = sqrt(g a0);   both added -> g + sqrt(g a0);   literature curve g / (1 - exp(-sqrt(g/a0))).
usage: galaxies.py PATH_OF_MassModels_Lelli2016c.mrt PATH_OF_SPARC_Lelli2016c.mrt"""
import json
import sys

import numpy as np

KPC = 3.0856775814913673e19
H = 67.4e3 / 3.0856775814913673e22
A0 = dict(measured=1.2e-10, growth=299792458.0 * H / 2 / np.pi)
LAWS = dict(
    square=lambda g, a: g,
    border=lambda g, a: np.sqrt(g * a),
    both=lambda g, a: g + np.sqrt(g * a),
    literature=lambda g, a: g / (1 - np.exp(-np.sqrt(g / a))),
)

if __name__ == "__main__":
    good = {}
    for l in open(sys.argv[2], encoding="latin1"):
        w = l.split()
        if len(w) >= 18:
            try:
                good[w[0]] = (float(w[5]), int(w[17]))  # inclination, quality
            except ValueError:
                pass
    X, who = [], []
    for l in open(sys.argv[1], encoding="latin1"):
        w = l.split()
        if len(w) != 10:
            continue
        try:
            D, R, V, e, gas, disk, bul = map(float, w[1:8])
        except ValueError:
            continue
        i, q = good.get(w[0], (0, 9))
        if i < 30 or q > 2 or V <= 0 or e / V > 0.1:
            continue
        b = gas * abs(gas) + 0.5 * disk * abs(disk) + 0.7 * bul * abs(bul)
        if b <= 0:
            continue
        X.append((b * 1e6 / R / KPC, V**2 * 1e6 / R / KPC, 2 * e / V / np.log(10), R))
        who.append(w[0])
    X, who = np.array(X), np.array(who)
    gb, go = X[:, 0], X[:, 1]
    out = dict(points=len(X), galaxies=len(set(who)))
    low = gb < 1e-11
    names = sorted(set(who[low]))
    fit = lambda m: np.polyfit(np.log10(gb[m]), np.log10(go[m]), 1)[0]
    r = np.random.default_rng(0)
    B = []
    for _ in range(400):
        k = np.concatenate([np.flatnonzero(low & (who == n)) for n in r.choice(names, len(names))])
        B.append(np.polyfit(np.log10(gb[k]), np.log10(go[k]), 1)[0])
    out["weak"] = dict(points=int(low.sum()), galaxies=len(names), slope=float(fit(low)), error=float(np.std(B)), a0=float(10 ** np.median(2 * np.log10(go[low]) - np.log10(gb[low]))))
    for an, a in A0.items():
        for n, f in LAWS.items():
            d = np.log10(go / f(gb, a))
            out[f"{n} {an}"] = dict(scatter=float(np.sqrt((d**2).mean())), offset=float(np.median(d)), weak=float(np.median(d[low])), middle=float(np.median(d[(gb > 3e-11) & (gb < 3e-10)])), strong=float(np.median(d[gb > 1e-9])))
    g = 1.327e20 / 1.496e11**2
    out["earth_orbit_extra_share"] = {n: float(f(g, 1.2e-10) / g - 1) for n, f in LAWS.items() if n in ("both", "literature")}
    k = np.quantile(np.log10(gb), np.linspace(0, 1, 21))
    out["curve"] = [[float(np.median(np.log10(gb[m]))), float(np.median(np.log10(go[m]))), float(np.std(np.log10(go[m])))] for a, b in zip(k[:-1], k[1:]) for m in [(np.log10(gb) >= a) & (np.log10(gb) <= b)]]
    json.dump(out, open("../data/toe_pass13163_galaxies.json", "w"), indent=1)
    for q in out:
        if q != "curve":
            print(q, {a: round(b, 4) if abs(b) > 1e-6 else b for a, b in out[q].items()} if isinstance(out[q], dict) else out[q])
