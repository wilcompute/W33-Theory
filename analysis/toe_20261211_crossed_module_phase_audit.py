#!/usr/bin/env python3
"""Strict higher gauge realization and restriction/transgression audit.
C4 -> C24, action by inversion for odd group elements.
This constructs the previous p=6 cyclic 3-cocycle, not a derivation
of the independent order-three reference character.
"""
from itertools import product
from fractions import Fraction as F
from math import gcd
N=12
boundary=lambda x:12*x%24
act=lambda g,x:((-1)**g*x)%4
for g,h,x,y in product(range(24),range(24),range(4),range(4)):
 assert act(g+h,x)==act(g,act(h,x))
 assert act(g,x+y)==(act(g,x)+act(g,y))%4
 assert boundary(act(g,x))==boundary(x)
 assert act(boundary(x),y)==y
assert [x for x in range(4) if boundary(x)==0]==[0,2]
carry=lambda a,b:(a+b)//N
kap=lambda a,b,c:(act(a,carry(b,c))-carry((a+b)%N,c)+carry(a,(b+c)%N)-carry(a,b))%4
om=lambda a,b,c:a*carry(b,c)%2
for a,b,c in product(range(N),repeat=3):
 assert kap(a,b,c)==2*om(a,b,c)
for a,b,c,d in product(range(N),repeat=4):
 assert (om(b,c,d)+om(a,(b+c)%N,d)+om(a,b,c)-om((a+b)%N,c,d)-om(a,b,(c+d)%N))%2==0
# Gauge-invariant product over (1,b,1) detects class p=6; telescopes
# to 1 for any normalized U(1) coboundary.
assert sum(om(1,b,1) for b in range(N))%2==1
for d in [1,2,3,4,6,12]:
 step=N//d
 assert all(om(step*a,step*b,step*c)==(step*a*((b+c)//d))%2 for a,b,c in product(range(d),repeat=3))
 print('subgroup C',d,'restricted twist p mod d',6%d)
# In particular C6 embedded by 1->2 has trivial 3-cocycle;
# every homomorphism C6->C12 has even image.
for t in range(N):
 if 6*t%N==0:
  assert all(om(t*a%N,t*b%N,t*c%N)==0 for a,b,c in product(range(6),repeat=3))
# Slant cocycle in flux m is (-1)^(m carry(a,b)).
# Coboundary of phase exp(2pi i m a/24); ordinary electric
# characters can multiply this trivialization, and are not fixed.
for m,a,b in product(range(N),repeat=3):
 beta=(om(m,a,b)+om(a,b,m)-om(a,m,b))%2
 assert beta==m*carry(a,b)%2
 assert (F(m*a,24)+F(m*b,24)-F(m*((a+b)%N),24)-F(beta,2))%1==0
# CRT split metric category: Z12 twist from Z4 via reduction mod4.
# Check equality up to 3-coboundary explicitly with gauge f(a,b)=(-1)^{a floor(b/4)}.
# floor((b+c)/4) relation includes 3 times carry_12.
f=lambda a,b:a*(b//4)%2
for a,b,c in product(range(N),repeat=3):
 delta=(f(b,c)-f((a+b)%N,c)+f(a,(b+c)%N)-f(a,b))%2
 assert (om(a,b,c)-((a%4)*((b%4+c%4)//4)))%2==delta
print('PASS crossed module, nontrivial class, trivial C6 pullbacks, slant trivialization, CRT split')
print('Order-three reference character is additional data, not forced by order-two associator.')
