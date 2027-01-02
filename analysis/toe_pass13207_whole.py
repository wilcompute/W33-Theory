"""Pass 13207 L: where is the field V torn on P5?   Z = common zeros of the seven f_j (none of them on our space).  a matter wave that lifts is a wave on U = P5 minus Z, and three of them multiply to a class in H3(U, O).
 exact sequence:  0 = H3(P5,O) -> H3(U,O) -> H4_Z(P5,O) -> H4(P5,O) = 0,  and H^i_Z(O) = 0 for i below the codimension of Z.   so:  Z only points (codimension 5): the coupling of three lifted waves is zero.   Z contains a line (codimension 4): it may be non zero.
 test: number of missing polynomials in degrees 5, 6, 7.  constant = points (the number of them), growing by one per degree = a line.
 supports: the 61 of toe_pass13207_control.py."""
import json, itertools
import numpy as np
import toe_pass13206_complex as C
Z = C.Z; L = {d: [m for m in Z.MO[d] if m[0] == 0] for d in range(2, 8)}
def missing(F, seed=1, deg=7):
    r = np.random.default_rng(seed); s = Z.M({tuple(map(int, m)): r.normal() for m in F}, r); ix = {m: i for i, m in enumerate(L[deg])}; R = []
    for f in s.f[:6]:
        f = {m: a for m, a in f.items() if m[0] == 0}
        for q in L[deg - 2]:
            v = np.zeros(len(ix), complex)
            for m, a in f.items(): v[ix[Z.add(m, q)]] += a
            R.append(v)
    x = np.linalg.svd(np.array(R), compute_uv=False); k = int((x > 1e-9 * x[0]).sum()); return len(ix) - k
if __name__ == "__main__":
    d = json.load(open("../data/toe_pass13207_control.json")); J = {x["support"]: x for x in json.load(open("../data/toe_pass13203_down.json"))["rows"]}; o = []
    for g in ("safe", "others"):
        for x in d[g]: F = ["".join(map(str, m)) for m in J[x["support"]]["F"]]; h = [missing(F, 1, k) for k in (5, 6, 7)]; o.append(dict(support=x["support"], group=g, missing=h, tear="points" if h[1] == h[2] else "line" if h[2] - h[1] == h[1] - h[0] == 1 else "other", coupled=max(x["lifted"]) > 1e-6, lifts=x["d"][1] == x["d"][0] and x["L"][1] >= x["L"][0] - 1))
    n = lambda f: sum(map(bool, map(f, o))); print("torn at points:", n(lambda x: x["tear"] == "points"), "of these with a coupling of three lifted waves:", n(lambda x: x["tear"] == "points" and x["coupled"]), "| torn along a line:", n(lambda x: x["tear"] == "line"), "with a coupling:", n(lambda x: x["tear"] == "line" and x["coupled"]), "| safe variants: points", sorted({x["missing"][2] for x in o if x["group"] == "safe"}), "all lift", all(x["lifts"] for x in o if x["group"] == "safe"), "| other variants in which matter fails to lift", n(lambda x: x["group"] == "others" and not x["lifts"]))
    json.dump(o, open("../data/toe_pass13207_whole.json", "w"), indent=1)
