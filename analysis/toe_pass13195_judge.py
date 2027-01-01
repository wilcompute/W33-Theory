"""Pass 13195 E: judge every case without coloured twin: up table, down and lepton tables, proton rule."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_exact as E
import toe_pass13195_couple as C
def judge(b): u = C.up(b); mix = max([F.rank(sum(int(x) * y for x, y in zip(np.random.default_rng(k).integers(1, F.P, len(u)), u)) % F.P) for k in range(3)]) if u else 0; d, _ = C.down(b); return dict(up=[F.rank(y) for y in u], up_general=mix, **d, doub=b.spec()["doub"]["five"], trip=b.spec()["trip"]["five"])
if __name__ == "__main__":
    F.P = 101; part = int(sys.argv[1]); J = []
    for i in range(6):
        for r in json.load(open(E.TMP + "ex_%d.json" % i))["R"]: J.append((r["be"], r["ga"], r["conds"], (0, 0, 0), 11))
    S = {}
    for i in range(6):
        for r in json.load(open(E.TMP + "top_%d.json" % i))["R"]:
            k = str((r["be"], r["ga"], sorted(r["up"]), r["doub"], r["coker"])); S.setdefault(k, [])
            if len(S[k]) < 2: S[k].append((r["be"], r["ga"], r["conds"], r["pz"], r["seed"]))
    J += [x for v in S.values() for x in v]; o = []
    for n, (be, ga, c, pz, s) in enumerate(J):
        if n % 6 != part: continue
        b = G.W(be, E.O, ga, np.random.default_rng(s), tuple(map(tuple, c)), tuple(pz)); o.append(dict(be=be, ga=ga, conds=c, pz=pz, seed=s, **judge(b))); json.dump(o, open(E.TMP + "ju_%d.json" % part, "w"))
