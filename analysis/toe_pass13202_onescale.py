"""Pass 13202 F: does one partner scale near 1e10 GeV serve everything?  (1) Higgs mass: scale against the ratio tan beta of the two Higgs values, (2) how well the forces meet, (3) bottom and tau: in class N every set of one to three further terms that can be absent: is there one with top heavy and both bottom and tau light?"""
import itertools, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_forces as G
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13200_class as C
import toe_pass13200_scale as I
import toe_pass13200_slope as Z
if __name__ == "__main__":
    o = dict(higgs={str((mt, tb)): I.partner_scale(mt, tb) for mt in (171.5, 172.5, 173.5) for tb in (1., 1.2, 1.5, 2., 3., 50.)}, forces=[G.run(ms) for ms in (1e4, 1e6, 1e8, 1e10, 1e12)], bottom=[]); K = [t for t in Z.TT if t not in C.FIVE]; n = 0; R = {}
    for k in (1, 2, 3, 4):
        for z in itertools.combinations(K, k):
            r = X.build(1, set(C.FIVE) | set(z), 31)
            if not all(r.c) or r.dims(3) != [3] * 5 or sum(r.dims(7)): continue
            s = H.spectrum(r)["higgs"]
            if s[4] != 1 or sum(s) != 2: continue
            n += 1; t = str([F.rank(v[:, :, 0]) for v in (lambda q: [q[x] for x in ("up", "neutrino", "down", "lepton")])(H.tables(r, 1, 4))]); R[t] = R.get(t, 0) + 1
    o["bottom"] = dict(tried=n, tables=R); print(o["bottom"]); json.dump(o, open("../data/toe_pass13202_onescale.json", "w"), indent=1)
