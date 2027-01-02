"""Pass 13206 D: is there another way to a light charm quark that keeps V_td?  each of the seven strengths, and some groups, turned up or down by 100.
 usage: part (0..7)  ->  Temp/ways_part.json ;  join -> data"""
import sys, json, glob
import numpy as np
T = "C:/Users/wiljd/AppData/Local/Temp/"; D = "../data/toe_pass13206_ways.json"
W = {"start": {}}; W.update({"%s%s" % (n, "+-"[j]): {i: 2 - 4 * j} for i, n in enumerate("abcdefg"[:7]) for j in (0, 1)}); W["A: d e f g +"] = {3: 2, 4: 2, 5: 2, 6: 2}; W["q: c f +"] = {2: 2, 5: 2}
if __name__ == "__main__":
    if sys.argv[1] == "join":
        r = sum((json.load(open(f)) for f in sorted(glob.glob(T + "ways_[0-9]*.json"))), []); o = []
        for w in W:
            y = [x for x in r if x["way"] == w]
            if y: o.append(dict(way=w, n=len(y), **{k: float(np.exp(np.median([np.log(x[k] + 1e-300) for x in y]))) for k in ("ct", "sb", "Vtd", "Vub", "Vcb", "sind")}, kappa=float(np.exp(np.median([np.log(x["Vtd"] / x["ct"] ** 2) for x in y]))))); print({k: (v if isinstance(v, (int, str)) else "%.2g" % v) for k, v in o[-1].items()})
        json.dump(o, open(D, "w"), indent=1)
    else:
        import toe_pass13206_complex as C, itertools
        k = int(sys.argv[1]); r = []
        for i, (w, sd) in enumerate(itertools.product(W, range(3))):
            if i % 6 != k: continue
            u = np.zeros(7)
            for a, b in W[w].items(): u[a] = b
            try: g = np.random.default_rng(7100 + sd).normal(size=800); t = C.tables(C.member(u, g)); x = C.numbers(t["U"], t["D"], t["E"]); a = np.linalg.svd(t["U"])[0]; b = np.linalg.svd(t["D"])[0]; r.append(dict(way=w, seed=sd, Vtd=float(abs(a[:, 0].conj() @ b[:, 2])), **{k: float(x[k]) for k in ("ct", "sb", "Vub", "Vcb", "sind")}))
            except (ValueError, IndexError, TypeError, np.linalg.LinAlgError) as e: print(w, sd, repr(e)[:60])
            json.dump(r, open(T + "ways_%d.json" % k, "w"))
