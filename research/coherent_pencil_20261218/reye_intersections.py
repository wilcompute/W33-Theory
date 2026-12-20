"""Recover two Reye configurations using only completion intersections."""
from itertools import combinations
import json
from pathlib import Path
from collections import Counter
import numpy as np
from marked_peres import reduce_rows

data = json.loads(Path(__file__).with_name("marked_peres.json").read_text())
codes = [np.array([list(map(int, r)) for r in data["generators"][i]])
         for i in data["ray_code_ids"]]
adj = np.array([[len(reduce_rows(np.vstack([a,b]))) == 7
                 for b in codes] for a in codes], dtype=int)
rays = np.array(data["rays"])
out = []
for half in [range(12),range(12,24)]:
    lines = [t for t in combinations(half,3) if np.prod(adj[list(t)],axis=0).sum()==3]
    def flat(t):
        a = rays[list(t)]
        gram = a @ a.T
        return (gram[0] @ np.cross(gram[1],gram[2])) == 0
    assert lines == [t for t in combinations(half,3) if flat(t)]
    assert len(lines)==16 and set(Counter(x for t in lines for x in t).values())=={4}
    out.append(lines)
print(json.dumps(out))
