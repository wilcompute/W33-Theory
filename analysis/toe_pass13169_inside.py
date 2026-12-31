"""Pass 13169 F: which living laws fit inside each of the 103 big laws?  For every big law the sets of exchange mirrors that keep it and allow atoms (types of toe_pass13167_life)."""
import json
from collections import Counter, defaultdict
from toe_pass13169_world import K, types, ALIVE
from toe_pass13168_erase import fam

t = types(); d = defaultdict(Counter)
for z in range(103):
    k = int(K[z]); c = Counter(t[b] for b in range(1024) if b & ~k == 0 and t[b] in ALIVE); d[fam(z), bin(k).count("1")][c["A2+A1"], c["A3"]] += 1
out = [dict(family=a[0], kept=a[1], laws=n, colour_weak=v[0], su4=v[1]) for a, c in d.items() for v, n in c.items()]
json.dump(out, open("../data/toe_pass13169_inside.json", "w"), indent=1); [print(o) for o in out]
