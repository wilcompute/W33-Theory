"""Pass 13201 M: does the way in which the five cubics vanish together on the axes decide the mass pattern?  random missing terms, shift 1, one Higgs pair with h = 4, a = 1."""
import glob, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13201_base as B
T_ = "C:/Users/wiljd/AppData/Local/Temp/bs_%s.json"
if __name__ == "__main__":
    if sys.argv[1] == "merge":
        S = {}
        for f in glob.glob(T_ % "*"):
            for k, c in json.load(open(f)).items(): S[k] = S.get(k, 0) + c
        V, R = {}, {}
        for k, c in S.items(): b, t = json.loads(k); V.setdefault(str(b), {})[str(t)] = c; R.setdefault(str(t), {})[str(b)] = c
        json.dump(dict(n=sum(S.values()), by_zeros=V, by_tables=R), open("../data/toe_pass13201_base2.json", "w"), indent=1); print(sum(S.values()), "vectors", len(V), "with one table", sum(len(v) == 1 for v in V.values()))
        for k, v in sorted(V.items(), key=lambda z: -sum(z[1].values()))[:16]: print(k, v)
        sys.exit()
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(1320300 + part); t0 = time.time(); S = {}; T = X.terms(1)[0]
    while time.time() - t0 < sec:
        p = g.uniform(.05, .6); drop = {t for t in T if g.random() < p}; r = X.build(1, drop, 7)
        if not all(r.c) or r.dims(3) != [3] * 5: continue
        s = H.spectrum(r)["higgs"]
        if s[4] != 1 or sum(s) != 2 or sum(r.dims(7)): continue
        t = {k: F.rank(v[:, :, 0]) for k, v in H.tables(r, 1, 4).items()}; k = json.dumps([[B.local(r, a, 7) for a in range(1, 5)], [t[x] for x in ("up", "neutrino", "down", "lepton")]]); S[k] = S.get(k, 0) + 1
    json.dump(S, open(T_ % part, "w"))
