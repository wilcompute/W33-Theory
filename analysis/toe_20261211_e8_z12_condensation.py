#!/usr/bin/env python3
"""One-step E8 gluing from D5 + norm-12 circle + A2.
Known E8 lattice and E6 x A2 branching; exact condensation/root census control.
No claim of microscopic mechanism selecting the condensate.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
h=lambda a,q,b:(F(5*a*a,8)+F(q*q,24)+F(b*b,3))%1
A=list(product(range(4),range(12),range(3)));H={(j%4,j%12,j%3) for j in range(12)}
assert all(h(*v)==0 for v in H)
P={v for v in A if all((h(*[(v[i]+u[i])%[4,12,3][i] for i in range(3)])-h(*v)-h(*u))%1==0 for u in H)}
assert P==H and len(H)==12
# H^perp/H trivial; first condensing g^3 gives E6 x A2, then Z3.
assert F(4*12*3,12**2)==1
print('144 -> 12 -> 1: Lagrangian Z12 condensate, determinant-one rank-eight lattice')
def cls(x):
 if all(t%2==0 for t in x):return 2*(sum(x)//2%2)
 if all(t%2==1 for t in x):return 1+2*(sum((t-1)//2 for t in x)%2)
 return None
roots=Counter()
for x in product(range(-2,3),repeat=5):
 a=cls(x)
 if a is None:continue
 for q in range(-4,5):
  if a!=q%4:continue
  for m,n in product(range(-3,4),repeat=2):
   if (m+2*n)%3!=q%3:continue
   if F(sum(t*t for t in x),4)+F(q*q,12)+F(2*(m*m+m*n+n*n),3)==2:roots[q]+=1
assert roots=={0:46,1:48,-1:48,2:30,-2:30,3:16,-3:16,4:3,-4:3}
assert sum(roots.values())==240
print('E8 roots by circle charge:',roots)
print('E6+A2 roots: 46+32=78; off-diagonal roots 162=2*27*3')
