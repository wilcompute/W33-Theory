"""Pass 13139d2: which space did the worlds invent?  Regrow every found genome (rules only, no invention), count partners of inner
texts per letter and families per inner pair, and compare with the three basic alloy patterns of fives and sixes:
 A15 12:2 14:6 | Z (Zr4Al3) 12:3 14:2 15:2 | C15 12:4 16:2   (partners : number of places)."""
import json
from collections import Counter

import numpy as np
from toe_pass13139_invent import grow

R = json.load(open("../data/toe_pass13139_invent.json")) + json.load(open("../data/toe_pass13139_invent2.json"))
out = []
for w in R:
    for x in w["found"]:
        if x["goes_on"][1] != "flat?":
            continue
        rule = {(tuple(a), b): c for a, b, c in x["table"]}
        deg = {(a, b): c for a, b, c in x["pairs"]}
        n0 = len(rule)
        n, how, used, W = grow(rule, deg, w["K"], 3000, np.random.default_rng(0), x["start"])
        cnt, link, L, at = W
        inner = [v for v in range(n) if not any(at.get((min(v, y), max(v, y))) for y in link[v])]
        z = {}
        for v in inner:
            z.setdefault(L[v], Counter())[len(link[v])] += 1
        tot = Counter(len(link[v]) for v in inner)
        s = set(inner)
        fam = Counter(k for (a, b), k in cnt.items() if a in s and b in s)
        D = []
        for v in inner[:20]:
            seen, fr, g = {v}, {v}, []
            for _ in range(6):
                fr = {y for q in fr for y in link[q]} - seen
                seen |= fr
                g.append(len(seen))
            D.append(g)
        out.append(dict(K=w["K"], seed=w["seed"], tries=x["tries"], texts=n, balls=np.mean(D, 0).round(1).tolist(), how=how, new_rules=len(rule) - n0, rules=len(set(used)), inner=len(inner), partners={str(k): round(v / len(inner), 3) for k, v in sorted(tot.items())}, partners_by_letter={str(k): dict(v) for k, v in z.items()}, families_per_pair=float(sum(k * v for k, v in fam.items()) / sum(fam.values())), kinds=dict(fam)))
json.dump(out, open("../data/toe_pass13139_which.json", "w"), indent=1)
groups = {}
for x in out:
    groups.setdefault((len(x["partners_by_letter"]), x["rules"], tuple(x["partners"]), x["how"]), []).append(x)
for k, v in sorted(groups.items(), key=lambda t: -len(t[1])):
    x = v[0]
    print("times", len(v), "letters", k[0], "rules", k[1], x["how"], "partners", x["partners"], x["partners_by_letter"], "per pair %.4f" % x["families_per_pair"], x["kinds"], "balls", x["balls"])
