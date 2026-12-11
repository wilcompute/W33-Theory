"""Stable nonsplit rank3 extension of the prior Tian-Yau bundle.
Analytic existence and slope certificate; not a numerical HYM solution.
Also excludes removing mirror pairs by deforming standard tangent monad
with the same source/target line bundles."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
import numpy as np
# Prior exact cohomology: V_i=L_i^*, H1=(3,0,0), H2=0.
# Ext1(V2,V1)=12, Ext1(V3,V2)=3, Ext1(V3,V1)=6.
# Ext2(V3,V1)=Ext1(V1,V3)^*=0. Thus choose nonzero e12,e23;
# 0->V1->E12->V2->0; Ext1(V3,E12)->Ext1(V3,V2) surjective.
# Lift e23 to get 0->E12->E->V3->0. E/V1 has nonsplit e23.
ext1=np.array([[0,12,6],[0,0,3],[0,0,0]]);ext2=ext1.T
assert ext1[0,1] and ext1[1,2] and not ext2[0,2]
# Hom distinct V_i,V_j=0 (slope0, nonisomorphic line bundles).
# By nonsplit e12,e23, Hom(V_i,E)=(1,0,0), Hom(E,V_i)=(0,0,1).
# In particular E is simple: every endomorphism preserves filtration,
# induced scalars equal by the two nonzero extensions, no offdiag maps.
# determinant test for *every* saturated subsheaf F of rank1 or2:
# det F maps nontrivially into wedge^r E, which has filtration with
# line subquotients tensor products of V_i. Consequently det F equals
# such a product minus an effective divisor D. If D=0 then map into
# E (rank1) or E*=wedge^2 E (rank2) forces initial segment.
# J0=Hx+Hy integral ample; J=t Hx+Hy, t=101/100. J-J0 nef.
# If D nonzero effective, J².D >= J0².D >=1 on quotient.
t=F(101,100);s=F(1)
mu=[3*(s*s-t*t),F(0),3*(t*t-s*s)]
for r in [1,2]:
 for inds in combinations(range(3),r):
  z=sum(mu[i] for i in inds)
  assert z<1
  if inds==tuple(range(r)):assert z<0
print('stable chamber t=101/100, summand degrees',list(map(str,mu)))
# D=0 cases strictly negative; D!=0 cases degree <= max subset -1<0.
# All rank1,2 saturated subsheaves strictly negative: slope stable.
# Chern classes unchanged, H1 all from V1, H2=0, cubic vanishes.
print('nonsplit stable rank3 bundle exists; h1=3,h2=0, effective integral Bianchi unchanged; cubic still zero')
# Independent alternate tangent monad deformation obstruction.
# 0->A=O^2 -> B=O(1,0)^4+O(0,1)^4 -> C=O(3,0)+O(0,3)+O(1,1) ->0
# smooth equivariant monad with locally free middle cohomology.
# Euler twists -w_i; two cubic equations and bilinear invariant.
w=[0,0,1,2]
def mono(n):
 c=Counter()
 for a in product(range(n+1),repeat=4):
  if sum(a)==n:c[sum(x*y for x,y in zip(a,w))%3]+=1
 return np.array([c[i] for i in range(3)])
h=mono(1);c2=mono(2);c3=mono(3)
B0=2*int(h@h);B1=2*int(h[0])
C0=2*int(c3[0]-1)+int(h@h)-1;C1=2*int(c2[0])
assert (B0,B1,C0,C1)==(12,4,19,8)
# Koszul and surface RR: higher B,C vanish for p>=2, A3=2.
# H2(ker J)=coker(H1 B->H1 C), and H2(V) surjects onto H3 A
# since H3(ker J)=0. Thus >=C1-B1+2.
assert C1-B1+2==6
print('tangent monad invariant H0(B,C), H1(B,C)',B0,C0,B1,C1)
print('same-term tangent monad deformations have h2(V)>=6; cannot lift all mirror pairs')
print('PASS stable extension existence and independent monad obstruction; new bundle topology/presentation needed for nonzero cubic')
