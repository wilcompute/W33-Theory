"""Pass 13201 D: versions with two massive up quarks and ONE neutrino coupling.  minimal sets of missing terms, all ranks, fourth order matter couplings, stability."""
import glob, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_mix as MX
import toe_pass13198_texture as X
import toe_pass13200_class as C
import toe_pass13200_parity as A
T_ = "C:/Users/wiljd/AppData/Local/Temp/tu_%s.json"
def good(sh, drop, a, h, seed=7):
    r = X.build(sh, drop, seed)
    if not all(r.c) or r.dims(3) != [3] * 5: return None
    s = H.spectrum(r)["higgs"]
    if s[h] != 1 or sum(s) != 2 or sum(r.dims(7)): return None
    t = {k: F.rank(v[:, :, 0]) for k, v in H.tables(r, a, h).items()}; t = [t[k] for k in ("up", "neutrino", "down", "lepton")]; return (r, t) if t[:2] == [2, 1] and t[2] > 0 else None
if __name__ == "__main__":
    if sys.argv[1] == "merge":
        S = {}
        for f in glob.glob(T_ % "*"):
            for k, v in json.load(open(f)).items(): S.setdefault(k, [0, v[1]]); S[k][0] += v[0]
        json.dump(S, open("../data/toe_pass13201_twoup.json", "w"), indent=1); print(len(S)); [print(v[0], k, v[1]) for k, v in sorted(S.items(), key=lambda z: -z[1][0])]; sys.exit()
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(1320200 + part); t0 = time.time(); S = {}; LT = {s: X.terms(s)[0] for s in (0, 1)}
    while time.time() - t0 < sec:
        sh = 1; p = g.uniform(.1, .7); drop = {t for t in LT[sh] if g.random() < p}; r = X.build(sh, drop, 7)
        if not all(r.c) or r.dims(3) != [3] * 5: continue
        s = H.spectrum(r)["higgs"]
        if sum(s) != 2 or sum(r.dims(7)): continue
        for h in [c for c in range(1, 5) if s[c] == 1]:
            for a in range(1, 5):
                if 2 * a % 5 in (h, 5 - h) or not good(sh, drop, a, h): continue
                d = set(drop); ch = True
                while ch:
                    ch = False
                    for t in sorted(d, key=str):
                        if good(sh, d - {t}, a, h): d.remove(t); ch = True; break
                k = str((sh, h, a, sorted(map(str, d))))
                if k not in S:
                    r2, t2 = good(sh, d, a, h)
                    try: x = A.study(r2, a, h); c = {q: [x[q]["all"], x[q]["light"]] for q in A.OPS}
                    except Exception as e: c = repr(e)[:80]
                    S[k] = [0, dict(tables=t2, couplings=c, stable=C.stable(r2)[:2])]
                S[k][0] += 1
    json.dump(S, open(T_ % part, "w"))
