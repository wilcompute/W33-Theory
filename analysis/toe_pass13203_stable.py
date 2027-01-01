"""Pass 13203 N: stability by Hoppe's criterion.  on a space with one size, V (c1 = 0) is stable if V, wedge2 V, wedge3 V = dual of wedge2 V, wedge4 V = dual of V have no sections.
 V: six quadrics independent on l = 0.  dual V: sum a_i z_i = 0 has no constant solution.  wedge2 V: kernel of  wedge2 B + A C -> B C  modulo A B (one section).  dual wedge2 V: equal to h0(wedge2 V) by the index, h0 - h1 + h2 - h3 = -9."""
import sys, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_down as D
def row(ix, terms):
    v = np.zeros(len(ix), np.int64)
    for n, f in terms:
        for m, x in f.items(): v[ix[n, m]] = (v[ix[n, m]] + x) % F.P
    return v
def test(s, seed=1):
    q, b, v = D.build(s, 2, seed); MO = D.MO; ix = {}
    for j in range(7):
        for m in MO[2 + (j == 6)]: ix[j, m] = len(ix)
    sh = lambda f, m: {F.add(k, m): x for k, x in f.items()}; R = []
    for i in range(7):
        for j in range(i + 1, 7):
            for m in MO[1 if j == 6 else 0]: R.append(row(ix, [(j, sh(v.f[i], m)), (i, D.neg(sh(v.f[j], m)))]))
    for m in MO[1]: R.append(row(ix, [(j, sh(v.g[j], m)) for j in range(7)]))
    n = len(R); I = [row(ix, [(6, p)]) for p in v.p]; rk = F.rank(np.array(R + I)); h0w = n + len(I) - rk - 1
    jx = {(0, m): i for i, m in enumerate(MO[2])}; L = [row(jx, [(0, f)]) for f in v.f[:6]] + [row(jx, [(0, sh(v.f[6], m))]) for m in MO[1]]; h0 = len(L) - F.rank(np.array(L))
    h1 = sum(len(v.bars(c)) for c in range(3)); five = sum(len(v.five(c)[3]) for c in range(3)); return dict(support=s, seed=seed, h0_V=int(h0), h0_dual=0, h0_wedge2=int(h0w), h1_wedge2=h1, coupled_fives=five, uncoupled_fives=1, h3_wedge2=int(h0w) - h1 + five + 1 + 9)
if __name__ == "__main__":
    o = [test(int(s), sd) for s in sys.argv[1:] for sd in (1, 2)]
    for x in o: print(x)
    json.dump(o, open("../data/toe_pass13203_stable.json", "w"), indent=1)
