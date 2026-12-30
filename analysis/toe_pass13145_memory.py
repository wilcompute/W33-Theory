"""Pass 13145c2: how well is a shape remembered?  Compare the first 13 notes (each divided by their mean) of a seed and of the world grown from it by
half its size: root mean square difference.  Control: seed against worlds grown from OTHER seeds."""
import json

import numpy as np

q = {x["file"]: x for x in json.load(open("../data/toe_pass13145_shape.json"))}
q["b5880"] = next(x for x in json.load(open("../data/toe_pass13143_shape.json")) if x["file"] == "heat_0.6")
for i, x in enumerate(y for y in json.load(open("../data/toe_pass13144_shape.json")) if y["file"].startswith("ramp_9000")):
    q[f"g5880_{i}"] = x


def tone(x):
    a = np.array(x["first"] + x["second"])
    return a / a.mean()


G = {"b120": "s120_180_", "b194": None, "b268": "s268_402_", "b406": "s406_609_", "fine_b120": "t120_", "fine_b194": "t194_", "fine_b268": "t268_", "fine_b406": "t406_", "b5880": "g5880_"}
rows = []
for a, b in G.items():
    if not b:
        continue
    own = [float(np.sqrt(((tone(q[a]) - tone(x)) ** 2).mean())) for f, x in q.items() if f.startswith(b)]
    oth = [float(np.sqrt(((tone(q[a]) - tone(x)) ** 2).mean())) for c, d in G.items() if d and d != b for f, x in q.items() if f.startswith(d)]
    rows.append(dict(seed=q[a]["n"], runs=len(own), own=own, others=float(np.mean(oth)), closest_other=float(min(oth))))
    print(q[a]["n"], "own", np.round(own, 3).tolist(), "others mean", round(rows[-1]["others"], 3), "closest", round(min(oth), 3))
json.dump(rows, open("../data/toe_pass13145_memory.json", "w"), indent=1)
