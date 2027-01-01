"""Pass 13199 C: is the silence of the fourth order proton coupling on massless quarks general?  random patterns of zeros, all charge choices with one Higgs pair.  tally of (rank of QQQ with all three Q massless, rank of u e u with all massless)."""
import json, sys, time
import numpy as np
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13199_proton as L
import toe_pass13194_four as F
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(900 + part); t0 = time.time(); S = {}; n = 0; seen = set()
    while time.time() - t0 < sec:
        sh = int(g.random() < .7); T, TQ = X.terms(sh); p = g.uniform(.05, .7); drop = {t for t in T if g.random() < p}; r = X.build(sh, drop, 7); key = (sh, tuple(frozenset(c) for c in r.c))
        if key in seen or not all(r.c) or r.dims(3) != [3] * 5: continue
        seen.add(key); h = H.spectrum(r)["higgs"]
        if not any(h[1:]) or sum(r.dims(7)): continue
        for c in (1, 2):
            if h[c] != 1 or h[3 - c]: continue
            for hh in (c, 5 - c):
                for a in range(1, 5):
                    if 2 * a % 5 in (hh, 5 - hh): continue
                    try: x = L.light(r, a, hh)
                    except TypeError: S["not exact"] = S.get("not exact", 0) + 1; continue
                    t = [F.rank(v[:, :, 0]) for v in H.tables(r, a, hh).values()]; n += 1; k = str((sh, hh, a, t, x["dimQ"], "QQQ", x["QQQ"], x["QQQ_light"], "ueu", x["ueu"], x["ueu_light"])); q = S.setdefault(k, [0, sorted(map(str, drop))]); q[0] += 1
                    if len(drop) < len(q[1]): q[1] = sorted(map(str, drop))
    json.dump(dict(n=n, patterns=len(seen), S=S), open("C:/Users/wiljd/AppData/Local/Temp/ll_%d.json" % part, "w")); print(part, n)
