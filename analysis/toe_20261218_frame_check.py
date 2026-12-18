"""Rehydrate the 48 axes in mmgroup, independently of the graph proof."""
from mmgroup import MM
from mmgroup.axes import Axis
from pathlib import Path
import json,itertools
from collections import Counter
data=json.loads(Path(__file__).with_name('toe_20261218_abelian.json').read_text())
g=[MM(w) for w in data['generators']]
chosen=[125,364,630,871,3256,3497,3763,4002,5120,5393,5643,5914,6144,6417,6667,6938,1024,1120,1198,1230,1547,1643,1701,1733,2048,2254,2426,2484,2571,2757,2929,3007,19,20,24,31,85,94,390,397,531,532,536,543,597,606,902,909]
def product(i):
    a=MM()
    for j,b in enumerate(g):
        if (i>>j)&1:a=a*b
    assert a.order()==2 and a.chi_G_x0()[0]==4371
    return a
axes=[Axis('i',product(i)) for i in chosen]
t=Counter((a.product_class(b),int(a.scalprod15(b))) for a,b in itertools.combinations(axes,2))
assert t=={('2B',0):1128}
print(t)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(chosen=chosen,orthogonal=1128))+'\n')
