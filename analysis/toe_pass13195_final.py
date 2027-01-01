"""Pass 13195 F: verification of the main case T and of the generic cases B, C with a large prime.  stability input: no sections of V', wedge2 V', wedge3 V', wedge4 V' (Hoppe)."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_judge as J
CASE = dict(T=((0, 1, 1, 3, 3), (2, 3, 4), ((3, 2),)), T0=((0, 1, 1, 3, 3), (2, 3, 4), ()), B=((1, 1, 2, 2, 3), (0, 2, 3), ()), C=((0, 1, 1, 2, 2), (0, 3, 4), ()), A=((0, 1, 2, 3, 3), (3, 3, 4), ()), S=((0, 0, 0, 1, 3), (0, 2, 4), ()))
make = lambda k, s: G.W(CASE[k][0], (4, 3, 2, 1) if k == "S" else (0, 4, 2, 3), CASE[k][1], np.random.default_rng(s), CASE[k][2])
def stable(b): return dict(V=b.ten()[0], Vdual=b.ten()[3], two=max(max(b.two(c)[0][:2]) for c in range(5)), three=max(b.low(c)[0] for c in range(5)))
def table(b): return dict(h1V=[b.ten(c)[1] for c in range(5)], h1Vd=[b.ten(c)[2] for c in range(5)], fivebar=[b.two(c)[0][2] + b.low(-c % 5)[2] for c in range(5)], five=[b.two(c)[0][3] + b.low(-c % 5)[1] for c in range(5)])
if __name__ == "__main__":
    F.P = int(sys.argv[3]); o = []
    for s in map(int, sys.argv[2].split(",")):
        b = make(sys.argv[1], s); r = dict(case=sys.argv[1], p=F.P, seed=s, relation=b.check(), stable=stable(b), table=table(b), coker=[b.coker(k) for k in (2, 3, 4)], **J.judge(b)); o.append(r); print(r, flush=True)
    import os; f = "../data/toe_pass13195_final.json"; old = [x for x in (json.load(open(f)) if os.path.exists(f) else []) if (x["case"], x["p"], x["seed"]) not in {(y["case"], y["p"], y["seed"]) for y in o}]; json.dump(old + o, open(f, "w"), indent=1)
