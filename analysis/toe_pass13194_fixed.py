"""Pass 13194 C3: clean case, exhaustive: let f drop rank along row y at chosen clock-fixed points e_i (one or two conditions), everything else generic.  which charges of tens appear, and do they couple?"""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13194_higgs as H
import toe_pass13194_fat as T
F.P = H.P = 101
def forced(conds, r, case=H.CASE):
    be, o, ga = case["be"], case["o"], case["ga"]; M = r.integers(1, F.P, (3, 5)); bad = set()
    for i, g in conds:
        for j in range(5):
            if (be[j] - ga[g]) % 5 == i: M[g, j] = 0
    b = F.V(be, o, ga, 0, M, None)
    for i, g in conds: bad |= {c for c, u in enumerate(b.un) if u[0] == "F" and u[1][0] == g and u[2][i] == 2}
    bad = sorted(bad); N = F.null(b.K[:, bad].T % F.P, len(b.K)) if bad else np.eye(len(b.K), dtype=np.int64)
    if not len(N): return None
    b.K = N @ b.K % F.P; b.setx(r.integers(0, F.P, len(N))); return b
def report(b):
    Y = {nm: [F.rank(y) for y in H.yukawa(b, H.MODE[x], H.MODE[z])] for nm, x, z in (("Qu", "Q", "u"), ("Qd", "Q", "d"), ("LN", "L", "N"), ("Le", "L", "e"))}; t = [b.tens(c)[0] for c in range(5)]; return dict(by=[x[2] for x in t], coker=[x[3] for x in t], h0=max(max(x[:2]) for x in t), row=b.dual(), fam=b.fam(), Y=Y)
if __name__ == "__main__":
    part, parts = int(sys.argv[1]), int(sys.argv[2]); S = list(itertools.product(range(5), range(3))); L = [(a,) for a in S] + list(itertools.combinations(S, 2)) + [c for c in itertools.combinations(S, 3)]; R = []; L = L[:120] + L[120::4]
    for n, c in enumerate(L):
        if n % parts != part: continue
        b = forced(c, np.random.default_rng(n))
        if b is None or not T.small(b): continue
        t = [b.tens(k)[0] for k in range(5)]
        if not any(x[3] for x in t) or t[1][2] >= t[2][2]: continue
        R.append(dict(conds=c, n=n, **report(b))); json.dump(R, open("C:/Users/wiljd/AppData/Local/Temp/fix_%d.json" % part, "w"))
    json.dump(R, open("C:/Users/wiljd/AppData/Local/Temp/fix_%d.json" % part, "w")); print(part, len(R))
