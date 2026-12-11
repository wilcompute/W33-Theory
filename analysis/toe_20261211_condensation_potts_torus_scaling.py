#!/usr/bin/env python3
"""Flat-sector condensation: exact quotient Potts reduction and small torus ED.
Triangle-edge torus (x,y),(x+1,y),(x,y+1),(x+1,y+1).
The cocycle can be removed within a fixed flat holonomy orbit when its
constant gauge stabilizer has trivial phase, as in previous 3x3 test.
No nonflat spectra, thermodynamic critical point, or common speed theorem.
"""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from itertools import product
def model(q,d,Lx,Ly,hol=(0,0),ring=False):
 N=Lx*Ly;nn=q**(N-1);ids=np.arange(nn)
 p=np.zeros((nn,N),dtype=np.int16)
 for i in range(1,N):p[:,i]=ids//q**(N-1-i)%q
 powers=np.array([q**(N-1-i) for i in range(1,N)])
 r=[];c=[];v=[]
 for i in range(N):
  for a in range(q):
   if not i:pp=(p[:,1:]-a)%q
   else:
    pp=p[:,1:].copy();pp[:,i-1]=(pp[:,i-1]+a)%q
   r.append(pp@powers);c.append(ids);v.append(np.full(nn,-1/q))
 H=coo_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(nn,nn)).tocsr()
 bad=np.zeros(nn)
 dirs=[(1,0)] if ring else [(1,0),(0,1),(1,1)]
 for x,y in product(range(Lx),range(Ly)):
  i=x*Ly+y
  for a,b in dirs:
   u,w=x+a,y+b;j=(u%Lx)*Ly+w%Ly
   shift=(u//Lx)*hol[0]+(w//Ly)*hol[1]
   bad+=((p[:,j]-p[:,i]+shift)%d!=0)
 return H,bad
def low(H,bad,l,k=2):
 vals=eigsh(H+l*diags(bad),k=k,which='SA',return_eigenvectors=False,tol=1e-9,v0=np.random.default_rng(17).normal(size=len(bad)))
 return np.sort(vals)
# Explicit full-Z12 flat-sector control on 2x2 compared with d-state reduction.
for d in [3,4,12]:
 H,bad=model(12,d,2,2);h,b=model(d,d,2,2)
 for l in [.25,.6,1.2]:
  a=low(H,bad,l);e=low(h,b,l)
  assert abs(a[0]-e[0])<1e-8
  print('full 12 vs reduced',d,l,'E0',e[0],'full gap',a[1]-a[0],'reduced gap',e[1]-e[0],flush=True)
# In the reduced q=d sector, both untwisted and unit quotient holonomy
# have identical kinetic operator; different diagonal penalties.
for d in [3,4]:
 for Lx,Ly in [(2,2),(2,3),(3,3)]:
  h,b=model(d,d,Lx,Ly);_,bt=model(d,d,Lx,Ly,(1,0))
  for l in [.25,.6,1.2]:
   a=low(h,b,l);e=low(h,bt,l,k=1)[0]
   assert e>=a[0]-1e-8
   print('torus',d,Lx,Ly,l,'gap',a[1]-a[0],'twist energy',e-a[0],flush=True)
# 1D self-dual control H=-sum Pplus + lambda sum (1-delta).
# At lambda=1 for q=3,4, critical in thermodynamic limit. Neutral global
# shift sector only; finite-size gaps not direct velocities.
for d,ns in [(3,[4,5,6,7,8,9]),(4,[4,5,6,7,8])]:
 for L in ns:
  h,b=model(d,d,L,1,ring=True);a=low(h,b,1)
  print('selfdual 1D',d,L,'neutral gap',a[1]-a[0],'L gap',L*(a[1]-a[0]),flush=True)
# Scaling an independent copy by c changes all gaps and its cone by c.
# Product criticality alone does not lock speeds. No lattice RG matching.
print('PASS flat-sector reduction and finite-volume spectra')
