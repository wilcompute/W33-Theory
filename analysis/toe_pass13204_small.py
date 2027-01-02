"""Pass 13204 C: the reason.  lemma: suppose matter can be written without two of the seven components b_j, b_k.  then it lives in S = kernel( B without b_j, b_k -> C ), a sheaf of rank 4 inside V.
 a coupling of three matter fields is a class in the fifth exterior power of S, and that is zero for rank 4.  the Higgs must need b_j or b_k, otherwise it would couple to nothing.
 test on every model: pairs (j,k) avoided by all d-bars (then u d d = 0);  by three doublets (e L L = 0);  by both (Q d L = 0 as well).  is S onto C on the space?  the remaining f must have no common zero: R'' finite."""
import sys, json, itertools, collections
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_down as D
import toe_pass13203_members as E
import toe_pass13204_why as Y
def onto(b, J):
    """b_1..b_5 are f[0..4], b_0 is f[5]"""
    g = b["gens"]; keep = [g[(j - 1) % 6] for j in range(6) if j not in J] + g[6:]; return not any(E.dim(keep, 7))
def test(s, seed=1):
    q, b, v = D.build(s, 2, seed); rk = lambda A: int(F.rank(A.copy())) if A.size else 0; M = {}
    for c in (1, 0):
        ix, R = Y.exact(v, c); B = v.bars(c); X = np.zeros((len(B), len(ix)), np.int64)
        for i, x in enumerate(B):
            for k, a in x.items(): X[i, ix[k]] = a
        M[c] = (ix, R, np.vstack([R, X]))
    o = {}
    for J in itertools.combinations(range(7), 2):
        l = []
        for c in (1, 0): ix, R, A = M[c]; I = [i for k, i in ix.items() if k[0][1] in J]; l.append(rk(A[:, I]) - rk(R[:, I]))
        if l[0] == 0 or l[1] <= 1: o["%d%d" % J] = l + [onto(b, J) if 6 not in J else False]
    return o
if __name__ == "__main__":
    part, parts = map(int, sys.argv[1:3]); R = json.load(open("../data/toe_pass13203_down.json"))["rows"]; o = []
    for x in R[part::parts]: o.append(dict(support=x["support"], up=x["up"], down=x["down"], lepton=x["lepton"], udd=x["udd"], QdL=x["QdL_span"], keepL=x["QdL_span"] == 1 and x["eWW"] == 0, pairs=test(x["support"])))
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/small_%d.json" % part, "w"))
