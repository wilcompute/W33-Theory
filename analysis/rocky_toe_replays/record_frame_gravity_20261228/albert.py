"""Determinant-preserving six-plane in the compact trinification subgroup."""
import numpy as np,json
from itertools import combinations
I=np.eye(3)
S=[np.diag(i) for i in I]+[(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in combinations(I,2)]
def v(M):return np.array([M,2*M,0*M]).flatten()/np.sqrt(5)
F=np.stack([v(M) for M in S],1)
def deriv(g):
    return np.stack([np.array([g@M,0*M,0*M]).flatten()/np.sqrt(5) for M in S],1)
def cubic(x):return 9*np.linalg.det(sum(a*b for a,b in zip(x,S)))/5**1.5
def test():
    R=[np.outer(a,b)-np.outer(b,a) for a,b in combinations(I,2)]
    g=R+[1j*np.diag([1,-1,0])]
    H=np.stack([(np.eye(27)-F@F.T)@deriv(a) for a in g])
    Q=np.einsum('aki,bkj->abij',H.conj(),H)
    metric=np.trace(Q,axis1=2,axis2=3).real/6
    B=[Q[i,j]-Q[j,i] for i,j in combinations(range(4),2)]
    C=np.vstack([np.kron(np.eye(6),b)-np.kron(b.T,np.eye(6)) for b in B])
    # Exact directional derivative of a cubic via symmetric samples.
    rng=np.random.default_rng(7)
    err=0
    for _ in range(10):
        x=rng.normal(size=6)+1j*rng.normal(size=6)
        for b in B+[F.T@deriv(a) for a in g]:
            f=lambda t:cubic(x+t*b@x)
            err=max(err,abs(8*(f(1)-f(-1))-(f(2)-f(-2)))/12)
    spectrum=np.linalg.eigvalsh(metric)
    dim=36-int(np.linalg.matrix_rank(C))
    comm=max(np.linalg.norm(a@b-b@a) for a,b in combinations(B,2))
    assert dim==1 and err<1.e-12 and min(spectrum)>0 and comm>.001
    return dict(metric=spectrum.tolist(),commutant=dim,nonabelian=comm,cubic_error=err)
if __name__=='__main__':print(json.dumps(test(),indent=2))
