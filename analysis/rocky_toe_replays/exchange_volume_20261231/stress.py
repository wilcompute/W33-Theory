"""Exact local K5 stress certificates and order dependence of orthogonal records."""
import numpy as np
from growth import Mesh,sub
from math import prod,lcm
import json

def stress(vertices):
    # Moment curve (i,i^2,i^3). Fourth divided difference annihilates cubics.
    denom=[prod(i-j for j in vertices if j!=i) for i in vertices]
    D=lcm(*denom)
    w={i:D//a for i,a in zip(vertices,denom)}
    for k in range(4):assert sum(w[i]*i**k for i in vertices)==0
    return {e:w[e[0]]*w[e[1]] for e in sub(vertices,2)}

def rank(M):
    R=np.zeros((len(M.deg),3*M.vertices))
    x=np.arange(M.vertices,dtype=float)/(M.vertices-1)
    X=np.column_stack((x,x*x,x*x*x))
    for row,(i,j) in zip(R,M.deg):
        row[3*i:3*i+3]=X[i]-X[j]
        row[3*j:3*j+3]=X[j]-X[i]
    r=int(np.linalg.matrix_rank(R))
    assert r==3*M.vertices-6
    return len(M.deg)-r

def test():
    M=Mesh()
    T=next(T for T in sorted(M.cells) if M.marked(T))
    start=rank(M)
    out=[]
    for step in range(8):
        omit=T[0]
        x=M.vertices
        n=M.neighbors(T)
        old=set(M.deg)
        support=[(*T,x)]+[(*n[f],x) for f in n if omit in f]
        T=M.block(T,omit,3)
        for v in support:
            s=stress(v)
            assert set(s)<=set(M.deg) and len(set(s)-old)==(4 if v==support[0] else 1)
            old.update(s)
        assert old==set(M.deg)
        out.append(rank(M))
        assert out[-1]==start+4*(step+1)
        if step==0:
            # Raw local stresses are independent but not orthogonal.
            vec=np.array([[stress(v).get(e,0) for e in M.deg] for v in support],float)
            vec/=np.linalg.norm(vec,axis=1)[:,None]
            gram=vec@vec.T
            assert np.linalg.matrix_rank(gram)==4
            corr=float(np.max(abs(gram-np.eye(4))))
            U=np.linalg.qr(vec.T)[0]
            V=np.linalg.qr(vec[[0,3,2,1]].T)[0][:,[0,3,2,1]]
            overlap=abs(U.T@V)
            assert np.allclose(U@U.T,V@V.T)
    return dict(initial=start,dimensions=out,correlation=corr,order_overlap=overlap.round(5).tolist())
if __name__=='__main__':print(json.dumps(test(),indent=2))
