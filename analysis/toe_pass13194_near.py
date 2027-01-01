"""Pass 13194 C2: fat points near the clean case and near every case that is a bundle outside finitely many points.  gentle zero patterns only; keep everything with fewer triplets than doublets and a coupled doublet."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13194_higgs as H
import toe_pass13194_fat as T
F.P = H.P = 31
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); r = np.random.default_rng(500 + part); G = [x for x in json.load(open("../data/toe_pass13194_four.json")) if x["row"] == [0, 2, 0]]; t0 = time.time(); n = 0; R = []; st = {}
    while time.time() - t0 < sec:
        g = G[r.integers(len(G))]
        if r.random() < .5: g = dict(be=[0, 1, 2, 3, 4], o=[0, 1, 4], ga=[0, 2, 3])
        b = T.sparse(tuple(g["o"]), tuple(g["be"]), tuple(g["ga"]), r, r.choice([0, .07, .15, .25], 3)); n += 1
        if b is None or not T.small(b): continue
        t1, t2, t3 = (b.tens(c)[0] for c in (1, 2, 3)); k = str((t1[2], t2[2], t2[3], t3[3])); st[k] = st.get(k, 0) + 1
        if t1[2] >= t2[2] or t1[1] or t2[1] or not (t2[3] or t3[3]): continue
        on = b.onto(7)
        if not (T.points(on[0]) and T.points(on[1])): continue
        Y = {nm: [F.rank(y) for y in H.yukawa(b, H.MODE[x], H.MODE[z])] for nm, x, z in (("Qu", "Q", "u"), ("Qd", "Q", "d"), ("LN", "L", "N"), ("Le", "L", "e"))}; left = [x for x in range(5) if x not in [(-t) % 5 for t in b.o]]
        R.append(dict(o=b.o, be=b.be, ga=b.ga, left=left, by=[b.tens(c)[0][2] for c in range(5)], h0=[b.tens(c)[0][1] for c in range(5)], onto=on, Y=Y, M=b.M.tolist(), x=b.x.tolist(), K=b.K.tolist()))
    json.dump(dict(n=n, stat=st, R=R), open("C:/Users/wiljd/AppData/Local/Temp/near_%d.json" % part, "w")); print(part, n, len(R), [x for x in sorted(st.items()) if x[0].startswith(("(0", "(1"))][:16])
