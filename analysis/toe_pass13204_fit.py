"""Pass 13204 O: how well does one knob do, said fairly.  for every knob setting: gaussian in the logarithms fitted to the samples, and the log likelihood (base 10) of the measured numbers, against the same with the knob at 1.  merges the samples into one data file.
 measured = ratios and mixings run to about 1e16 GeV, rounded."""
import glob, json, sys
import numpy as np
T = "C:/Users/wiljd/AppData/Local/Temp/"; ME = dict(ct=.003, sb=.018, mutau=.059, etau=2.8e-4, Vcb=.04, Vub=.0035, Vus=.225)
def load():
    X = [dict(x, knob="A", k=x["kappa"], flat=0) for f in sorted(glob.glob(T + "scan_*.json")) for x in json.load(open(f))] + [x for f in sorted(glob.glob(T + "knobs_*.json")) for x in json.load(open(f))]
    return [{a: x[a] for a in ("knob", "k", "flat", "seed", "ct", "sb", "mutau", "etau", "btau", "Vtb", "Vcb", "Vub", "Vus", "Vud")} for x in X]
def table(X):
    o = []
    for key in sorted({(x["flat"], x["knob"], x["k"]) for x in X}):
        S = [x for x in X if (x["flat"], x["knob"], x["k"]) == key]; L = np.array([[np.log10(x[a]) for a in ME] for x in S]); m, s = L.mean(0), L.std(0, ddof=1); z = (np.log10(list(ME.values())) - m) / s; ll = -z ** 2 / 2 - np.log(s * np.sqrt(2 * np.pi)); o.append(dict(flat=key[0], knob=key[1], k=key[2], n=len(S), median={a: float(np.median([x[a] for x in S])) for a in list(ME) + ["btau", "Vtb"]}, z=dict(zip(ME, z.round(2).tolist())), loglike=float(ll.sum() / np.log(10))))
    return o
if __name__ == "__main__":
    X = load(); t = table(X); json.dump(dict(measured=ME, samples=X, table=t), open("../data/toe_pass13204_fit.json", "w"), indent=0)
    for r in t: print(r["flat"], r["knob"], r["k"], r["n"], "LL10 %.1f" % r["loglike"], {a: "%.2g" % v for a, v in r["median"].items()}, list(r["z"].values()))
