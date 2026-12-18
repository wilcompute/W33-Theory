"""Isometry to centered root projectors, checked by an explicit permutation."""
from pathlib import Path
import networkx as nx,numpy as np,json
O=[x['ovoid'] for x in json.loads(Path(__file__).with_name('toe_20261217_ovoid_rigidity.json').read_text())]
A=np.array([[int(len(set(a)&set(b))==4) for b in O] for a in O])
C=2*np.eye(6,dtype=int)
for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:C[i,j]=C[j,i]=-1
roots=set(map(tuple,np.eye(6,dtype=int)))
todo=list(roots)
while todo:
    r=todo.pop()
    for i,x in enumerate(C@r):
        t=list(r)
        t[i]-=int(x)
        if tuple(t) not in roots:
            roots.add(tuple(t))
            todo.append(tuple(t))
R=np.array(sorted(r for r in roots if min(r)>=0))
assert len(roots)==72 and len(R)==36
G=R@C@R.T
gm=nx.isomorphism.GraphMatcher(nx.from_numpy_array(A),nx.from_numpy_array((G==0).astype(int)))
assert gm.is_isomorphic()
R=R[[gm.mapping[i] for i in range(36)]]
G=R@C@R.T
H=np.where(A,-3456,1728)+15552*np.eye(36,dtype=int)
assert np.array_equal(H,1728*(3*G**2-2))
assert np.array_equal(A@A,9*np.eye(36)+6)
print('36 matched, 1296 overlaps checked')
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cartan=C.tolist(),roots_in_ovoid_order=R.tolist()),indent=2)+'\n')
