#!/usr/bin/env python3
"""Reference representation and logical carrier fault audit.
Find best character-projected carrier seeds, search numerical distance>=2
code, check affine relabelings and computational-basis Clifford monomial
restriction. Numerical search cannot prove nonexistence.
"""
import numpy as np,itertools as it
from scipy.optimize import least_squares
from collections import Counter
from toe_20261211_d4_reference_phase_lift import U,D,Ra,W,P1,P2,maps,h,power,chi,Q,V,basis,lk,pauli
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Y=1j*X@Z
# Symmetry of reference permutation alone: find affine cube labelings.
perm=np.array([np.argmax(abs(q),axis=0) for q in Q])
perms=np.unique(perm,axis=0)
def affine(p):return all(p[a^b]==p[a]^p[b]^p[0] for a,b in [(1,2),(1,4),(2,4),(3,4)])
ok=[]
for tail in it.permutations(range(1,8)):
 # Can fix label of frame0 to 0 by translation.
 rel=np.array((0,)+tail);inv=np.argsort(rel)
 if all(affine(rel[p[inv]]) for p in perms):ok.append(rel)
print('reference permutation image',len(perms),'affine labelings fixing frame0',len(ok),flush=True)
# Computational-basis monomial Clifford condition: affine permutation,
# phases relative to first basis state powers of i, and degree<=2 phase.
phasecounts=Counter()
for q,p in zip(Q,perm):
 ph=q[p,np.arange(8)];r=ph/ph[0]
 phasecounts[('constant' if np.allclose(r,1) else 'nonconstant')]+=1
 if not np.allclose(r,1):assert max(abs(r**4-1))>1e-8
print('monomial phase counts',phasecounts,'nonconstant cube-root ratios obstruct Clifford in any relabeling of this frame basis',flush=True)
# Stronger obstruction: a diagonal frame rephasing leaves eigenphases at
# fixed points unchanged. Find one group element with unequal fixed phases.
witness=[]
for k,q in enumerate(Q):
 p=perm[k];fixed=np.where(p==np.arange(8))[0]
 if len(fixed)>1 and max(abs((q[fixed,fixed]/q[fixed[0],fixed[0]])**4-1))>1e-8:
  witness.append((k,fixed.tolist(),q[fixed,fixed].tolist()))
assert witness
print('fixed-frame phase-ratio obstruction (invariant under diagonal rephasing)',witness[0],flush=True)
# Character-projected carrier basis, Frob-normalized isometries.
vs=[sum(U[k]@v@D[tuple(Ra[k])].conj().T*chi(k).conjugate() for k in h)/len(h) for v in maps]
u,s,_=np.linalg.svd(np.stack([v.flatten() for v in vs],axis=1),full_matrices=False)
rank=sum(s>1e-8);assert rank==10
F=u[:,:rank].T.reshape(rank,64,2)*np.sqrt(2)
# Every coefficient vector of norm1 gives an isometry by Schur.
assert np.allclose(np.einsum('iua,jub->ijab',F.conj(),F),np.eye(rank)[:,:,None,None]*I)
errs=[]
for site in range(6):
 for x,z in [(1,0),(0,1),(1,1)]:
  a=np.zeros(6,int);b=a.copy();a[site]=x;b[site]=z;errs.append(pauli(a,b))
A=np.array([np.einsum('iua,uv,jvb,ba->ij',F.conj(),E,F,L)/2 for E in errs for L in [X,Y,Z]])
assert np.allclose(A,A.conj().transpose(0,2,1))
def fun(v):
 c=v[:rank]+1j*v[rank:];return np.r_[np.einsum('i,aij,j->a',c.conj(),A,c).real,np.vdot(c,c).real-1]
def jac(v):
 c=v[:rank]+1j*v[rank:];a=A@c;return np.vstack([2*np.hstack([a.real,a.imag]),2*v])
rng=np.random.default_rng(201)
best=None
for i in range(16):
 v=rng.normal(size=2*rank);v/=np.linalg.norm(v)
 res=least_squares(fun,v,jac=jac,ftol=1e-12,xtol=1e-12,gtol=1e-12,max_nfev=500)
 val=np.linalg.norm(fun(res.x))
 if best is None or val<best[0]:best=val,res.x.copy()
 if val<1e-9:break
print('character-subspace numerical error-detection residual',best[0],flush=True)
if best[0]<1e-9:
 c=best[1][:rank]+1j*best[1][rank:];c/=np.linalg.norm(c);v=np.einsum('i,iua->ua',c,F)
 assert np.allclose(v.conj().T@v,I)
 assert max(np.linalg.norm(v.conj().T@E@v-np.trace(v.conj().T@E@v)/2*I) for E in errs)<1e-8
 bad=0;maxres=0
 for i,j in it.combinations(range(6),2):
  for p,q in it.product([(1,0),(0,1),(1,1)],repeat=2):
   x=np.zeros(6,int);z=x.copy();x[i],z[i]=p;x[j],z[j]=q
   m=v.conj().T@pauli(x,z)@v;res=np.linalg.norm(m-np.trace(m)/2*I);bad+=res>1e-8;maxres=max(maxres,res)
 print('weight2 detection failures',bad,'max residual',maxres,'candidate coefficients',c.tolist(),flush=True)
 print('numerical carrier detects single-site errors, not a certified exact code or fault-tolerant circuit')
else:print('no numerical distance>=2 witness found; this is not a no-go')
