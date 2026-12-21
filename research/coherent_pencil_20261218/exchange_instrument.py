"""Construct an optimal coherent Peres dilation with the 96 unoriented flag addresses."""
from pathlib import Path
import json
import numpy as np
from logical_lift import data
from marked_peres import words
from collections import Counter
root=Path(__file__).parent
def load(n):return json.loads((root/(n+'.json')).read_text())
def point(x):
    x=tuple(int(i%3) for i in x)
    return min(x,tuple((-i)%3 for i in x))

def main():
    _,_,Q=data()
    rays=np.array(load('marked_peres')['rays'])
    rays=rays/np.linalg.norm(rays,axis=1)[:,None]
    R=rays@rays.T
    same=np.equal.outer(np.arange(24)//12,np.arange(24)//12)
    edge=same & (abs(R)>.4) & (abs(R)<.6)
    # In each K444 orient the three parts cyclically to balance each vertex.
    frames=sorted(set(tuple(np.flatnonzero(row)) for row in (same & ~edge)))
    part={j:i%3 for i,f in enumerate(frames) for j in f}
    arcs=[(i,j) for i in range(24) for j in range(24)
          if edge[i,j] and (part[j]-part[i])%3==1]
    flags=sorted(set(map(point,load('flag_register')['register'])))
    assert len(arcs)==len(flags)==96
    points=sorted(set(map(point,words(6)))-{(0,)*6})
    assert len(points)==364
    index={v:i for i,v in enumerate(points)}
    F=np.zeros((364,24),int)
    for v,(i,j) in zip(flags,arcs):
        F[index[v],[i,j]]=[1,-1]
    H=F.T@F
    assert (F.sum(0)==0).all() and np.array_equal(H,8*np.eye(24)-edge.astype(int))
    # Delete the common zero coordinate. Each +/- pair has amplitude sqrt(2/27).
    A=np.zeros_like(F)
    for j,q in enumerate(Q):
        for x in words(3)[1:]@q%3:A[index[point(x)],j]=1
    assert (A.sum(0)==13).all()
    X=A*np.sqrt(2/27)
    X0=X-X.mean(0)
    Y=F/np.sqrt(27)
    K=Y@np.linalg.pinv(X0,rcond=1e-10)
    u,s,vt=np.linalg.svd(K,full_matrices=False)
    assert np.max(abs(K@X-Y))<1e-10 and s.max()<1+1e-10
    assert max(abs(K.sum(0)))<1e-10 and max(abs(K.sum(1)))<1e-10
    # Exp of an antisymmetric two-arm coupling has off-diagonal sin(theta).
    theta=np.arcsin(np.minimum(1,s))
    success=(u*np.sin(theta))@vt@X
    other=(vt.T*np.cos(theta))@vt@X
    residual=float(np.max(abs(other.T@other+success.T@success-X.T@X)))
    # Factor out target rays with an explicit discarded environment.
    E=(3*np.eye(24)-same*R)/2
    w,V=np.linalg.eigh(E)
    assert w.min()>-1e-10
    env=V*np.sqrt(np.where(w>1e-10,w,0))
    out=np.stack([np.kron(r,e) for r,e in zip(rays,env)]).T*np.sqrt(8/27)
    decoder=out@np.linalg.pinv(Y,rcond=1e-10)
    err=float(np.max(abs(decoder@success-out)))
    assert err<1e-10 and residual<1e-10
    # Correlation of any specified state with a successful sign-paired flag.
    hist=Counter(str(round(float(v*v),8)) for v in s if v>1e-8)
    print(json.dumps(dict(singular_squared=hist,success="8/27",isometry_error=residual,
        decoding_error=err,edges=[(v,a) for v,a in zip(flags,arcs)])))

if __name__=='__main__':main()
