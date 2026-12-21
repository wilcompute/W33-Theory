"""A conditional vacuum-energy mechanism selecting a nontrivial flat Z2 background."""
from itertools import product
import numpy as np
import json

def clifford(d):
    I=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    Y=1j*X@Z
    def tensor(seq):
        a=np.eye(1)
        for b in seq:a=np.kron(a,b)
        return a
    G=[tensor([Z]*d)]
    for i in range(d):
        for op in [X,Y]:G.append(tensor([Z]*i+[op]+[I]*(d-i-1)))
    for i,g in enumerate(G):
        for j,h in enumerate(G):
            assert np.array_equal(g@h+h@g,2*(i==j)*np.eye(2**d))
    return np.array(G)

def run(n,m,d):
    G=clifford(d)
    out=[]
    for a,b in product(range(2),repeat=2):
        i,j=np.indices((n,n))
        x,y=2*np.pi*(i+a/2)/n,2*np.pi*(j+b/2)/n
        angles=[x,y,x-y][:d]
        h=np.array([np.full_like(x,m)]+[f for t in angles for f in (np.sin(t),1-np.cos(t))])
        E=np.sqrt(m*m+sum(2-2*np.cos(t) for t in angles))
        if n<=12:
            actual=np.linalg.eigvalsh(np.einsum('kij,klm->ijlm',h,G))
            np.testing.assert_allclose(actual,np.repeat(np.stack([-E,E],axis=2),2**(d-1),axis=2),atol=1e-11)
        out.append(-2**(d-1)*E.sum())
    gain=out[0]-np.array(out)
    if d==3:np.testing.assert_allclose(gain[1:],np.full(3,gain[1]),atol=1e-10)
    else:assert gain[3]>gain[2]>0
    return dict(n=n,mass=m,directions=d,energy_gain=gain.tolist())

if __name__=='__main__':
    print(json.dumps([run(n,m,d) for n in [8,12,16,24] for m in [.1,.5] for d in [2,3]]))
