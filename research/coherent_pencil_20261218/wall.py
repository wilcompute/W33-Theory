"""Finite-depth 4D split-step evolution with a pair of opposite surface cones."""
from logical_axes import X,Y,Z,I
import numpy as np,itertools,json
B=np.kron(X,I)
A=[np.kron(Z,P) for P in (X,Y,Z)]
T=-np.kron((X+1j*Y)/2,I)
F=np.eye(4)
def layer(k,d):
    U=F
    for a,t in zip(A,k):
        m=1-np.cos(t)
        U=((1-np.sin(d)**2*m)*F-1j*np.sin(d)*(np.sin(t)*a+np.cos(d)*m*B))@U
    return U
def walk(k,d,N):
    J=np.kron(np.eye(N,k=1),T)
    H=J+J.conj().T
    # Disjoint dimers in the open fourth direction.
    D=np.eye(4*N)-1j*np.sin(d)*H+(np.cos(d)-1)*(H@H)
    return D@np.kron(np.eye(N),layer(k,d))
def test(n,d):
    U=walk([0,0,0],d,n)
    ids=[2,3,4*n-4,4*n-3]
    assert np.allclose(U[:,ids],np.eye(4*n)[:,ids])
    assert sum(abs(np.linalg.eigvals(U)-1)<1e-8)==4
    sig=[X,Y,Z]
    m=[]
    for j in range(3):
        q=np.eye(3)[j]*1e-6
        V=1j*(walk(q,d,n)-walk(-q,d,n))/(2e-6*d)
        v=V[np.ix_(ids,ids)]
        assert np.allclose(v,np.kron(-Z,sig[j])*np.sin(d)/d)
        m.append(v)
    c=(m[0]@m[1]@m[2]).imag.diagonal()/(np.sin(d)/d)**3
    g=[]
    for k in itertools.product([0,np.pi],repeat=3):
        V=walk(k,d,n)
        assert np.linalg.norm(V.conj().T@V-np.eye(4*n))<1e-10
        g.append(min(abs(np.angle(np.linalg.eigvals(V))))/d)
    assert min(g[1:])>.5
    return dict(depth=n,dt=d,velocity=np.sin(d)/d,chirality=c.round(8).tolist(),corner_gaps=g)
def scan(n,d):
    lo=np.inf;arg=None
    grid=np.arange(-5,6)*2*np.pi/11
    for k in itertools.product(grid,repeat=3):
        if not any(k):continue
        V=walk(k,d,n)
        e=min(abs(np.angle(np.linalg.eigvals(V))))/d
        if e<lo:lo=e;arg=k
    return dict(nonzero_samples=1330,gap=lo,position=arg)
if __name__=='__main__':
    print(json.dumps(dict(checks=[test(n,d) for n in (4,8,12) for d in (.02,.1)],
        scan=scan(6,.02),bulk_bound=2*np.sin(.01)-22*.02**2),indent=2))

