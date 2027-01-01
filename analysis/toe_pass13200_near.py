"""Pass 13200 F1: special points of the families in which ALL masses are allowed in general (shift 0, and shift 1 with Higgs charge 1): one heavy top, bottom (one doublet), one heavy tau, zero neutrino table.  minimal sets of zeros."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_mix as MX
import toe_pass13198_texture as X
import toe_pass13200_parity as A
FAM = ((0, 1), (0, 2), (1, 1))
def good(sh, drop, a, h, seed=7):
    r = X.build(sh, drop, seed)
    if not all(r.c) or r.dims(3) != [3] * 5: return None
    s = H.spectrum(r)["higgs"]
    if s[h] != 1 or sum(s) != 2 or sum(r.dims(7)): return None
    t, j = MX.mix(r, a, h); return (r, t) if t == [1, 0, 1, 1] and j == 1 else None
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(4600 + part); t0 = time.time(); S = {}; n = 0
    while time.time() - t0 < sec:
        sh, c0 = FAM[int(g.integers(3))]; T, TQ = X.terms(sh); p = g.uniform(.3, .8); drop = {t for t in T if g.random() < p}; r = X.build(sh, drop, 7)
        if not all(r.c) or r.dims(3) != [3] * 5: continue
        s = H.spectrum(r)["higgs"]
        if s[c0] != 1 or sum(s) != 2 or sum(r.dims(7)): continue
        n += 1
        for h in (c0, 5 - c0):
            for a in range(1, 5):
                if 2 * a % 5 in (h, 5 - h) or not good(sh, drop, a, h): continue
                d = set(drop); ch = True
                while ch:
                    ch = False
                    for t in sorted(d, key=str):
                        if good(sh, d - {t}, a, h): d.remove(t); ch = True; break
                k = str((sh, h, a, sorted(map(str, d))))
                if k not in S: r2, t2 = good(sh, d, a, h); x = A.study(r2, a, h); S[k] = [0, {q: (x[q]["all"], x[q]["light"]) for q in A.OPS}]
                S[k][0] += 1
    json.dump(dict(n=n, S=S), open("C:/Users/wiljd/AppData/Local/Temp/nr_%d.json" % part, "w"))
