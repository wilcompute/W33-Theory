"""Exact path sum for cycle and open chain, Feshbach bounds, interference controls."""
from fractions import Fraction as F
from math import comb,factorial
from itertools import product
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
import json

def exact(n,ring):
    N=1<<n;edges=[(i,i+1) for i in range(n-1)]+([(n-1,0)] if ring else [])
    gaps=[sum(((s>>a)^(s>>b))&1 for a,b in edges) for s in range(N)]
    w=[F(0)]*N;w[0]=F(1)
    for s in range(1,N-1):
        w[s]=sum(w[s^(1<<i)] for i in range(n) if s>>i&1)/gaps[s]
        if ring:
            start=next(i for i in range(n) if not s>>i&1);ls=[];k=0
            for j in range(1,n+1):
                if s>>((start+j)%n)&1:k+=1
                elif k:ls.append(k);k=0
            p=F(1)
            for l in ls:p*=F(comb(2*l,l),(l+1)*2**l)
            assert w[s]==p
    z=sum(w[(N-1)^(1<<i)] for i in range(n))
    assert z==(F(comb(2*n-2,n-1),2**(n-1)) if ring else 2**(n-1))
    return z,gaps

def run():
    rows=[]
    for n in range(3,13):
        for ring in (False,True):
            z,gaps=exact(n,ring);N=1<<n
            if n>8:continue
            rr=np.repeat(np.arange(N),n);cc=(np.arange(N)[:,None]^(1<<np.arange(n))).ravel()
            V=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(N,N)).tocsr()
            Q=np.arange(1,N-1);VQ=V[Q][:,Q].toarray();G=np.array(gaps[1:-1],float);A=V[[0,N-1]][:,Q].toarray()
            tests=[]
            for t in (.025,.05):
                E=np.sort(eigsh(diags(gaps)+t*V,k=2,which='SA',return_eigenvectors=False,tol=1e-13))
                gap=E[1]-E[0];pred=2*float(z)*t**n
                # Energy-dependent Feshbach self-energy at E=0.
                H=t*t*A@np.linalg.solve(-np.diag(G)-t*VQ,A.T)
                err=abs(H[0,1]+float(z)*t**n)
                delta=min(G);b=t*n/delta
                # only even additional path length because hypercube is bipartite.
                bound= (t*n)**2/delta*b**n/(1-b)
                assert err<bound+1e-15 and abs(gap/pred-1)<.04
                tests.append(dict(t=t,gap=float(gap),leading_gap=pred,feshbach_error=float(err),tail_bound=bound))
            rows.append(dict(n=n,ring=ring,leading_coefficient=str(z),tests=tests))
    # diamond with opposite signs cancels all transfer, despite distance2.
    V=np.array([[0,0,1,1],[0,0,1,-1],[1,1,0,0],[1,-1,0,0]],float)
    assert np.array_equal(V@V,2*np.eye(4))
    return dict(rows=rows,exact_sizes=list(range(3,13)),destructive_interference='diamond V^2=2I, exact zero effective offdiag for equal excited gaps')
if __name__=='__main__':print(json.dumps(run(),indent=2))
