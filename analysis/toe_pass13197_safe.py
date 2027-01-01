"""Pass 13197 K: is the version with full mass tables and no fourth order proton couplings real?  several independent points, both Higgs orientations."""
import json, sys
import toe_pass13194_four as F
import toe_pass13197_ring as A
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
if __name__ == "__main__":
    sh, c, seeds = int(sys.argv[1]), int(sys.argv[2]), range(int(sys.argv[3]), int(sys.argv[4])); o = []
    if len(sys.argv) > 5:
        for m in (A, H, Q): m.P = int(sys.argv[5])
    for seed in seeds:
        L = H.Line(0, sh, seed); t, *_ = H.roots(L, c + 2 * sh)
        for x in [x for x in t if x][:1]:
            r = L.at(x); s = H.spectrum(r)
            for h in (c, 5 - c):
                for a in range(1, 5):
                    if 2 * a % 5 in (h, -h % 5): continue
                    q = Q.study(r, a, h); T = [F.rank(v[:, :, 0]) for v in H.tables(r, a, h).values()]; o.append(dict(sh=sh, c=c, seed=seed, t=x, p=A.P, h=h, a=a, higgs=s["higgs"], tables=T, QQQL=q["QQQL"]["rank"], uude=q["uude"]["rank"])); print(list(o[-1].values()), flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/safe_%d_%d_%d_%d.json" % (sh, c, seeds[0], A.P), "w"))
