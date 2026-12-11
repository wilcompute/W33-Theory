#!/usr/bin/env python3
"""Nonabelian two/three-primary associator and exceptional cubic control.
G=C12 semidirect C2 by inversion. A new p=10 twist is NOT the original
p=6 exceptional category. The p=6 restriction is retained on C4.
"""
from itertools import product
import numpy as np
G=list(product(range(12),range(2)))
sgn=lambda g:1-2*g[1]
mul=lambda g,h:((g[0]+sgn(g)*h[0])%12,(g[1]+h[1])%2)
carry=lambda g,h:(g[0]+sgn(g)*h[0]-mul(g,h)[0])//12
# a is a twisted 1-cocycle mod 12; carry is a twisted integral 2-cocycle.
# Cup product with sign action on both factors is an ordinary 3-cocycle.
for g,h,k in product(G,repeat=3):
 assert mul(mul(g,h),k)==mul(g,mul(h,k))
 assert sgn(g)*carry(h,k)-carry(mul(g,h),k)+carry(g,mul(h,k))-carry(g,h)==0
for p in [6,4,10]:
 om=lambda g,h,k:p*g[0]*sgn(g)*carry(h,k)%12
 for g,h,k,l in product(G,repeat=4):
  assert (om(h,k,l)-om(mul(g,h),k,l)+om(g,mul(h,k),l)-om(g,h,mul(k,l))+om(g,h,k))%12==0
 assert sum(om((1,0),(b,0),(1,0)) for b in range(12))%12==p
 for n in [3,4,6,12]:
  step=12//n
  assert sum(om((step,0),(step*b,0),(step,0)) for b in range(n))%12==step*(p%n)%12
 print('nonabelian twist',p,'cyclic restrictions C3,C4,C6,C12',[p%n for n in [3,4,6,12]])
# Exact trinification cubic: det A+det B+det C-tr ABC. Cyclic permutation
# and reversal/transposition generate S3. C12 rotation maps to block cycle.
# This is a specified group action on cubic variables, not the D4
# homological group or a derivation of the physical E6 gauge group.
def det(A):
 return int(A[0,0]*(A[1,1]*A[2,2]-A[1,2]*A[2,1])-A[0,1]*(A[1,0]*A[2,2]-A[1,2]*A[2,0])+A[0,2]*(A[1,0]*A[2,1]-A[1,1]*A[2,0]))
def cubic(v):return sum(map(det,v))-int(np.trace(v[0]@v[1]@v[2]))
def act(g,v):
 if g[1]:v=[v[1].T,v[0].T,v[2].T]
 a=g[0]%3;return v[a:]+v[:a]
rng=np.random.default_rng(12871)
for _ in range(12):
 v=list(rng.integers(-4,5,size=(3,3,3)))
 for g,h in product(G,repeat=2):
  assert np.array_equal(act(g,act(h,v)),act(mul(g,h),v))
  assert cubic(act(g,v))==cubic(v)
# Exact block-phase action: multiply A,B,C by cube roots with exponent sum0.
# Each det phase is 1; trABC phase 1. Together with permutations gives
# monomial group C3^2 semidirect S3 (on phase exponent labels).
assert len([v for v in product(range(3),repeat=3) if sum(v)%3==0])==9
# Reflection sends phases to permuted phases; transpose is linear, not conjugation.
print('PASS 24-element dihedral higher composition with p=6,4,10; invariant E6 cubic')
print('p=10 is optional new 3-primary class, not forced by original metric category or reference character')
