"""Project the quantized angular mediator, then compare 2 and 6 states/cell."""
from pathlib import Path
import numpy as np,json
from scipy.sparse import diags,kron,eye,csr_matrix
from scipy.sparse.linalg import eigsh
def local(x,eps=0,n=128,m=5,kappa=.0002):
    a,b,f=x[:3];R=np.cos(a)*np.cos(b);C=f*np.sin(a)*np.sin(b)
    u=np.arange(n)*2*np.pi/n
    D=R**2+C**2+2*R*C*np.cos(u)
    J=R*C*np.sin(u)
    q=J/np.sqrt(D)
    L=diags([2.,-1.,-1.,-1.,-1.],[0,-1,1,1-n,n-1],shape=(n,n))*(kappa/(2*np.pi/n)**2)
    X=diags([np.sqrt(np.arange(1,m))]*2,[-1,1])
    H=kron(L+diags(eps*D),eye(m))+kron(diags(D),diags(np.arange(m,dtype=float)))+kron(diags(J),X)
    w,U=eigsh(H.tocsr(),k=6,which='SA',tol=1e-12,v0=np.random.default_rng(97).normal(size=n*m))
    Q=U.T@(U*np.repeat(q,m)[:,None])
    assert max(abs(Q.diagonal()[:2]))<1e-8
    angle=np.degrees(np.arccos((U[:,0]**2)@np.repeat(np.cos(u),m)))
    return w-w[0],Q,angle
def chain(w,Q,d,N,K):
    def op(i):
        return kron(kron(eye(d**i),csr_matrix(Q[:d,:d])),eye(d**(N-i-1)),format='csr')
    Z=[op(i) for i in range(N)]
    h=np.zeros(1)
    for i in range(N):h=(h[:,None]+w[:d]).ravel()
    H=diags(h)-K*sum(Z[i]@Z[(i+1)%N] for i in range(N))
    a,V=eigsh(H.tocsr(),k=2,which='SA',tol=1e-11,v0=np.random.default_rng(89).normal(size=len(h)))
    return dict(d=d,N=N,gap=a[1]-a[0],correlation=float((Z[0]@V[:,0])@(Z[N//2]@V[:,0])/Q[0,1]**2))
def run(x):
    w,Q,a=local(x)
    h=w[1]/2;k=h/Q[0,1]**2
    K=.005
    return dict(angle=a,levels=w.tolist(),matrix_element=abs(Q[0,1]),critical=k,coupling=K,
        magnetization=max(0.,1-(k/K)**2)**.125,
        controls=[chain(w,Q,d,N,K) for d,N in [(2,4),(6,4),(2,8),(2,12)]],
        refined=local(x,n=256,m=7)[2],pair_shifts=[local(x,e)[2] for e in [-.01,.01]])
if __name__=='__main__':
    folder=Path(__file__).resolve().parents[2]/'data'
    print(json.dumps({i:run(json.load(open(folder/f'toe_pass13001_threshold_{i}_0.6.json'))['split_c2_flux']['x']) for i in (12,3)},indent=2))
