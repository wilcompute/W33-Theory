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
 print(f'ge={ge:g} E0={e0:.12f} ground residual {residual:.3g}',flush=True)
 print('norms',norms,'cosines',gram[0,1],gram[0,2],gram[1,2], 'dressed norm outside E,bareB', (1-gram[2,:2]@np.linalg.solve(gram[:2,:2],gram[:2,2]))**.5,flush=True)
 U,_=np.linalg.qr(V)
 Q=U.copy();T=U
 for i in range(int(os.getenv("EB_KRYLOV_BLOCKS","18"))):
    x=H@T
    for _ in range(2): x-=Q@(Q.T@x)
    T,R,_=np.linalg.svd(x,full_matrices=False)
    T=T[:,R>1e-9]
    if T.shape[1]==0:break
    Q=np.column_stack([Q,T])
 K=Q.T@(H@Q);lam,S=eigh(K);f=Q@S[:,0]; fres=np.linalg.norm(H@f-lam[0]*f)
 C=Q.T@V
 print(f'first supported Ritz gap {lam[0]:.10f}, residual {fres:.3g}, individual pole fractions {(S[:,0]@C)**2}',flush=True)
 for inds in ([0],[0,1],[0,2],[0,1,2]):
    W=V[:,inds]; K=W.T@(H@W); G=W.T@W
    es,cs=eigh(K,G); v=W@cs[:,0]
    overlap=(f@v)**2; sigma=np.linalg.norm(H@v-es[0]*v)
    print('variational',str(inds),f'gap {es[0]:.10f} sigma {sigma:.9f} fraction {overlap:.9f}',flush=True)
 # Filtered 3-moment block at h=.7, same hat q=2 and early h0=.3 control.
 SPEC=S.T@C
 d=np.exp(-.15*lam)-np.exp(-.30*lam)
 F0=SPEC.T@((d*d)[:,None]*SPEC)
 F1=SPEC.T@((d*d*np.exp(-.35*lam))[:,None]*SPEC)
 fv,vc=eigh(F1,F0)
 if fv[-1]>0:
    c=vc[:,-1]
    weights=(SPEC@c*d)**2
    print(f'filtered variational speed {-np.log(fv[-1])/.7:.9f}, best line fraction {weights[0]/sum(weights):.9f}, electric-only {SPEC[0,0]**2*d[0]**2/F0[0,0]:.9f}',flush=True)
