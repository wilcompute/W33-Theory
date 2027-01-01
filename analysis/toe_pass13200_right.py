"""Pass 13200 D: aligned versions with zero neutrino table and QQQL = 0 on ALL states (then only u u d e, with a heavy right handed up quark, is left).  random patterns, then removal of unneeded zeros."""
import ast, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_mix as MX
import toe_pass13198_texture as X
import toe_pass13199_proton as L
import toe_pass13200_parity as A
def good(sh, drop, a, h, seed=7):
    r = X.build(sh, drop, seed)
    if not all(r.c) or r.dims(3) != [3] * 5: return None
    s = H.spectrum(r)["higgs"]
    if s[h] != 1 or sum(s) != 2 or sum(r.dims(7)): return None
    t, j = MX.mix(r, a, h)
    if t[0] != 1 or t[1] or t[2] != 1 or j != 1: return None
    return (r, t) if not L.light(r, a, h)["QQQ"] else None
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(2600 + part); t0 = time.time(); S = {}; n = 0
    while time.time() - t0 < sec:
        sh = int(g.random() < .8); T, TQ = X.terms(sh); p = g.uniform(.1, .7); drop = {t for t in T if g.random() < p}
        r = X.build(sh, drop, 7)
        if not all(r.c) or r.dims(3) != [3] * 5: continue
        s = H.spectrum(r)["higgs"]
        if sum(s) != 2 or s[0] or sum(r.dims(7)): continue
        n += 1
        for h in range(1, 5):
            if s[h] != 1: continue
            for a in range(1, 5):
                if 2 * a % 5 in (h, 5 - h) or not good(sh, drop, a, h): continue
                d = set(drop); ch = True
                while ch:
                    ch = False
                    for t in sorted(d, key=str):
                        if good(sh, d - {t}, a, h): d.remove(t); ch = True; break
                r2, t2 = good(sh, d, a, h); k = str((sh, h, a, sorted(map(str, d)))); S.setdefault(k, [0, t2, A.study(r2, a, h)]); S[k][0] += 1
    json.dump(dict(n=n, S=S), open("C:/Users/wiljd/AppData/Local/Temp/rg_%d.json" % part, "w"))
