"""Pass 13201 C: joint ranks (up, neutrino, down, lepton) over random patterns of missing terms with exactly one Higgs pair.  question: two or three massive up quarks with at most one neutrino coupling?
 reason: the value of one right-handed neutrino partner can give a large mass to one neutrino combination only, so every other nonzero Dirac coupling gives a neutrino of quark-like mass."""
import collections, glob, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
T_ = "C:/Users/wiljd/AppData/Local/Temp/rk_%s.json"
if __name__ == "__main__":
    if sys.argv[1] == "merge":
        S = {}; n = 0
        for f in glob.glob(T_ % "*"):
            d = json.load(open(f)); n += d["n"]
            for k, (c, ex) in d["S"].items(): S.setdefault(k, [0, ex]); S[k][0] += c
        json.dump(dict(n=n, S=S), open("../data/toe_pass13201_ranks.json", "w"), indent=1); J = collections.Counter()
        for k, v in S.items(): J[tuple(json.loads(k)[:2])] += v[0]
        print("patterns", n); [print("up %d nu %d : %d" % (*k, v)) for k, v in sorted(J.items())]; sys.exit()
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(1320100 + part); t0 = time.time(); S = {}; n = 0; LT = {s: X.terms(s)[0] for s in range(5)}
    while time.time() - t0 < sec:
        sh = int(g.integers(2)); p = g.uniform(.1, .85); drop = {t for t in LT[sh] if g.random() < p}; r = X.build(sh, drop, 7)
        if not all(r.c) or r.dims(3) != [3] * 5: continue
        s = H.spectrum(r)["higgs"]
        if sum(s) != 2 or sum(r.dims(7)): continue
        h0 = [c for c in range(1, 5) if s[c] == 1]
        if len(h0) != 2 or sum(h0) != 5: continue
        n += 1
        for h in h0:
            for a in range(1, 5):
                if 2 * a % 5 in h0: continue
                t = {k: F.rank(v[:, :, 0]) for k, v in H.tables(r, a, h).items()}; k = str([t["up"], t["neutrino"], t["down"], t["lepton"]])
                S.setdefault(k, [0, dict(sh=sh, a=a, h=h, drop=sorted(map(str, drop)))]); S[k][0] += 1
    json.dump(dict(n=n, S=S), open(T_ % part, "w"))
