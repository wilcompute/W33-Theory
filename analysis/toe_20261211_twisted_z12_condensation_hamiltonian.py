#!/usr/bin/env python3
"""Exceptional metric group equals order-two twisted Z12 double modulo E8.
Flat-sector local vertex moves via triangulated prisms on 3x3 torus.
Endpoint condensation projectors, no finite-coupling critical exponent claim.
Hu-Wan-Wu, Phys Rev B 87,125114 (2013).
"""
from itertools import product,combinations
from fractions import Fraction as F
from math import gcd,lcm
import random
A=list(product(range(4),range(12),range(3)))
h=lambda v:(F(5*v[0]**2,8)+F(v[1]**2,24)+F(v[2]**2,3))%1
H={(i%4,i%12,i%3) for i in range(12)}
order=lambda v:lcm(4//gcd(v[0],4),12//gcd(v[1],12),3//gcd(v[2],3))
assert not any(len(H&{tuple(i*x%n for x,n in zip(v,(4,12,3))) for i in range(12)})==1 for v in A if order(v)==12 and h(v)==0)
phi=lambda e,m:(e%4,(e+m)%12,e%3)
assert len({phi(e,m) for e,m in product(range(12),repeat=2)})==144
assert all(h(phi(e,m))==(F(e*m,12)+F(m*m,24))%1 for e,m in product(range(12),repeat=2))
print('metric isometry to twisted Z12 double (p=6); no isotropic complement')
N=12
def omega(a,b,c):return (a*((b+c)//N))%2
for a,b,c,d in product(range(N),repeat=4):
 assert (omega(b,c,d)+omega(a,(b+c)%N,d)+omega(a,b,c)-omega((a+b)%N,c,d)-omega(a,b,(c+d)%N))%2==0
L=3
vid=lambda x,y:(x%L)*L+y%L
tri=[]
for x,y in product(range(L),repeat=2):
 for pts in [[(x,y),(x+1,y),(x+1,y+1)],[(x,y),(x+1,y+1),(x,y+1)]]:
  tri.append(sorted(pts,key=lambda p:vid(*p)))
edges={}
for pts in tri:
 for p,q in combinations(pts,2):
  i,j=vid(*p),vid(*q);d=(q[0]//L-p[0]//L,q[1]//L-p[1]//L)
  assert (i,j) not in edges or edges[i,j]==d
  edges[i,j]=d
tri=[tuple(vid(*p) for p in pts) for pts in tri]
def init(p,h):return {e:(p[e[1]]-p[e[0]]+d[0]*h[0]+d[1]*h[1])%12 for e,d in edges.items()}
def move(g,v,s):
 t=lambda i:s if i==v else 0
 z={(i,j):(x+t(j)-t(i))%12 for (i,j),x in g.items()};p=0
 for i,j,k in tri:
  if v not in (i,j,k):continue
  # three oriented tetrahedra of the prism; signs are real +/-1
  p^=omega(g[i,j],g[j,k],t(k))^omega(g[i,j],t(j),z[j,k])^omega(t(i),z[i,j],z[j,k])
 return z,p
rng=random.Random(12)
for d in [1,3,4,12]:
 # d electric condensate order, residual subgroup d Z12 of size 12/d.
 # H(lambda)=-sum A_G -sum B_flat + lambda sum_e(1-P_e^K).
 # On all-K configurations P A_G P=(1/d)A_K, verified by which
 # shifts survive projection. At strict restricted endpoint H_K
 # is a commuting projector Hamiltonian (flat sector), gap >=1 in
 # unit projector normalization (not the gap along interpolation).
 n=12//d
 for a,b,c in product(range(n),repeat=3):
  assert omega(d*a,d*b,d*c)==(d*a*((b+c)//n))%2
 for _ in range(100):
  g=init([d*rng.randrange(n) for i in range(9)],[d*rng.randrange(n) for i in range(2)])
  v,w=rng.sample(range(9),2);s,t=[d*rng.randrange(n) for i in range(2)]
  z,p=move(g,v,s);a,b=move(z,w,t);z,q=move(g,w,t);c,e=move(z,v,s);assert a==c and p^b==q^e
  z,p=move(g,v,s);a,b=move(z,v,t);c,e=move(g,v,(s+t)%12);assert a==c and p^b==e
  assert [s for s in range(N) if all(x%d==0 for x in move(g,v,s)[0].values())]==list(range(0,N,d))
 # global stabilizer of any flat orbit is constant gauge shift;
 # verify phase 1 for its generator on all holonomy representatives.
 for h0 in product(range(0,N,d),repeat=2):
  g=init([0]*9,h0);z=g;p=0
  for v in range(9):z,q=move(z,v,d%12);p^=q
  assert z==g and p==0
 print('condensate order',d,'residual Z',n,'twist class',6%n,'torus ground sectors',n*n)
# Twist 6 mod 3 is trivial, twist 6 mod 4 is nontrivial.
# Metric group does not determine absolute chiral central charge:
# exceptional parent has c=8, double c=0. Stack invertible E8 layer.
print('PASS cocycle, sampled local projector relations, all global holonomy stabilizers')
