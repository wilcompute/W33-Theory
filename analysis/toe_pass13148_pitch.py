"""Pass 13148d3: reads bell.py results.  The dents of a smooth world come in tight groups of 10 and 24; find the tightest such groups and follow their
pitch w^2 to pair length zero (error ~ length^2).  Smooth answer 8 and 15.  Also: how many other notes lie among them."""
import json

import numpy as np

rows = []
for f in ("120", "300s", "600s", "1200s"):
    q = json.load(open(f"../data/toe_pass13148_bell_{f}.json"))
    x = np.sort(q["all"])
    r = dict(texts=q["texts"], pair=q["mean_pair"], lowest=float(x[0]))
    for n in (10, 24):
        m = n if n == 10 else 20
        w = [(x[i + m - 1] - x[i]) for i in range(len(x) - m + 1)]
        if w:
            i = int(np.argmin(w))
            r[f"group{n}"], r[f"width{n}"] = float(np.median(x[i : i + m])), float(w[i])
    r["others_below"] = int((x < r["group10"] - r["width10"]).sum())
    rows.append(r)
    print(r)
ex = {}
for n, want in ((10, 8), (24, 15)):
    s = [(r["pair"] ** 2, r[f"group{n}"]) for r in rows if r["texts"] >= 600]
    ex[str(n)] = dict(limit=float(s[1][1] - (s[0][1] - s[1][1]) / (s[0][0] - s[1][0]) * s[1][0]), smooth=want)
print(ex)
json.dump(dict(rows=rows, limit=ex), open("../data/toe_pass13148_pitch.json", "w"), indent=1)
