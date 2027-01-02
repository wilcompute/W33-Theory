"""Pass 13207 K: control for the rule 'matter that lifts to P5 has no three matter coupling'.  other supports of the Higgs quartic from the scan of 13203/13204, among them 53570 where a dangerous coupling or QQQL is known to be non zero, and the family 16960..16999.
 per support: number of fives on the space and number that lift in the lepton sector and the down sector; largest entry of each dangerous table restricted to three lifted waves (must be zero), and without restriction."""
import json, sys
import numpy as np
import toe_pass13206_complex as C
import toe_pass13207_who as W
Z = C.Z; J = json.load(open("../data/toe_pass13203_down.json")); S = J["parity"]; safe = {x["support"] for x in S}; BAD = [x for x in J["rows"] if x["support"] not in safe and x["up"] >= 2]          # the others: a dangerous coupling is there
def run(F, seed):
    r = np.random.default_rng(seed); s = Z.M({tuple(map(int, m)): r.normal() for m in F}, r); P0, ix0, X0 = W.lifted(s, 0); P1, ix1, X1 = W.lifted(s, 1); i5, lam, _ = C.top(s, 0); t = {c: s.tens(c) for c in range(3)}; Qd = Z.table(s, t[2], (ix1, X1), (ix0, X0), i5, lam); eL = Z.table(s, t[0], (ix0, X0), (ix0, X0), i5, lam); ud = Z.table(s, t[1], (ix1, X1), (ix1, X1), i5, lam); m = lambda A: float(np.abs(A).max()) if A.size else 0.; big = m(Qd)
    return dict(L=[len(X0), len(P0)], d=[len(X1), len(P1)], all=[m(Qd) / big, m(eL) / big, m(ud) / big], lifted=[m(np.einsum("tab,xa,yb->txy", Qd, P1, P0)) / big, m(np.einsum("tab,xa,yb->txy", eL, P0, P0)) / big, m(np.einsum("tab,xa,yb->txy", ud, P1, P1)) / big])
if __name__ == "__main__":
    if sys.argv[1] == "join":
        import glob
        o = sum((json.load(open(f)) for f in sorted(glob.glob("C:/Users/wiljd/AppData/Local/Temp/control_*.json"))), []); o = list({x["support"]: x for x in o}.values()); full = lambda x: min(x["L"][0] - 1, x["L"][1]) + x["d"][1] == x["L"][0] - 1 + x["d"][0]; a = [x for x in o if x["support"] in safe]; b = [x for x in o if x["support"] not in safe]; print("safe", len(a), "all matter lifts", sum(map(full, a)), "| others", len(b), "all matter lifts", sum(map(full, b)), "| largest coupling of three lifted waves", max(max(x["lifted"]) for x in o)); json.dump(dict(safe=a, others=b), open("../data/toe_pass13207_control.json", "w"), indent=1); sys.exit()
    k, n = int(sys.argv[1]), int(sys.argv[2]); o = []; bad = len(sys.argv) > 3; S = [x for i, x in enumerate(BAD) if i % (len(BAD) // 36) == 0] if bad else S
    for x in S[k::n]:
        F = ["".join(map(str, m)) for m in x["F"]]
        try: y = run(F, 1)
        except (ValueError, IndexError, TypeError, np.linalg.LinAlgError, ZeroDivisionError) as e: print(x["support"], repr(e)[:60]); continue
        o.append(dict(support=x["support"], udd=x["udd"], QdL_span=x["QdL_span"], up=x["up"], **y)); print(x["support"], "known udd", x["udd"], "QdL", x["QdL_span"], "L", y["L"], "d", y["d"], "QdL eLL udd all", ["%.0e" % a for a in y["all"]], "lifted", ["%.0e" % a for a in y["lifted"]], flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/control_%s%d.json" % ("b" if bad else "", k), "w"))
