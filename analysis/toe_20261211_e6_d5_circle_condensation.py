#!/usr/bin/env python3
"""E6 level-one condensation from D5_1 x U(1)_12 and root lattice gluing.
Known E6 branching independently reproduced, not a new physical Higgs mechanism.
F/R coherence in cyclic factors tested with rational phase exponents.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
for n,p in [(4,5),(12,1)]:
 def f(a,b,c):return F(p*a*((b+c)//n))
 def r(a,b):return F(p*a*b,n)
 for a,b,c,d in product(range(n),repeat=4):
  assert (f(b,c,d)+f(a,(b+c)%n,d)+f(a,b,c)-f((a+b)%n,c,d)-f(a,b,(c+d)%n))%2==0
 for a,b,c in product(range(n),repeat=3):
  assert (r(a,(b+c)%n)-r(a,b)-r(a,c)-f(b,a,c)+f(a,b,c)+f(b,c,a))%2==0
  assert (r((a+b)%n,c)-r(a,c)-r(b,c)-f(a,b,c)+f(a,c,b)-f(c,a,b))%2==0
print('cyclic pentagon and both hexagons verified')
A=list(product(range(4),range(12)));g=lambda a:(a,(-3*a)%12)
add=lambda x,y:((x[0]+y[0])%4,(x[1]+y[1])%12)
h=lambda x:(F(5*x[0]**2,8)+F(x[1]**2,24))%1
H=[g(a) for a in range(4)];assert all(h(x)==0 for x in H)
P=[x for x in A if all((h(add(x,y))-h(x)-h(y))%1==0 for y in H)]
assert P==[x for x in A if (x[1]-x[0])%4==0]
orb={}
for x in P:orb.setdefault((x[1]+3*x[0])%12,[]).append(x)
assert len(P)==12 and len(orb)==3 and [set(h(x) for x in orb[j]) for j in [0,4,8]]==[{0},{F(2,3)},{F(2,3)}]
print('48 sectors -> 12 deconfined -> 3 local sectors',orb)
def FF(a,b,c):return (5*a*((b+c)//4)+g(a)[1]*((g(b)[1]+g(c)[1])//12))%2
def RR(a,b):return (F(5*a*b,4)+F(g(a)[1]*g(b)[1],12))%2
pairs=list(product(range(1,4),repeat=2));sol=[]
for bits in product(range(2),repeat=9):
 m=dict(zip(pairs,bits));m=lambda a,b,d=m:d.get((a,b),0)
 if all((m(a,b)+m((a+b)%4,c)-m(b,c)-m(a,(b+c)%4)-FF(a,b,c))%2==0 for a,b,c in product(range(4),repeat=3)) and all((m(a,b)-m(b,a)-RR(a,b))%2==0 for a,b in product(range(4),repeat=2)):sol.append(bits)
assert len(sol)==8
print('condensate normalized sign multiplications',len(sol),'example',dict(zip(pairs,sol[0])))
def cls(x):
 if all(t%2==0 for t in x):return 2*(sum(x)//2%2)
 if all(t%2==1 for t in x):return 1+2*(sum((t-1)//2 for t in x)%2)
 return None
counts=Counter()
for x in product(range(-3,4),repeat=5):
 a=cls(x)
 if a is None:continue
 for q in range(-6,7):
  if (q-a)%4:continue
  label=(q+3*a)%12;norm=F(sum(t*t for t in x),4)+F(q*q,12)
  if (label==0 and norm==2) or (label in [4,8] and norm==F(4,3)):counts[label,a,q]+=1
print('root and weight branch counts',counts)
assert sum(v for (l,a,q),v in counts.items() if l==0)==72
assert { (a,q):v for (l,a,q),v in counts.items() if l==4}=={(0,4):1,(1,1):16,(2,-2):10}
assert sum(v for (l,a,q),v in counts.items() if l==8)==27
assert F(4*12,4**2)==3
print('E6 determinant 3, 72 roots, 27 and conjugate shortest weights')
