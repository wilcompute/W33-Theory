"""Test triples for spin n/2 and compute the linearized walk metric."""
import numpy as np
import json
from itertools import combinations_with_replacement

def roots(a,b,c,phase,n):
    # Triangle products with magnitude zero have irrelevant phase.
    u,v,w=np.array([a,b,c])**(1/n)
    for j in range(n):
        z=w*np.exp(1j*(phase+2*np.pi*j)/n)
        H=np.array([[1,u,z.conjugate()],[u,1,v],[z,v,1]])
        d=np.linalg.eigvalsh(H)
        if abs(d[0])<1e-10 and d[1]>1e-10:
            yield H

def triad(H):
    e,Q=np.linalg.eigh(H)
    x,y=Q[:,1:].conj().T*np.sqrt(e[1:,None])
    z=x.conj()*y
    return np.stack([2*z.real,2*z.imag,abs(x)**2-abs(y)**2],axis=1)

def walk(N,k):
    P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    U=np.eye(2)
    for v,t in zip(N,k):
        U=U@(np.cos(t)*np.eye(2)-1j*np.sin(t)*np.einsum('i,ijk->jk',v,P))
    assert np.allclose(U@U.conj().T,np.eye(2))
    return float(np.max(abs(np.angle(np.linalg.eigvals(U)))))

def audit():
    cases=[]
    for n in range(1,17):
        for a,b,c in combinations_with_replacement([0,.25,.5],3):
            for s in ([1,-1] if a else [1]):
                if 1-a*a-b*b-c*c+2*s*a*b*c<=0:continue
                H=next(roots(a,b,c,0 if s==1 else np.pi,n),None)
                if H is None:continue
                N=triad(H)
                assert np.allclose(N@N.T,2*abs(H)**2-1)
                cases.append([n,a,b,c,s,np.linalg.eigvalsh(N@N.T).round(8).tolist()])
    I=np.eye(3)
    v=np.ones(3)/np.sqrt(3)
    speeds=[[r,walk(I,r*v)/r,walk(I,-r*v)/r,walk(I,r*I[0])/r] for r in [.4,.2,.1,.01,.001]]
    assert [x[:5] for x in cases if x[-1]==[1.,1.,1.]]==[[4,.25,.25,.25,-1]]
    return dict(allowed=cases,diagonal_reverse_axis=speeds)

if __name__=='__main__':print(json.dumps(audit(),indent=2))
