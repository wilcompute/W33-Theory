"""Count exactly the first ambiguous flagged losses in the self-orthogonal frame CSS construction."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import xor
import json, math
p=Path(__file__)
d=json.loads(p.with_name('toe_20261218_frame_codes.json').read_text())
def inspect(x):
    assert len(set(x))==48 and 0 not in x
    pairs=Counter(a^b for a,b in combinations(x,2))
    assert not set(x).intersection(pairs)
    bad=sum(n*(n-1)//2 for n in pairs.values())//3
    assert bad>0
    return dict(bad4=bad,bad5=44*bad,pairs=dict(sorted(Counter(pairs.values()).items())))
out={k:inspect(v['example']) for k,v in d['distribution'].items()}
r=[inspect(x) for x in d['rank7']]
assert all(x==r[0] for x in r)
print(r[0],min((v['bad4'],k) for k,v in out.items()))
p.with_suffix('.json').write_text(json.dumps(dict(rank7=r[0],examples=out),indent=1)+'\n')
