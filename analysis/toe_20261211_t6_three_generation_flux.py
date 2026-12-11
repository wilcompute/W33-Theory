#!/usr/bin/env python3
"""Factorized T6 SU3 flux: exact 3-index census and anomaly obstruction.
T6=E1 x E2 x E3, rank3 direct sum of line bundles, sum c1=0.
Flat torus, no negative-tension sources. Not a heterotic vacuum.
"""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import prod
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
V=[(a,b,-a-b) for a,b in product(range(-3,4),repeat=2) if abs(a+b)<=3 and (a or b)]
C=Counter();examples=[]
for cols in product(V,repeat=3):
 rows=list(zip(*cols))
 if sum(map(prod,rows))!=3:continue
 u=cross(rows[0],rows[1])
 if min(u)>0 or max(u)<0:
  u=tuple(abs(x) for x in u);assert all(dot(r,u)==0 for r in rows)
  cost=sum(dot(c,c) for c in cols);C[cost]+=1;examples.append((cost,cols,u))
assert C=={14:36,18:36,26:108,30:36,34:72,38:108}
print('positive-slope index3 ordered flux triples with all entries <=3:',sum(C.values()),'norm census',C)
cols=((-1,-1,2),(-1,1,0),(2,-1,-1))
rows=list(zip(*cols));u=(1,3,2)
assert all(dot(r,u)==0 for r in rows)
assert list(map(prod,rows))==[2,1,0]
# c2(V)=-sum_{i<j}(column_i dot column_j) omega_i omega_j
c2=tuple(-dot(cols[i],cols[j]) for i,j in [(0,1),(0,2),(1,2)])
assert c2==(0,3,3)
# J_i=1/u_i suffices for slopes: mu(L)=2*prod(J)*dot(c1,1/J).
J=tuple(F(1,x) for x in u)
pair=c2[0]*J[2]+c2[1]*J[1]+c2[2]*J[0]
assert pair==4
# General HYM identity: for each primitive flux row f,
# sum_{i<j} f_i f_j J_remaining=-prod(J)/2 sum_i (f_i/J_i)^2.
assert pair==prod(J)*sum(sum((F(x)/j)**2 for x,j in zip(r,J)) for r in rows)/2
# Kunneth on elliptic curves: positive degree H0=d, negative H1=-d;
# zero degree with generic nontrivial flat factor has zero cohomology.
def coh(r,flat=True):
 ans=[1]
 for d in r:
  fac=[d,0] if d>0 else [0,-d] if d<0 else [0,0] if flat else [1,1]
  a=[0]*(len(ans)+1)
  for i,x in enumerate(ans):
   for j,y in enumerate(fac):a[i+j]+=x*y
  ans=a
 return ans
assert [coh(r) for r in rows]==[[0,0,2,0],[0,0,1,0],[0,0,0,0]]
assert coh(rows[2],False)==[0,2,2,0]
print('example rows',rows,'slope reciprocals',u,'index',sum(map(prod,rows)),'c2',c2,'c2.J',pair)
print('generic compatible flat line twists: h^1=0,h^2=3; trivial zero-degree factor adds 2 vectorlike pairs')
# Determinant-one twists can choose flat L3 nontrivial on E2 and compensate L1.
# c2(T6)=0; c2(V) J>0 for nonzero slope-zero flux. Hidden HYM bundles and
# effective five-branes contribute nonnegative J pairing, so Bianchi fails.
# Thus no such nonzero flux on a flat Kahler torus with ordinary sources.
# Smooth CY standard embedding instead index(TX)=chi(X)/2.
# Free quotient of cover chi=-72 by order12 gives chi=-6, index=-3.
# Known Candelas/Constantin/Mishra three-generation examples; no vacuum derivation.
assert F(-72,12*2)==-3
print('PASS: exact three-index flux is NOT anomaly-consistent on flat T6')
