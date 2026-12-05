"""Exact Lyapunov certificate for absorbing uniform clock, plus survival examples."""
from math import sqrt
import json
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply

def certify(n):
    # Set J=1. X=A/kappa + kappa B/4 + i C/2.
    # Confirm individual Laurent coefficients of
    # i[T,X] - kappa/2 {P,X} = -identity over the integers.
    A=np.zeros((n,n),dtype=np.int64);B=A.copy();C=A.copy()
    for i in range(1,n+1):
        for j in range(1,n+1):
            a,b=min(i,j),max(i,j)
            if (j-i)%2==0:
                A[i-1,j-1]=a*(n+1-b)
                B[i-1,j-1]=a*(n-b)
            else:C[i-1,j-1]=a*(1 if i>j else -1)
    def comm(X):
        TX=np.zeros_like(X)
        TX[1:]+=X[:-1];TX[:-1]+=X[1:]
        XT=np.zeros_like(X)
        XT[:,1:]+=X[:,:-1];XT[:,:-1]+=X[:,1:]
        return TX-XT
    def anti(X):
        ans=np.zeros_like(X)
        ans[-1]+=X[-1];ans[:,-1]+=X[:,-1]
        return ans
    assert not comm(A).any()
    assert np.array_equal(comm(B),anti(C))
    assert not anti(B).any()
    assert np.array_equal(comm(C)+anti(A),2*np.eye(n,dtype=int))
    assert A[0,0]==n and B[0,0]==n-1
    return np.array([A[0,0],B[0,0]])

def example(n):
    kappa=2*sqrt(n/(n-1))
    H=diags([-1j*np.ones(n-1),-0.5*kappa*np.r_[np.zeros(n-1),1],-1j*np.ones(n-1)], [-1,0,1], format='csr')
    psi=np.zeros(n,dtype=complex);psi[0]=1
    s=np.sum(abs(expm_multiply(H,psi,start=0,stop=10*n,num=201))**2,axis=1)
    assert np.max(np.diff(s))<1e-10
    hits={}
    for p in [.5,.9,.99,.999]:
        q=np.flatnonzero(1-s>=p)
        if len(q):hits[str(p)]=int(q[0])*n/20
    return dict(sites=n,kappa_per_J=kappa,mean_JT=sqrt(n*(n-1)),
                numerical_first_grid_JT_at_probability=hits,numerical_capture_at_10n=float(1-s[-1]))
if __name__=='__main__':
    checked=list(range(2,33))+[65,129,257]
    for n in checked:certify(n)
    print(json.dumps(dict(integer_checked_sizes=checked,examples=[example(n) for n in [65,129,257]]),indent=2))
