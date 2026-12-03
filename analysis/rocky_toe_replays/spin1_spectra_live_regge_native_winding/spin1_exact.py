#!/usr/bin/env python3
import sys, subprocess
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply,eigsh
from scipy.linalg import eigh_tridiagonal
p=subprocess.run([sys.argv[1]],capture_output=True,text=True,check=True)
rr=[list(map(int,line.split())) for line in p.stdout.splitlines()]
n=len(rr)
a=np.asarray([v[:3] for v in rr],dtype=np.int16)
rows=[i for i,vs in enumerate(rr) for _ in vs[3:]]
cols=[j for vs in rr for j in vs[3:]]
A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n))
del rr,p,rows,cols
assert (A != A.T).nnz==0
e=a[:,:2]/np.sqrt(8)
D=diags(np.asarray(A.sum(axis=1)).ravel())
E=diags(a[:,2])
u=np.ones(n)/np.sqrt(n)
print(n,"configurations in the zero-seeded component, exchange nnz",A.nnz,flush=True)
def lanczos(H,vec):
    q=vec/np.linalg.norm(vec); old=q*0; last=0; as_,bs=[],[];basis=[]
    for i in range(36):
        basis.append(q)
        x=H@q-last*old; ai=q@x
        for v in basis: x-=v*(v@x)
        bj=np.linalg.norm(x);as_.append(ai)
        if bj<1e-12:break
        bs.append(bj); old=q;q=x/bj;last=bj
    vals,Vs=eigh_tridiagonal(as_,bs[:len(as_)-1])
    ix=np.where((np.square(Vs[0])>1e-5)&(vals>1e-8))[0][0]
    resid=abs(Vs[-1,ix])*bs[-1] if len(bs)==len(as_) else 0.
    return vals[ix],Vs[0,ix]**2*np.linalg.norm(vec)**2,resid
for mu,d in ((0,0),(.02,0),(0,.02),(.1,0),(.5,0),(2,0),(.02,1),(.5,1),(2,1)):
    H=(1-d)*D-A+mu*E
    if mu==0 and d==0: eg=0;q=u
    else:
        t,v=eigsh(H,k=1,which='SA',tol=1e-11,v0=u);eg=t[0];q=v[:,0]
    p=e*q[:,None]
    cov=p.T@p
    assert abs(cov[0,1])<1e-9 and abs(cov[0,0]-cov[1,1])<1e-9
    poles=[lanczos(H-diags(np.full(n,eg)),p[:,i]) for i in range(2)]
    print("ground",mu,d,eg,"covariance",cov.tolist(),"pole gap, weight, residual per polarization",poles,flush=True)
    if mu not in (0,.02) or d==1:continue
    for beta in (.375,.75):
        psi=expm_multiply(-beta*H,u)
        f=psi[:,None]*e
        P=np.column_stack([psi,f])
        print("projected",mu,d,beta,0,(P.T@P/P[:,0].dot(P[:,0]))[1:,1:].tolist(),flush=True)
        if beta==.75: continue
        for t in (.0625,.25):
            z=expm_multiply(-t*H,P)
            M=P.T@z
            print("projected",mu,d,beta,t,(M[1:,1:]/M[0,0]).tolist(),flush=True)
