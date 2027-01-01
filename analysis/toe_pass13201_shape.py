"""Pass 13201 E: the charm class (three missing terms).  (1) turn the three terms on with size e, alone and together: is the Higgs pair kept, how do the masses scale?  (2) which kept coefficient, made 20 times smaller, lowers charm / top?"""
import itertools, json
import numpy as np
import toe_pass13200_slope as Z
Z3 = [("A", (1, 2), (0, 0, 0, 0, 2)), ("A", (2, 3), (0, 0, 0, 2, 0)), ("A", (2, 4), (0, 1, 0, 0, 1))]; NM = ("up", "neutrino", "down", "lepton")
def tab(seed, on={}, mod={}, modq={}):
    c, q = Z.coefs(seed)
    for t in Z3: c[t] *= on.get(t, 0)
    for t, v in mod.items(): c[t] *= v
    for t, v in modq.items(): q[t] *= v
    T = Z.tables(c, q); return T if T["up_gap"][0] < 1e-9 and T["down_gap"][0] < 1e-9 else None
if __name__ == "__main__":
    o = dict(on=[], mod=[]); md = lambda z: np.median(z, axis=0)
    for k in (1, 2, 3):
        for on in itertools.combinations(Z3, k):
            v = {e: [tab(s, {t: e for t in on}) for s in range(20, 32)] for e in (1e-2, 1e-3)}
            if any(x is None for z in v.values() for x in z): o["on"].append(dict(on=[Z3.index(t) for t in on], higgs=False)); print(o["on"][-1]); continue
            r = {n: [md([x[n] for x in v[e]]) for e in (1e-2, 1e-3)] for n in NM}; o["on"].append(dict(on=[Z3.index(t) for t in on], higgs=True, value={n: r[n][0].tolist() for n in NM}, slope={n: np.log10(np.maximum(r[n][0], 1e-15) / np.maximum(r[n][1], 1e-15)).tolist() for n in NM})); x = o["on"][-1]; print(x["on"], {n: " ".join("%.0e(%.1f)" % z if z[0] > 1e-13 else "0" for z in zip(x["value"][n], x["slope"][n])) for n in NM})
    S = range(40, 60); rat = lambda T: np.array([T["up"][1] / T["up"][0], T["down"][0] / T["up"][0], T["neutrino"][0] / T["up"][0]]); b = md([rat(tab(s)) for s in S]); print("base charm/top bottom/top nu/top", b.round(3)); o["base"] = b.tolist()
    for t in [t for t in Z.TT if t not in Z3] + [("q", m) for m in Z.TQ if m[0] == 0]:
        z = [tab(s, {}, {} if t[0] == "q" else {t: .05}, {t[1]: .05} if t[0] == "q" else {}) for s in S]; x = md([rat(T) for T in z if T]) / b; o["mod"].append(dict(term=str(t), factor=x.tolist()))
        if x[0] < .5: print(t, x.round(3))
    json.dump(o, open("../data/toe_pass13201_shape.json", "w"), indent=1)
