"""Pass 13194 E: strengths for the rank four world, one loop, supersymmetric.  below M: three families, one or two pairs of doublets, no coloured twin, one extra pair Q + Q bar (left over, mass free), partners at ms.
 second pair of doublets: mass mH free.  B - L carrier, N pair: no force charge of ours, no effect."""
import json
import numpy as np
import toe_pass13182_unify as U
SM = np.array([41 / 10, -19 / 6, -7.]); MS = np.array([33 / 5, 1., -3.]); HP = np.array([3 / 5, 1., 0]); QP = np.array([1 / 5, 3., 2.])
def miss(M, ms, mH, mQ): L = lambda a, b: np.log(b / a) / 2 / np.pi; return U.A - SM * L(U.MZ, ms) - MS * L(ms, M) - HP * L(mH, M) - QP * L(mQ, M)
if __name__ == "__main__":
    o = {}; Ms = np.logspace(15, 18, 31); ms = np.logspace(3, 8, 21)
    for nm, hs, qs in (("one Higgs pair, Q pair at top", lambda m, M: [M], lambda m, M: [M]), ("two light Higgs pairs, Q pair at top", lambda m, M: [m], lambda m, M: [M]), ("two light Higgs pairs, Q pair free", lambda m, M: [m], lambda m, M: np.logspace(np.log10(m), np.log10(M), 25)), ("all free", lambda m, M: np.logspace(np.log10(m), np.log10(M), 13), lambda m, M: np.logspace(np.log10(m), np.log10(M), 13))):
        R = [(float(np.ptp(v)), float(M), float(m), float(h), float(q), float(v.mean())) for M in Ms for m in ms for h in hs(m, M) for q in qs(m, M) for v in [miss(M, m, h, q)] if v.min() > 1]
        b = min(R); ok = [r for r in R if r[0] < .5]; o[nm] = dict(best=b, working=len(ok), ranges=[[min(r[i] for r in ok), max(r[i] for r in ok)] for i in range(1, 6)] if ok else None); print(nm, "best %.2f M %.1e ms %.1e mH %.1e mQ %.1e 1/alpha %.1f" % b, len(ok), ok and " ".join("%.0e-%.0e" % tuple(x) for x in o[nm]["ranges"]))
    json.dump(o, open("../data/toe_pass13194_meet.json", "w"), indent=1)
