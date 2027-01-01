"""Pass 13198 C: for the classes with zero neutrino table: put back as many terms as possible without losing the class (greedy, several orders), then the fourth order proton couplings, including those with one N (N u d d, N Q d L, N e L L), on the maximal patterns."""
import ast, json, sys
import numpy as np
import toe_pass13197_quartic as Q
import toe_pass13198_texture as X
def good(sh, drop, dq, a, hh, want, seed=7):
    r = X.build(sh, drop, seed, dq)
    if not all(r.c) or r.dims(3) != [3] * 5 or sum(r.dims(7)): return None
    h, t = X.table(r); return r if any(x[0] == a and x[1] == hh and x[2] == want for x in t) else None
def grow(sh, drop, dq, a, hh, want, g):
    for t in [("t", x) for x in g.permutation(len(drop))]: pass
    D, DQ = set(drop), set(dq); L = [(0, x) for x in D] + [(1, x) for x in DQ]
    for i in g.permutation(len(L)):
        k, x = L[i]; d, q = (D - {x}, DQ) if k == 0 else (D, DQ - {x})
        if good(sh, d, q, a, hh, want): D, DQ = d, q
    return D, DQ
if __name__ == "__main__":
    part = int(sys.argv[1]); g = np.random.default_rng(part); W = json.load(open("C:/Users/wiljd/AppData/Local/Temp/tex_%d.json" % part))["o"]; o = []
    for key, v in W.items():
        sh, hh, a, t = ast.literal_eval(key)
        if t not in ([1, 0, 1, 1], [1, 0, 3, 3], [1, 0, 2, 1]) or (sh, hh) not in ((1, 1), (1, 4), (1, 2), (0, 1)): continue
        for e in v["ex"][:2]:
            drop = {ast.literal_eval(x) for x in e["drop"]}; dq = {ast.literal_eval(x) for x in e["dq"]}; D, DQ = grow(sh, drop, dq, a, hh, t, g); r = [good(sh, D, DQ, a, hh, t, s) for s in (7, 8)]; q = Q.study(r[0], a, hh)
            o.append(dict(sh=sh, h=hh, a=a, tables=t, zeros=len(D), zerosQ=len(DQ), other_seed=r[1] is not None, QQQL=q["QQQL"]["rank"], uude=q["uude"]["rank"], drop=sorted(map(str, D)), dq=sorted(map(str, DQ)))); print([o[-1][k] for k in ("sh", "h", "a", "tables", "zeros", "zerosQ", "other_seed", "QQQL", "uude")], flush=True)
            json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/min_%d.json" % part, "w"))
