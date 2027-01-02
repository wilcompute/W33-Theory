"""Pass 13207 J: a world with everything.  tree tables of the 13205 members + one string source of absolute size e (toe_pass13207_onesource.py).  twelve numbers.
 27 complex source numbers of ordinary random size: start from the best of many draws, then move them; cost = worst miss + penalty if they stop looking like ordinary random numbers (mean square far from 1).
 with the ruler of toe_pass13207_fibre.py the tree tables would change by the factors given there; not redone here."""
import json, sys
import numpy as np
import toe_pass13206_complex as C
import toe_pass13207_onesource as O
K = O.R + ("J",)
def tables(b): t = C.tables(C.member(np.array(b["power"]), np.concatenate([b["dice"], np.zeros(400)]))); n = [np.linalg.svd(t[k], compute_uv=False)[0] for k in "UD"]; return t["U"] / n[0], t["D"] / n[1], t["E"] / n[1]
def one(tab, x, e, tb): g = (x[:27] + 1j * x[27:]).reshape(3, 3, 3) / 2 ** .5; y = e / (.0125 * tb); n = C.numbers(tab[0] + e * g[0], tab[1] + y * g[1], tab[2] + y * g[2]); return np.array([n[k] / O.TG[k] for k in O.R] + [abs(n["J"]) / C.JM]), n
def cost(tab, v): q, _ = one(tab, v[:54], np.exp(v[54]), 1.3 + 2 / (1 + np.exp(-v[55]))); L = np.abs(np.log10(q + 1e-30)); return L.max() + .3 * np.sqrt((L ** 2).mean()) + .5 * max(0, (v[:54] ** 2).mean() - 1.2)
if __name__ == "__main__":
    o = []
    for i, b in enumerate(json.load(open("../data/toe_pass13205_evolve.json"))[:5]):
        tab = tables(b); r = np.random.default_rng(i); c, v = min(((cost(tab, v), v) for v in (np.concatenate([r.normal(size=54), [np.log(2e-5) + .5 * r.normal(), r.normal()]]) for _ in range(3000))), key=lambda x: x[0]); first = c; h = .2
        for _ in range(9000):
            w = v + h * r.normal(size=56) * (r.random(56) < .15); d = cost(tab, w)
            if d < c: c, v = d, w; h = min(h * 1.1, .5)
            else: h = max(h * .998, .005)
        q, n = one(tab, v[:54], np.exp(v[54]), 1.3 + 2 / (1 + np.exp(-v[55]))); W = lambda q: float(10 ** np.abs(np.log10(q)).max()); o.append(dict(member=i, worst=W(q), e=float(np.exp(v[54])), T=float(-v[54] / 2 / np.pi), tanb=float(1.3 + 2 / (1 + np.exp(-v[55]))), meansquare=float((v[:54] ** 2).mean()), tables=[[np.real(t).tolist(), np.imag(t).tolist()] for t in tab], x=v.tolist(), numbers={k: float(n[k]) for k in K})); print(i, "worst x%.2f" % o[-1]["worst"], "e %.1e T %.2f tanb %.1f ms %.2f" % (o[-1]["e"], o[-1]["T"], o[-1]["tanb"], o[-1]["meansquare"]), {k: "%.2g" % n[k] for k in K}, flush=True)
    o.sort(key=lambda x: x["worst"]); json.dump(o, open("../data/toe_pass13207_fit.json", "w"), indent=1)
