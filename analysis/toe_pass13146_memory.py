"""Pass 13146c2: does the memory of shape last?  Difference of the first 13 notes between seed and grown world (as 13145), after 250 rounds and after
1000 (seed 5880) or 2500 (seed 2932) rounds of shaking at .9; and the unevenness of the first four notes."""
import json

import numpy as np

L = lambda n: {x["file"]: x for x in json.load(open(f"../data/toe_pass{n}_shape.json"))}
a, b, c, d = L("13143"), L("13144"), L("13145"), L("13146")
t = lambda x: (lambda v: v / v.mean())(np.array(x["first"] + x["second"]))
df = lambda x, y: float(np.sqrt(((t(x) - t(y)) ** 2).mean()))
out = []
for seed, runs in ((a["heat_0.6"], [(250, b["ramp_9000_0.9"]), (250, b["ramp_9000_0.9_2"]), (1000, d["ka_1000_1"]), (1000, d["ka_1000_2"])]), (c["fine_b406"], [(250, c["t406_1"]), (250, c["t406_2"]), (2500, d["kb_2500_1"]), (2500, d["kb_2500_2"])])):
    for r, x in runs:
        out.append(dict(seed=seed["n"], rounds=r, texts=x["n"], difference=df(seed, x), first_four=x["spread1"], discomfort=x["discomfort_per_text"]))
        print({k: round(v, 3) if isinstance(v, float) else v for k, v in out[-1].items()})
json.dump(out, open("../data/toe_pass13146_memory.json", "w"), indent=1)
