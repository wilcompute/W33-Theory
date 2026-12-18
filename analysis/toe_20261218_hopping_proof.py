"""Exact compressed S5 hopping spectra using a rational chart on the Petersen module."""
import numpy as np,json
import sympy as sp
from pathlib import Path
from itertools import combinations
pairs=list(combinations(range(5),2))
B=sp.Matrix([[int(i in a) for a in pairs] for i in range(5)])
V=sp.Matrix.hstack(*B.nullspace())
idx=list(V.T.rref()[1])
Vi=V[idx,:].inv()
def rep(p):
    inv=[p.index(k) for k in range(5)]
    r=[pairs.index(tuple(sorted((inv[i],inv[j])))) for i,j in pairs]
    R=Vi*V[r,:][idx,:]
    assert V*R==V[r,:] and all(x.is_Integer for x in R)
    return np.array(R,dtype=np.int64)
def ext(R):
    return np.array([[R[i,k]*R[j,l]-R[i,l]*R[j,k] for k,l in pairs] for i,j in pairs])
data=json.loads(Path(__file__).with_name("toe_20261218_schlafli_transport.json").read_text())
U={tuple(p):rep(p) for i,j,p in data['links']}
def spectrum(d,roots):
    A=np.zeros((27*d,27*d),dtype=np.int64)
    for i,j,p in data['links']:
        R=U[tuple(p)]
        A[d*j:d*(j+1),d*i:d*(i+1)]=-{1:np.ones((1,1),int),5:R,10:ext(R)}[d]
    I=np.eye(len(A),dtype=np.int64)
    Z=I
    traces=[]
    for v in roots:
        traces.append(int(np.trace(Z)))
        Z=Z@(A-v*I)
    assert not Z.any()
    K=sp.Matrix([[sp.prod([a-b for b in roots[:i]]) for a in roots] for i in range(len(roots))])
    m=K.inv()*sp.Matrix(traces)
    assert all(k.is_Integer and k>0 for k in m)
    return dict(zip(roots,map(int,m)))
r={1:spectrum(1,[-16,-4,2]),5:spectrum(5,[-8,-2,4]),10:spectrum(10,[-4,-1,4,8])}
print(r)
Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
