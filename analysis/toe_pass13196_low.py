"""Pass 13196 G: wrapped strings and the height.
 SO(10) = SU(5) x U(1)X: ten 1, fivebar -3, N 5, Higgs doublets -2 and 2.  any holomorphic coupling, whatever makes it, must be neutral with powers of the heights N (5), Nbar (-5).
 so: bottom and tau masses need no height, proton killing couplings of third order need one.  then:  (y h/M)^2 < bound .
 also: the spectrum of the main case at zero height (rank four parent)."""
import json
import numpy as np
import toe_pass13194_four as F
import toe_pass13194_higgs as H
X = dict(ten=1, five=-3, N=5, Hu=-2, Hd=2)
need = lambda *p: -sum(X[q] for q in p) / X["N"]
if __name__ == "__main__":
    o = dict(heights_needed={k: need(*v) for k, v in dict(top=("ten", "ten", "Hu"), bottom=("ten", "five", "Hd"), tau=("ten", "five", "Hd"), udd_QdL_eLL=("ten", "five", "five"), QQQL=("ten",) * 3 + ("five",), LHu=("five", "Hu")).items()}); print(o)
    F.P = H.P = 32003; o["zero_height"] = []
    for s in (1, 2, 3):
        b = F.V((0, 0, 0, 1, 3), (4, 2, 1), (0, 2, 4), s); t = [b.tens(c)[0] for c in range(5)]; l = [b.dual(c) for c in range(5)]; r = dict(seed=s, relation=b.check(), fam=[b.fam(c) for c in range(5)], tens_h1=[t[c][2] + l[-c % 5][2] for c in range(5)], tens_h2=[t[c][3] + l[-c % 5][1] for c in range(5)], h0=max(max(x[:2]) for x in t), h3=[x[0] for x in l], onto=[v[-2:] for v in b.onto(5)], up=[F.rank(y) for y in H.yukawa(b, 2, 0)]); o["zero_height"].append(r); print(r)
    o["height_limit"] = [dict(y=y, limit_GeV=float(np.sqrt(1e-25) / y * 2e16)) for y in (1e-3, 1e-2, 1e-1)]; print(o["height_limit"]); json.dump(o, open("../data/toe_pass13196_low.json", "w"), indent=1)
