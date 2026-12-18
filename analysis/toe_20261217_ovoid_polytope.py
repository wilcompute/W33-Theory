"""Collective Gram geometry of collapsed solutions."""
import json,numpy as np,sympy as s
from pathlib import Path
from collections import Counter
def read(stem):return json.loads(Path(__file__).with_name('toe_20261217_'+stem+'.json').read_text())
B=s.Matrix([[int(i in c) for i in range(40)] for c in read('dark_tetra')['lines']])
A=B.T*B-4*s.eye(40)
P=8*s.eye(40)-4*A+s.ones(40)
rows=[]
o=[]
for entry in read('ovoid_rigidity'):
    a=entry['ovoid']
    o.append(a)
    u=sorted(set(range(40))-set(a))
    N=s.Matrix.hstack(*B[:,u].nullspace())
    D=s.zeros(40,5)
    for j,i in enumerate(u):D[i,:]=N[j,:]
    v=s.Matrix([-3 if i in a else 1 for i in range(40)])
    X=v*v.T+48*D*(D.T*D).inv()*D.T-P
    assert all(x.is_Integer for x in X)
    rows.append([int(x) for x in X])
Y=np.array(rows)
assert not Y.sum(0).any()
M=Y@Y.T
vals=s.Matrix(M).eigenvals()
counts=Counter((len(set(a)&set(b)),int(M[i,j])) for i,a in enumerate(o) for j,b in enumerate(o))
print(vals,counts,flush=True)
out=dict(spectrum={str(k):int(v) for k,v in vals.items()},overlap={str(k):v for k,v in counts.items()})
for x in set(M[0]):
    adj=s.Matrix((M==x).astype(int))
    out[str(x)]=str(adj.eigenvals())
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
