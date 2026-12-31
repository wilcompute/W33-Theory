"""Exterior and symmetric actions of signed four-direction frames."""
from itertools import product,combinations
import numpy as np,json
def run():
    D=[(1,0),(0,1),(1,1),(1,2)]
    E=list(combinations(range(4),2))
    maps={}
    for a,b,c,d in product(range(3),repeat=4):
        if (a*d-b*c)%3==0:continue
        p=[];s=[]
        for x,y in D:
            v=((a*x+b*y)%3,(c*x+d*y)%3)
            z=1 if v in D else -1
            p.append(D.index(tuple(z*t%3 for t in v)));s.append(z)
        parity=(-1)**sum(p[i]>p[j] for i,j in E)
        t=np.zeros((6,6),int);u=t.copy();v=t.copy()
        for k,(i,j) in enumerate(E):
            l=E.index(tuple(sorted((p[i],p[j]))))
            t[l,k]=1;u[l,k]=s[i]*s[j];v[l,k]=u[l,k]*(-1 if p[i]>p[j] else 1)
        if tuple(p) in maps:assert all(np.array_equal(X,Y) for X,Y in zip(maps[tuple(p)],(t,u,v,parity*v)))
        maps[tuple(p)]=t,u,v,parity*v
    X=np.array(list(maps.values()))
    det=lambda x,y:1 if (x[0]*y[1]-x[1]*y[0])%3==1 else -1
    Q=np.diag([det(D[i],D[j]) for i,j in E])
    assert len(maps)==24 and all(np.array_equal(Q@v@Q,t) for t,_,_,v in X)
    ranks=[int(np.linalg.matrix_rank(T.sum(axis=0))) for T in X.transpose(1,0,2,3)]
    assert ranks==[1,0,0,1]
    # Exact angular Gram matrix of the hybrid orbital rows (p=1/4).
    A=np.array([[int(len(set(e)&set(f))==1) for e in E] for f in E])
    X4=4*np.eye(6,dtype=int)-A
    Y2=5*X4-24*np.eye(6,dtype=int)
    P6=6*np.eye(6,dtype=int)-np.ones((6,6),int)
    S=sum(t for p,(t,_,_,_) in maps.items() if sum(i==j for i,j in enumerate(p))==2)
    assert np.array_equal(Y2@P6,(6*np.eye(6,dtype=int)-5*S)@P6)
    assert np.allclose(np.linalg.eigvalsh(X4),[0,4,4,4,6,6])
    return dict(projective=len(maps),rephase=Q.diagonal().tolist(),invariants=ranks,
                normalized_hessian=X4.tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))
