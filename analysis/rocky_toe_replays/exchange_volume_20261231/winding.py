"""Transport three integral one-cocycles and check the period matrix."""
from growth import Mesh,sub,p,q
import numpy as np
import json

def test():
    M=Mesh()
    old=set(M.deg)
    D={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
    edge={(i,j):np.array([*D[(j-i)%7],(j//7-i//7+1)%3-1]) for i,j in old}
    def w(i,j):
        if i==j:return np.zeros(3,int)
        return edge[i,j] if i<j else -edge[j,i]
    def verify():
        for i,j,k in M.faces:
            assert np.array_equal(w(i,j)+w(j,k),w(i,k))
        cycles=[[0,1,2,3,4,5,6,0],[0,2,1,0],[0,7,14,0]]
        periods=[]
        for cycle in cycles:
            x,y,z=sum(w(i,j) for i,j in zip(cycle,cycle[1:]))
            assert (x+2*y)%7==z%3==0
            periods.append([(x+2*y)//7,y,z//3])
        assert np.array_equal(periods,np.eye(3))
        return np.array(periods).tolist()
    verify()
    T=next(t for t in sorted(M.cells) if M.marked(t))
    r=0
    for _ in range(1000):
        x=M.vertices
        r+=p
        k=int(r/q)
        r-=k*q
        origin=T[0]
        for f,U in [(f,U) for f,U in M.neighbors(T).items() if origin in f][:k]:
            if origin in f:
                j=next(iter(set(U)-set(f)))
                edge[j,x]=w(j,origin)
        for i in T:edge[i,x]=w(i,origin)
        T=M.block(T,origin,k)
    assert old<=set(M.deg)
    return dict(periods=verify(),triangles=len(M.faces),edges=len(M.deg))
if __name__=='__main__':print(json.dumps(test(),indent=2))
