"""Test potential singlet insertions for both mixed sectors at Cartan level only."""
from toe_20261218_sectors import *
from functools import lru_cache
@lru_cache(None)
def shift(x):
    return vec(a+np.array(x),4)[0]
@lru_cache(None)
def candidates(x,cap):
    return [(n,np.array(y)) for n,y in shell(np.array(x),cap)]
stats=Counter()
for s0 in W:
    opts=[candidates(tuple(s0+off),cap) for off,cap in [(a,12),(a,6),(Z,10),(b,10)]]
    for h0 in W:
        if s0@h0%12:continue
        charge=shift(tuple(s0+h0))+shift(tuple(s0-h0))
        modes=[]
        for group in opts:
            matches=[n for n,y in group if not (E@(y+charge)).any()]
            modes.append(tuple(sorted(matches)))
        stats[str(modes)]+=1
print(stats,flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(stats,indent=2)+'\n')
