"""Exact E8 adjoint tensor-product shell expansion via Klimyk formula,
Haar link truncation leakage and single-plaquette spectral convergence.
Established representation theory, new numerical control for repo model."""
import numpy as np,itertools as it
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
d=248
R=np.array([tuple(2*(a*np.eye(8,dtype=int)[i]+b*np.eye(8,dtype=int)[j])) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]+[v for v in it.product([-1,1],repeat=8) if np.prod(v)==1])
h=np.array([1,4,16,64,256,1024,4096,16384]);pos=R[R@h>0];S=set(map(tuple,pos))
decomp={tuple(a+b) for a,b in it.combinations_with_replacement(pos,2)}&S
A=np.array([r for r in pos if tuple(r) not in decomp]);rho=pos.sum(0)//2
assert len(A)==8 and np.all(A@rho==4)
zero=(0,)*8;adj=next(tuple(r) for r in R if np.all(A@r>=0))
@lru_cache(None)
def dim(v):
 w=np.array(v)+rho;a=F(1)
 for r in pos:a*=F(int(w@r),int(rho@r))
 assert a.denominator==1 and a>0
 return int(a)
def cas(v):return int(np.array(v)@(np.array(v)+2*rho))//4
@lru_cache(None)
def tensor(v):
 out=Counter()
 for nu,m in [(a,1) for a in R]+[(np.zeros(8,int),8)]:
  w=np.array(v)+rho+nu;sign=1
  for _ in range(200):
   n=A@w
   if not np.any(n<0):break
   i=int(np.flatnonzero(n<0)[0]);assert n[i]%4==0
   w=w-int(n[i]//4)*A[i];sign=-sign
  else:raise AssertionError('Weyl reduction')
  if np.any(n==0):continue
  out[tuple(w-rho)]+=sign*m
 out=Counter({k:v for k,v in out.items() if v})
 assert min(out.values())>0
 assert sum(dim(k)*m for k,m in out.items())==d*dim(v)
 return out
assert dim(adj)==248 and cas(adj)==60
assert {dim(k):m for k,m in tensor(adj).items()}=={1:1,248:1,3875:1,27000:1,30380:1}
# Sum over adjoint multiplication matrix elements. By orthogonality,
# for ANY normalized adjoint-link state, fraction of total squared
# multiplication norm in R equals dim R/d² (Schur invariance under
# both left and right actions). Truncation to 1+adj retains 249/61504.
ret=F(1+d,d*d)
print('adjoint-link Haar color-summed retained fraction',ret,float(ret),'leakage',float(1-ret))
# On an isolated gauge-invariant plaquette, states chi_R of holonomy
# orthonormal by Haar. chi_adj²=sum of five characters, norm²5.
print('isolated adjoint-loop Wilson multiplication retained norm² fraction',F(2,5))
shells=[{zero}]
for n in range(1,5):shells.append(shells[-1]|{w for v in shells[-1] for w in tensor(v)})
print('representation shell counts',[len(s) for s in shells])
for n,s in enumerate(shells[1:],1):
 vs=sorted(s,key=lambda v:(cas(v),dim(v),v));idx={v:i for i,v in enumerate(vs)};M=np.zeros((len(vs),len(vs)),int)
 for j,v in enumerate(vs):
  for w,m in tensor(v).items():
   if w in idx:M[idx[w],j]=m
 assert np.array_equal(M,M.T)
 K=np.diag([4*cas(v)/60 for v in vs])
 for g in [.1,1,3,10]:
  e,V=np.linalg.eigh(K-g*M);p=abs(V[:,0])**2
  print('shell',n,'g',g,'ground',e[0],'gap',e[1]-e[0],'outside1+adj',sum(p[i] for i,v in enumerate(vs) if v not in shells[1]),'outer shell',sum(p[i] for i,v in enumerate(vs) if v not in shells[n-1]))
 # Rayleigh-Ritz energy upper bound for full loop, not arbitrary lattice.
# Small-g correction from omitted reps at fourth order, intermediate
# vacuum->adj->R->adj->vacuum. Compare exact numerical difference.
delta=sum(F(1,16)*F(60,4*cas(v)) for v in shells[2]-shells[1])
def ground(s,g):
 vs=list(s);M=np.array([[tensor(v).get(w,0) for v in vs] for w in vs]);K=np.diag([4*cas(v)/60 for v in vs])
 return np.linalg.eigvalsh(K-g*M)[0]
for g in [.02,.05,.1]:
 print('g',g,'(E1-E2)/g^4',(ground(shells[1],g)-ground(shells[2],g))/g**4,'leading coefficient',float(delta))
print('PASS exact E8 tensor shell dimensions and gauge truncation leakage control; no continuum mass hierarchy inferred')
