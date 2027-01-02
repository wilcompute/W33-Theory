"""Pass 13209 D: the field equation at higher degree for the refitted world 0_2, with repaired points: error (degree k) on points that were not used for the balancing, and the masses with those lengths."""
import sys, json, time
import numpy as np
import toe_pass13209_mixing as X
import toe_pass13208_refit as R
Y = R.L.Y; C = X.C; k, big, n = map(int, sys.argv[1:4]); name = sys.argv[4]; b = json.load(open("../data/toe_pass13208_refit_%s.json" % name)); M = C.member(np.array(b["power"]), np.array(b["dice"])); t0 = time.time(); T = C.tables(M); o = []
for sd in (3, 21):
    if k == 0: x = R.num(T, R.whites(M, T, n, sd, 0)); F = Y.Field(M, 1, n, sd, steps=0); dev = Y.inherited(F)
    else:
        s = R.L.Eq(M, n, sd, k, big); dev = s.dev[0]; W = {}; A = X.A
        for c in range(3): ix, Q = M.tens(c); W["t%d" % c] = A.white(A.gram(A.harmonic(*A.tens(s, c, ix, Q))))
        for c in (0, 1): ix, Q = M.bars(c); Q = T["V"][1:] @ Q if c == 0 else Q; W["b%d" % c] = A.white(A.gram(A.harmonic(*A.fives(s, c, ix, Q))))
        x = R.num(T, W)
    o.append(dict(seed=sd, error=dev[0], mean=dev[1], worst=R.worst(x), row={a: float(v) for a, v in x.items()})); print(name, "k", k, "error %.3f" % dev[0], "worst x%.2f" % o[-1]["worst"], {a: "%.2g" % x[a] for a in R.K}, round(time.time() - t0), "s", flush=True)
json.dump(dict(k=k, name=name, rows=o), open("../data/toe_pass13209_hym_%s_%d.json" % (name, k), "w"), indent=1)
