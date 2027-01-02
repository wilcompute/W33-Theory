"""Pass 13205 A: free search over the strengths of all seven terms.  stage 'random': strengths 10^u, u uniform in [-3,0].   stage 'hunt': for fixed dice, change the seven exponents step by step (simple evolution) to lower
 cost = miss (rms in powers of ten over seven measured numbers) + weight * how far the lightest coloured five falls below its usual value (3e-4 of the heaviest, median at equal strengths)."""
import sys, json, time
import numpy as np
import toe_pass13205_fast as Q
T = "C:/Users/wiljd/AppData/Local/Temp/free_%s_%d.json"; REF = 3e-4
def cost(x, wt): return Q.miss(x) + wt * max(0., np.log10(REF / max(x["colour"], 1e-16)))
if __name__ == "__main__":
    mode, part, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); r = np.random.default_rng(1000 + part); o = []; t0 = time.time(); n = 0
    while time.time() - t0 < secs:
        try:
            if mode == "random": x = Q.one(10 ** r.uniform(-3, 0, 7), int(r.integers(1, 10 ** 6))); o.append(x)
            else:
                wt = float(mode[4:]); sd = int(r.integers(1, 10 ** 6)); u = r.uniform(-2, 0, 7); b = Q.one(10 ** u, sd); c = cost(b, wt); h = .8
                for _ in range(28):
                    v = u + r.normal(size=7) * h; v = np.clip(v - v.max(), -5, 0); x = Q.one(10 ** v, sd); d = cost(x, wt); n += 1
                    if d < c: u, b, c = v, x, d; h = min(h * 1.3, 1.5)
                    else: h = max(h * .9, .1)
                o.append(dict(b, cost=c)); print("%.2f miss %.2f colour %.1e" % (c, Q.miss(b), b["colour"]), np.round(u, 1).tolist(), flush=True)
        except (ValueError, IndexError, np.linalg.LinAlgError) as e: n += 1; continue
        if len(o) % 10 == 0 or mode != "random": json.dump(o, open(T % (mode, part), "w"))
    json.dump(o, open(T % (mode, part), "w")); print("done", len(o))
