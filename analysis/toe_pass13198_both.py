"""Pass 13198 G: is there a version with top and bottom in one doublet and no fourth order proton coupling?  random zeros again, all kinds; joint rank of up and down one (or up rank one and its doublet inside the down heavy one)."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_ring as A
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
import toe_pass13198_mix as M
import toe_pass13198_texture as X
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(500 + part); t0 = time.time(); S = {}; n = 0; seen = set()
    while time.time() - t0 < sec:
        sh = int(g.random() < .8); T, TQ = X.terms(sh); p = g.uniform(.1, .7); drop = {t for t in T if g.random() < p}; r = X.build(sh, drop, 7)
        key = (sh, tuple(frozenset(c) for c in r.c))
        if key in seen or not all(r.c) or r.dims(3) != [3] * 5: continue
        seen.add(key); h = H.spectrum(r)["higgs"]
        if not any(h[1:]) or sum(r.dims(7)): continue
        for c in (1, 2):
            if h[c] != 1 or h[3 - c]: continue
            for hh in (c, 5 - c):
                for a in range(1, 5):
                    if 2 * a % 5 in (hh, 5 - hh): continue
                    t, m = M.mix(r, a, hh)
                    if m != 1: continue
                    n += 1; q = Q.study(r, a, hh); k = str((sh, hh, a, t, q["QQQL"]["rank"], q["uude"]["rank"])); S.setdefault(k, [0, len(drop), sorted(map(str, drop))]); S[k][0] += 1
                    if len(drop) < S[k][1]: S[k][1:] = [len(drop), sorted(map(str, drop))]
    json.dump(dict(n=n, patterns=len(seen), S=S), open("C:/Users/wiljd/AppData/Local/Temp/both_%d.json" % part, "w"))
