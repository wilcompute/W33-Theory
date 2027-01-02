"""Pass 13204 B: why do the dangerous couplings vanish?  each doublet and each d-bar is a list of seven components b_0..b_6.
 for every block j: how many of the states can be written WITHOUT component j (up to exact pieces)?  leaks[j] = (d-bars, doublets) that need component j."""
import sys, json, itertools
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_down as D
import toe_pass13203_parity as T
def exact(v, c):
    """all elements of B C of charge c that are exact or zero on the space, and the index"""
    gens = v.BC(); ix = v.space(gens, c); pr = list(itertools.combinations(range(7), 2)); B2 = [((i, j), v.db[i] + v.db[j], v.sb[i] + v.sb[j] + 2 * v.dt) for i, j in pr]; DD = {(i, j): [(("b", j), v.f[i]), (("b", i), D.neg(v.f[j]))] for i, j in pr}; DA = {"ac": [(("b", j), v.g[j]) for j in range(7) if v.g[j]]}
    return ix, np.array(v.ideal(gens, c, ix) + v.image(B2, DD, c, ix)[0] + v.image([("ac", 1, v.ga + 2 * v.dt)], DA, c, ix)[0], np.int64)
def leaks(v, which=None):
    out = {}; rk = lambda A: int(F.rank(A.copy())) if A.size else 0
    for c in (1, 0):
        ix, R = exact(v, c); B = v.bars(c); X = np.zeros((len(B), len(ix)), np.int64)
        for i, b in enumerate(B):
            for k, a in b.items(): X[i, ix[k]] = a
        for j in range(7): J = [i for k, i in ix.items() if k[0][1] == j]; out.setdefault(j, []).append(rk(np.vstack([R, X])[:, J]) - rk(R[:, J]))
    return out
def scan(s, seed=1):
    q, b, v = D.build(s, 2, seed); return leaks(v)
if __name__ == "__main__":
    part, parts = map(int, sys.argv[1:3]); R = json.load(open("../data/toe_pass13203_down.json"))["rows"]; o = []
    for x in R[part::parts]: o.append(dict(support=x["support"], up=x["up"], down=x["down"], lepton=x["lepton"], udd=x["udd"], keepL=x["QdL_span"] == 1 and x["eWW"] == 0, leaks=scan(x["support"])))
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/why_%d.json" % part, "w")); print(part, len(o))
