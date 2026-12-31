"""Exact rank certificates for the displacement + scale quotient."""
from growth import Mesh
import numpy as np
import json

def check(M):
    n=M.vertices
    R=np.zeros((len(M.deg),4*n),dtype=np.int64)
    X=[np.array([i,i*i,i**3]) for i in range(n)]
    for row,(i,j) in zip(R,M.deg):
        d=X[i]-X[j]
        row[4*i:4*i+3]=d
        row[4*j:4*j+3]=-d
        row[4*i+3]=row[4*j+3]=d@d
    P=1000003
    R%=P
    r=0
    for col in range(4*n):
        ix=np.flatnonzero(R[r:,col])
        if len(ix)==0: continue
        R[[r,r+ix[0]]]=R[[r+ix[0],r]]
        R[r]=R[r]*pow(int(R[r,col]),-1,P)%P
        R[r+1:]=(R[r+1:]-R[r+1:,col,None]*R[r])%P
        r+=1
    assert r==4*n-10,(n,r)
    return len(M.deg)-r
def test():
    M=Mesh()
    T=next(T for T in sorted(M.cells) if M.marked(T))
    out=[check(M)]
    for k in (2,3,2,3,2,3):
        T=M.block(T,T[0],k)
        out.append(check(M))
        assert out[-1]-out[-2]==k
    return dict(scale_free_dimensions=out)
if __name__=='__main__':print(json.dumps(test(),indent=2))
