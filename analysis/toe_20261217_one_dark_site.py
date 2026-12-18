"""Forty native dark spinors. Overlapping tetrahedra and exact Gram obstruction."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from pathlib import Path
from scipy.optimize import minimize
from itertools import combinations_with_replacement
from scipy.linalg import null_space

def run():
    lines=json.loads(Path(__file__).with_name("toe_20261217_dark_tetra.json").read_text())['lines']
    B=np.array([[int(a in c) for c in lines] for a in range(40)])
    A=B@B.T-4*np.eye(40,dtype=int)
    N=null_space(B.T)
    assert N.shape==(40,15)
    i,j=np.where(np.triu(A+np.eye(40)))
    basis=list(combinations_with_replacement(range(15),2))
    def measurements(T):
        return np.array([T[i,a]*T[j,b]+int(a!=b)*T[i,b]*T[j,a] for a,b in basis]).T
    s=np.linalg.svd(measurements(N),compute_uv=False)
    P=8*np.eye(40,dtype=int)-4*A+1*np.ones_like(A)
    assert not np.any(B.T@P)
    # Correct the exact spectral projector from P_(-4)=(2I-A+J/4)/6
    def rank(T,p=1009):
        R=T.copy()%p
        piv=[]
        for k in range(R.shape[1]):
            h=len(piv)
            nz=np.flatnonzero(R[h:,k])
            if not len(nz):continue
            R[[h,h+nz[0]]]=R[[h+nz[0],h]]
            R[h]=R[h]*pow(int(R[h,k]),-1,p)%p
            keep=R[:,k].copy()
            keep[h]=0
            R=(R-keep[:,None]*R[h])%p
            piv.append(k)
        return piv
    piv=rank(P)
    assert len(piv)==15 and len(rank(B))==25
    exact=len(rank(measurements(P[:,piv])))
    print("Gram rank",exact,"min",s[-1],flush=True)
    rng=np.random.default_rng(15)
    a,b=np.where(np.triu(A))
    def opt(dim):
        def cost(z):
            Z=z.reshape(40,dim)
            d=np.linalg.norm(Z,axis=1,keepdims=True)
            X=Z/d
            R=(X@X.T+1/3)*A
            Y=2*R@X
            return np.sum(R**2)/2,((Y-X*(X*Y).sum(1,keepdims=True))/d).ravel()
        sols=[minimize(cost,rng.normal(size=40*dim),method='L-BFGS-B',jac=True,options={'maxiter':1800,'ftol':1e-14,'gtol':1e-9}) for _ in range(15)]
        result=min(sols,key=lambda x:x.fun)
        X=result.x.reshape(40,dim)
        X=X/np.linalg.norm(X,axis=1,keepdims=True)
        print(dim,result.fun,flush=True)
        return dict(dim=dim,best=float(result.fun),points=X.tolist(),runs=[x.fun for x in sols])
    return dict(rank=exact,spectrum=s.tolist(),pivot=piv,experiments=[opt(d) for d in (3,4,5,6,8,10,12,14,15)])
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
