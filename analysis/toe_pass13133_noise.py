"""Pass 13133b3: extra records in dice worlds = dice noise per kept wave.
fit   : excess over the smooth world with the same number of waves n, per wave, = a (N/n)^-b, from N=1500, 3000
blind : prediction for N=6000 written to file before that world is computed; check compares."""
import glob
import json
import sys

import numpy as np
from toe_pass13133_smooth import total


def table(d, Ns, ls=(0.4,)):
    T = []
    for N in Ns:
        R = [r for p in glob.glob(f"data/toe_pass13133_waves_{d}_{N}_*.json") for r in json.load(open(p))]
        for l in ls:
            for f in (1.0, 0.5, 0.25, 0.125):
                q = [(x["waves"], x["S"]) for r in R for x in r["rows"] if x["f"] == f and x["l"] == l]
                if q:
                    n, S = np.mean(q, 0)
                    T.append((N, l, f, n, S, total(d, round(n), l, False, 0.1)[1], np.std([v for _, v in q]) / len(q) ** 0.5))
    return np.array(T)


def fit(T):
    T = T[T[:, 2] >= 0.25]
    N, n, ex = T[:, 0], T[:, 3], T[:, 4] - T[:, 5]
    return np.polyfit(np.log(N / n), np.log(ex / n), 1)


if __name__ == "__main__":
    if sys.argv[1] == "fit":
        out = {}
        for d in (3, 4):
            T = table(d, (1500, 3000))
            b, la = fit(T)
            out[d] = dict(power=float(b), a=float(np.exp(la)), rows=[[float(v) for v in t] for t in T])
            print(d, "noise per wave = %.3f * (events per wave)^%.2f" % (np.exp(la), b))
            for t in T:
                print("  N %d l %.1f f %.3f waves %.0f measured %.2f+-%.2f smooth %.2f excess/wave %.3f fit %.3f" % (t[0], t[1], t[2], t[3], t[4], t[6], t[5], (t[4] - t[5]) / t[3], np.exp(la) * (t[0] / t[3]) ** b))
        # prediction for N=6000, ticks taken from N^(1/d) growth of the measured ones
        for d in (3, 4):
            h = np.mean([r["ticks"] for p in glob.glob(f"data/toe_pass13133_waves_{d}_3000_*.json") for r in json.load(open(p))]) * 2 ** (1 / d)
            pr = {}
            for f in (1.0, 0.5, 0.25):
                n = f * 6000 / h
                pr[f] = float(total(d, round(n), 0.4, False, 0.1)[1] + n * out[d]["a"] * (6000 / n) ** out[d]["power"])
            out[d]["blind_6000"] = pr
            print(d, "blind prediction N=6000, l=.4:", {k: round(v, 2) for k, v in pr.items()})
        json.dump(out, open("data/toe_pass13133_noise.json", "w"), indent=1)
    else:
        P = json.load(open("data/toe_pass13133_noise.json"))
        res = {}
        for d in (3, 4):
            try:
                T = table(d, (6000,))
            except Exception as e:
                print(d, e)
                continue
            for t in T:
                if t[2] >= 0.25:
                    print(d, "f", t[2], "measured %.2f +- %.2f" % (t[4], t[6]), "predicted %.2f" % P[str(d)]["blind_6000"][str(t[2])], "smooth alone %.2f" % t[5])
                    res[f"{d},{t[2]}"] = [float(t[4]), float(t[6]), P[str(d)]["blind_6000"][str(t[2])], float(t[5])]
        json.dump(res, open("data/toe_pass13133_blind.json", "w"), indent=1)
