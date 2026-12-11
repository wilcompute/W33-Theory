#!/usr/bin/env python3
"""Finite-lattice nonlinear diffeomorphism closure test and invariant cubic.
The 1D primitive-direction restriction is a necessary test of the naive
continuum replacement, not a no-go for all discrete gravity formulations.
"""
import numpy as np
from fractions import Fraction as F
from itertools import product
from collections import Counter
# Collocated realization of preceding staggered derivative (phase shift).
# D=(T-I)[1+(2-T-T^-1)/24+3(2-T-T^-1)^2/640].
def stencil(n,improved):
 T=np.roll(np.eye(n,dtype=np.int64),-1,axis=1).T
 # T maps f_i to f_(i+1).
 I=np.eye(n,dtype=np.int64);L=2*I-T-T.T
 return (T-I)@(1920*I+80*L+9*L@L) if improved else T-I
def br(D,f,g):return f*(D@g)-g*(D@f)
def rank_mod(rows,p=1009):
 piv={}
 for r in rows:
  a=np.array(r,dtype=np.int64).ravel()%p
  for j in range(len(a)):
   if not a[j]:continue
   if j in piv:a=(a-a[j]*piv[j])%p
   else:
    piv[j]=a*pow(int(a[j]),-1,p)%p;break
 return len(piv),list(piv.values())
for n in [5,7,9]:
 for improved in [False,True]:
  D=stencil(n,improved);I=np.eye(n,dtype=np.int64)
  L=[np.diag(f)@D for f in I]
  assert not np.any(D@np.ones(n,dtype=int))
  for i,j,k in product(range(n),repeat=3):
   f,g,h=I[i],I[j],I[k]
   J=br(D,f,br(D,g,h))+br(D,g,br(D,h,f))+br(D,h,br(D,f,g))
   if np.any(J):break
  else:raise AssertionError('unexpected Jacobi')
  C=L[i]@L[j]-L[j]@L[i]
  assert rank_mod(L+[C])[0]>n or any(rank_mod(L+[a@b-b@a])[0]>n for a,b in product(L,repeat=2))
  print('N',n,'improved',improved,'Jacobi witness',i,j,k,J.tolist())
  # Generate Lie algebra over F_1009, lower bound for rational closure.
  p=1009;rank,vec=rank_mod(L,p)
  while True:
   mats=[v.reshape(n,n) for v in vec]
   rows=vec+[a@b-b@a for a,b in product(L,mats)]
   rr,vv=rank_mod(rows,p)
   if rr==rank:break
   rank,vec=rr,vv
  assert rank==n*(n-1)
  print('closure dimension',rank,'vs naive',n,'full row-sum-zero algebra')
# Pointwise finite-set algebra has no nonzero derivation:
# D(e_i)=D(e_i^2)=2e_i D(e_i) forces D(e_i)=0.
# Exact invariant nonlinear interaction using linearized curvature.
# At each real momentum q, R(h)=double curl. Gauge delta h=q xi^T+xi q^T.
from toe_20261211_fcc_oblique_canonical_gravity import H,mat
def curl(q,h):
 return np.array([q[i]*q[k]*h[j,l]-q[i]*q[l]*h[j,k]-q[j]*q[k]*h[i,l]+q[j]*q[l]*h[i,k] for i,j,k,l in product(range(3),repeat=4)])
rng=np.random.default_rng(12871)
for _ in range(50):
 th=rng.uniform(-np.pi,np.pi,3);a=np.sin(th/2);q=2*a*(1+a*a/6+3*a**4/40)
 h=rng.normal(size=(3,3));h=h+h.T;xi=rng.normal(size=3)
 delta=np.outer(q,xi)+np.outer(xi,q)
 R=curl(q,h);R1=curl(q,h+delta)
 assert np.allclose(R,R1)
 # A local positive completed-square curvature self-interaction, with cubic.
 lam=.2
 assert np.allclose(np.sum((R+lam*R**2)**2),np.sum((R1+lam*R1**2)**2))
 # This h-only interaction commutes with linear scalar constraint; momentum
 # constraint bracket is its gauge variation, zero. Nonlinear abelian
 # dynamics, not the nonabelian Dirac algebra of Einstein gravity.
print('PASS: naive nonlinear diffeo algebra fails; higher-derivative cubic curvature interaction preserves linear constraints')
