"""Find the minimum number of symplectic frames for equivariant transport."""
from pathlib import Path
from collections import Counter
import numpy as np,json
p=Path(__file__)
d=json.loads(p.with_name('toe_20261218_polar.json').read_text())
F=np.array(d['pairing']);J=np.array(d['logical_pairing']);G=np.array(d['joint'])
B=(np.arange(65536)[:,None]>>np.arange(16)&1).reshape(-1,4,4)
S=B[np.all(B@J@B.transpose(0,2,1)%2==F,axis=(1,2))]
assert len(S)==720
H=np.array([np.all(a@S%2==S@b%2,axis=(1,2)) for a,b in G])
print(Counter(H.sum(0)))
i=H.sum(0).argmax();U=S[i]
def inv(g):return next(y for y in G if np.all(g@y%2==np.eye(4)))
orbit=np.unique(np.array([inv(g)[0]@U@g[1]%2 for g in G]),axis=0)
print(orbit)
assert len(orbit)*H[:,i].sum()==12
act=[]
for a,b in G:
    perm=[next(k for k,x in enumerate(orbit) if np.array_equal(a@x%2,y@b%2)) for y in orbit]
    act.append(perm)
# Retaining the classical frame makes transport invertible. Forgetting it averages channels.
v=np.arange(16)[:,None]>>np.arange(4)&1
print(Counter(len({tuple(w@x%2) for x in orbit}) for w in v))
print('fixed',[(int(np.sum(np.all(v@a%2==v,axis=1))),int(np.sum(np.all(v@b%2==v,axis=1)))) for a,b in G])
p.with_suffix('.json').write_text(json.dumps(dict(stabilizer=Counter(map(int,H.sum(0))),orbit=orbit.tolist(),action=act),indent=1)+'\n')
