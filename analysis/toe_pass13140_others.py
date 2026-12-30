"""Pass 13140e: the other invented spaces.  Regrow the four and five letter worlds of 13139 to many texts; growth of balls
(flat: r^3), kinds of places (balls of 3 steps), and whether each kind recurs evenly (a crystal)."""
import json
from collections import Counter
from multiprocessing import Pool

import numpy as np
from toe_pass13139_invent import grow


def one(x):
    K, y = x
    rule = {(tuple(p), b): c for p, b, c in y["table"]}
    n, how, used, W = grow(rule, {(a, b): c for a, b, c in y["pairs"]}, K, 14000, np.random.default_rng(1), y["start"])
    if W is None:
        return dict(letters=y["letters_used"], rules=len(set(used)), n=n, how=how, start=y["start"])
    link, L = W[1], W[2]

    def balls(v, m):
        seen, fr, g = {v}, {v}, []
        for _ in range(m):
            fr = {b for a in fr for b in link[a]} - seen
            seen |= fr
            g.append(len(seen))
        return g

    B = np.array([balls(v, 9) for v in range(12)], float).mean(0)
    s = Counter((len(link[v]), *balls(v, 3)[1:]) for v in range(400))
    e = [float(np.log(B[i + 1] / B[i]) / np.log((i + 2.5) / (i + 1.5))) for i in range(8)]
    return dict(letters=len(set(L)), rules=len(set(used)), n=n, how=how, partners={str(k): v for k, v in sorted(Counter(len(link[v]) for v in range(1000)).items())}, balls=B.round(1).tolist(), exponent=np.round(e, 2).tolist(), kinds=len(s), kinds_list=[[*k, v] for k, v in s.most_common(12)], start=y["start"])


if __name__ == "__main__":
    J, seen = [], set()
    for nm in ("", "2"):
        for w in json.load(open(f"../data/toe_pass13139_invent{nm}.json")):
            for y in w["found"]:
                k = (y["letters_used"], y["rules"], tuple(y["balls_large"] or ()))
                if y["goes_on"][1] == "flat?" and k not in seen and (y["rules"] != 12 or not any(q[1] == 12 for q in seen)):
                    seen.add(k)
                    J.append((w["K"], y))
    with Pool(4) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("../data/toe_pass13140_others.json", "w"), indent=1)
    for x in R:
        print({k: v for k, v in x.items() if k not in ("start",)}, flush=True)
