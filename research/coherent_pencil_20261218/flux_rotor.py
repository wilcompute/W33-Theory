"""Quantized CP2 triangle angle and oscillator. Shape and inertia are external."""
import numpy as np,json
from pathlib import Path
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import eigsh
def solve(x,kappa,pair=0,n=192,m=5):
    a,b,f=x[:3]
    R=np.cos(a)*np.cos(b);C=f*np.sin(a)*np.sin(b)
    theta=np.arange(n)*2*np.pi/n
    D=R**2+C**2+2*R*C*np.cos(theta)
    J=R*C*np.sin(theta)
    L=diags([2.,-1.,-1.,-1.,-1.],[0,-1,1,1-n,n-1],shape=(n,n))*(kappa/(2*np.pi/n)**2)
    X=diags([np.sqrt(np.arange(1,m))]*2,[-1,1])
    H=kron(L+diags(pair*D),eye(m))+kron(diags(D),diags(np.arange(m,dtype=float)))+kron(diags(J),X)
    w,U=eigsh(H.tocsr(),k=2,which='SA',tol=1e-11,v0=np.random.default_rng(43).normal(size=n*m))
    u=U[:,0].reshape(n,m)
    u=u+u[(-np.arange(n))%n]*(-1.)**np.arange(m)
    u/=np.linalg.norm(u)
    assert np.linalg.norm(H@u.ravel()-w[0]*u.ravel())<1e-8
    CP=u[(-np.arange(n))%n]*(-1.)**np.arange(m)
    P=(u*u).sum(axis=1)
    assert abs(abs((CP*u).sum())-1)<1.e-6
    mu=P@np.cos(theta)
    return dict(kappa=kappa,pair=pair,n=n,m=m,even=float((CP*u).sum()),J=float(P@J),
         rms_J=np.sqrt(P@J**2),angle=np.degrees(np.arccos(mu)),
         width_cos=np.sqrt(P@((np.cos(theta)-mu)**2)),gap=w[1]-w[0],top=float(u[:,-1]@u[:,-1]))
def breathing(x):
    # Three two-state shape coordinates with independent tunneling.
    from scipy.sparse import block_diag
    a,b,f=x[:3];n=96;m=4;kappa=.0002
    theta=np.arange(n)*2*np.pi/n
    L=diags([2.,-1.,-1.,-1.,-1.],[0,-1,1,1-n,n-1],shape=(n,n))*(kappa/(2*np.pi/n)**2)
    X=diags([np.sqrt(np.arange(1,m))]*2,[-1,1])
    blocks=[];hop=np.zeros((8,8))
    for i in range(8):
        p,q,r=np.array([a,b,f])+np.array([.01,.01,.02])*[1 if i>>j&1 else -1 for j in range(3)]
        R=np.cos(p)*np.cos(q);C=r*np.sin(p)*np.sin(q)
        D=R**2+C**2+2*R*C*np.cos(theta)
        J=R*C*np.sin(theta)
        blocks.append(kron(L,eye(m))+kron(diags(D),diags(np.arange(m,dtype=float)))+kron(diags(J),X))
        for j in range(3):hop[i,i^(1<<j)]=-.001
    H=block_diag(blocks)+kron(hop,eye(n*m))
    w,Q=eigsh(H.tocsr(),k=2,which='SA',tol=1e-10,v0=np.random.default_rng(52).normal(size=8*n*m))
    v=Q[:,0].reshape(8,n,m)
    assert np.linalg.norm(v-v[:,(-np.arange(n))%n]*(-1.)**np.arange(m))<1e-6
    P=(v*v).sum((0,2))
    return dict(shape_weights=(v*v).sum((1,2)).tolist(),angle=np.degrees(np.arccos(P@np.cos(theta))),gap=w[1]-w[0])
def study(x):
    return [solve(x,k,p) for k,p in [(2e-3,0),(2e-4,0),(2e-5,0),(2e-5,.01),(2e-5,-.01)]]+[solve(x,2e-5,0,384,7),breathing(x)]
if __name__=='__main__':
    path=Path(__file__).resolve().parents[2]/'data/toe_pass13000_flux.json'
    source=json.load(open(path))
    print(json.dumps({k:study(source[k]['x']) for k in ('12','3')},indent=2))
