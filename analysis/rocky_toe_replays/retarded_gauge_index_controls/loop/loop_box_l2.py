#!/usr/bin/env python3
"""Finite-volume electric and plaquette-current spectral comparison."""
import os,sys
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh

data=[np.fromstring(v,sep=' ',dtype=np.int32) for v in open(sys.argv[1])]
labels=np.array([x[:3] for x in data]); moves=np.concatenate([d[3:].reshape(-1,3) for d in data])
n=len(data); rows=np.repeat(np.arange(n,dtype=np.int32),[(len(d)-3)//3 for d in data])
cols,dy,dz=moves.T
def operator(a): return csr_matrix((a,(rows,cols)),shape=(n,n))
A=operator(np.ones(len(rows)))
B=[operator(w/np.sqrt(8)) for w in (dy,dz)]
assert (A!=A.T).nnz==0
for b in B:
    a=b+b.T; assert np.max(np.abs(a.data),initial=0)<1e-14
E=labels[:,:2]/np.sqrt(8)
print("component",n,"exchange nnz",A.nnz,flush=True)
for ge in map(float,sys.argv[2:] or ['.02','.25','1']):
 H=ge*diags(labels[:,2],dtype=float)-A
 eig,X=eigsh(H,k=1,which='SA',tol=2e-12,v0=np.ones(n)/np.sqrt(n))
 e0=eig[0]; psi=X[:,0]; H=H-diags(np.full(n,e0))
 residual=np.linalg.norm(H@psi)
 Z=E*psi[:,None]; Y=(H@Z)/2; M=np.column_stack([b@psi for b in B])
 # Unequal probes may be rank one at special microscopic limits; do not multiply
 # the total spectrum by an individual probe's normalization or count both as states.
 V=np.column_stack([Z[:,0],Y[:,0],M[:,0]])
 Vz=np.column_stack([Z[:,1],Y[:,1],M[:,1]])
 assert max(np.max(abs(V.T@Vz)),np.max(abs(V.T@V - Vz.T@Vz)))<1e-9
 norms=np.linalg.norm(V,axis=0); V/=norms; gram=V.T@V

 # QR-normalized Krylov projection, then transform to physical source strengths.
 U,_=np.linalg.qr(V); Q=U.copy(); T=U
 for i in range(23):
    x=H@T
    for _ in range(2): x-=Q@(Q.T@x)
    T,R,_=np.linalg.svd(x,full_matrices=False)
    T=T[:,R>1e-9]
    if T.shape[1]==0: break
    Q=np.column_stack([Q,T])
 lam,S=eigh(Q.T@(H@Q))
 C=(S.T@(Q.T@V))*(norms*np.array([1,1,1/8]))
 q=2; width=.65/q
 for t in [.9,1.35,1.8,2.25]:
    # Numerically stable ordered-box form; separation > width.
    weights=np.exp(-(t/q-width)*lam)*(np.expm1(-width*lam)/(width*lam))**2
    G=C.T@(weights[:,None]*C)
    x=np.array([0,-.44,1])
    print(t,"gram",*[G[i,j] for i in range(3) for j in range(i,3)],"dressed contrast",x@G@x,"schur", G[2,2]-G[2,:2]@np.linalg.solve(G[:2,:2],G[:2,2]))
