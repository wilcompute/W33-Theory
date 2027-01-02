"""Pass 13205 F: explicit members.  dice fixed, the seven strengths are moved from the two knob point (p = 30, q = 100) until all eight measured numbers (seven plus bottom/tau = .8) fit, while the lightest coloured five may not fall below its usual value 2.5e-3 of the heaviest (median at equal strengths).
 cost = rms miss in powers of ten + .5 * shortfall.   also counts how many dice are tried, so that the yield can be quoted."""
import sys, json, time
import numpy as np
import toe_pass13205_fast as Q
REF = 2.5e-3; ALL = dict(Q.ME, btau=.8); miss = lambda x: float(np.sqrt(np.mean([np.log10(x[k] / ALL[k]) ** 2 for k in ALL]))); cost = lambda x: miss(x) + .5 * max(0., np.log10(REF / max(x["colour"], 1e-16)))
if __name__ == "__main__":
    part, secs = int(sys.argv[1]), float(sys.argv[2]); r = np.random.default_rng(9000 + part); o = []; tried = 0; screened = []; t0 = time.time(); u0 = np.array([-2, -3.5, 0, -2, -2, 0, -2.])
    while time.time() - t0 < secs:
        u = u0.copy(); best = (9., 0)
        for _ in range(12):          # screen twelve dice at the two knob point, keep the best
            k = int(r.integers(1, 10 ** 7)); tried += 1
            try: x = Q.one(10 ** u, k)
            except (ValueError, IndexError): continue
            if x["bars"] == [4, 3]: screened.append(dict(seed=k, miss=miss(x), colour=x["colour"], Vus=x["Vus"])); best = min(best, (cost(x), k))
        sd = best[1]
        try:
            b = Q.one(10 ** u, sd); c = first = cost(b); h = .6; n = 0
            while n < 60 and time.time() - t0 < secs:
                v = u + r.normal(size=7) * h * (r.random(7) < .5); v = np.clip(v - v.max(), -6, 0); n += 1
                try: x = Q.one(10 ** v, sd)
                except (ValueError, IndexError): continue
                if x["bars"] != [4, 3]: continue
                d = cost(x)
                if d < c: u, b, c = v, x, d; h = min(h * 1.3, 1.2)
                else: h = max(h * .93, .08)
                if n == 25 and c > .8: break
        except (ValueError, IndexError): continue
        json.dump(dict(tried=tried, screened=screened), open('C:/Users/wiljd/AppData/Local/Temp/huntscreen_%d.json' % part, 'w')); o.append(dict(b, cost=c, miss=miss(b), first=first, steps=n, power=u.tolist())); print("%.2f miss %.2f colour %.1e from %.2f" % (c, miss(b), b["colour"], first), {k: "%.2g" % b[k] for k in ALL}, np.round(u, 1).tolist(), flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/hunt_%d.json" % part, "w"))
