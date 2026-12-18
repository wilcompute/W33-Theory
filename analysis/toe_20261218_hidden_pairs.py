"""Audit all pairs of shortest E6 shift representatives in the two mixed sectors."""
from toe_20261218_sectors import W,a,b,E,np,vec,Counter,Path,json
from functools import lru_cache
@lru_cache(None)
def hidden(x):
    return vec(a+np.array(x),4)
rows=Counter()
for s in W:
    for h in W:
        if s@h%12:continue
        y=hidden(tuple(s+h));z=hidden(tuple(s-h))
        rows[(len(y),len(z),sum(not (E@(u+v)).any() for u in y for v in z))]+=1
print(rows)
Path(__file__).with_suffix('.json').write_text(json.dumps({str(k):v for k,v in rows.items()},indent=2))
