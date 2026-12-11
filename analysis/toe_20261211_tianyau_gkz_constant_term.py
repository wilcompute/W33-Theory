"""Deterministic GKZ/constant-term germ for a Tian-Yau CICY subfamily.
Not a full period basis or normalized WP metric at the Fermat point."""
import itertools as it, math
import numpy as np
import sympy as sp
from fractions import Fraction as F
from collections import defaultdict
# dehomogenize x3=y3=1. Dominant monomials x0x1x2,y0y1y2,1.
# P_x=x0x1x2-a sum x_i³, P_y=y0y1y2-b sum y_i³,
# P_xy=1-c sum w_i x_i y_i. w=(1,2,3), relabel y for diagonal M.
w=(1,2,3)
E=np.zeros((6,11),int)
for i in range(4):
 E[:3,i]=-1;E[3:,4+i]=-1
 if i<3:E[i,i]+=3;E[3+i,4+i]+=3
for i in range(3):E[i,8+i]=E[3+i,8+i]=1
def multi(a):
 n=sum(a);return math.factorial(n)//math.prod(math.factorial(i) for i in a)
def terms(N):
 for l in range(0,N+1,3):
  for l0 in range(l+1):
   for l1 in range(l-l0+1):
    z=(l0,l1,l-l0-l1)
    if len(set(t%3 for t in z))!=1:continue
    for n in range(max(z),N-l+1):
     if (n-z[0])%3:continue
     for m in range(max(z),N-l-n+1,3):
      if (m-z[0])%3:continue
      a=tuple((n-t)//3 for t in z)+(l//3,)
      b=tuple((m-t)//3 for t in z)+(l//3,)
      if sum(a)!=n or sum(b)!=m:continue
      k=a+b+z;assert not np.any(E@k)
      yield k,multi(a)*multi(b)*multi(z)
# independent small total degree direct Laurent convolution.
def convolve(A,B):
 D=defaultdict(int)
 for a,x in A.items():
  for b,y in B.items():D[tuple(i+j for i,j in zip(a,b))]+=x*y
 return D
N=24;T=dict(terms(N));c=defaultdict(int);cube=defaultdict(int)
for k,v in T.items():
 d=(sum(k[:4]),sum(k[4:8]),sum(k[8:]));v*=math.prod(w[i]**k[8+i] for i in range(3))
 c[sum(k)]+=v;cube[d]+=v
z=(0,)*6;series=[{z:1}]
for ids in [range(4),range(4,8),range(8,11)]:
 B={tuple(E[:,i]):(w[i-8] if i>=8 else 1) for i in ids};A={z:1};D={z:1}
 for _ in range(4):
  A=convolve(A,B)
  for k,v in A.items():D[k]=D.get(k,0)+v
 series.append(D)
# use separate total-degree-truncated dictionaries for independent CT.
D={(z,0):1}
for ids in [range(4),range(4,8),range(8,11)]:
 B={tuple(E[:,i]):(w[i-8] if i>=8 else 1) for i in ids};A={z:1};Q={(z,0):1}
 for n in range(1,7):
  A=convolve(A,B)
  for k,v in A.items():Q[k,n]=v
 out=defaultdict(int)
 for (x,i),v in D.items():
  for (y,j),u in Q.items():
   if i+j<=6:out[tuple(a+b for a,b in zip(x,y)),i+j]+=v*u
 D=out
assert all(D.get((z,n),0)==c[n] for n in range(7))
# Cayley exponent matrix includes leading monomials and row for each polynomial.
A=np.zeros((9,14),int);A[:6,3:]=E
for i,ids in enumerate([range(3,7),range(7,11),range(11,14)]):
 A[6+i,i]=1;A[6+i,list(ids)]=1
K=sp.Matrix(A).nullspace();print('Cayley rank',sp.Matrix(A).rank(),'relation rank',len(K))
# Each relation gives box operator on general polynomial coefficients.
# Verify both sides have matching differentiated Laurent integrands:
# same torus exponents and same total derivative orders per denominator.
for v in K:
 v=np.array(v*sp.ilcm(*[x.q for x in v]),dtype=int).ravel()
 plus=np.maximum(v,0);minus=np.maximum(-v,0)
 assert np.array_equal(A@plus,A@minus)
 print('integer relation',v.tolist())
# c=0 subfamily factors two elliptic Hesse periods F(a³)F(b³).
for n in range(9):
 assert cube[3*n,0,0]==math.factorial(3*n)//math.factorial(n)**3
# recurrence theta² F = 3z(3theta+1)(3theta+2)F (z=a³)
for n in range(1,9):assert n*n*cube[3*n,0,0]==3*(3*n-2)*(3*n-1)*cube[3*(n-1),0,0]
print('univariate diagonal coefficients through24',[(n,c[n]) for n in range(N+1) if c[n]])
# rigorous tail bound: each group total abs <=4t,4t,6t, so total degree n
# bounded by binom(n+2,2)(6t)^n. Sum tail exactly via geometric moments.
for t in [F(1,100),F(1,20),F(1,10)]:
 r=6*t;M=N+1
 tail=r**M/2*((M+1)*(M+2)/(1-r)+(2*M+3)*r/(1-r)**2+r*(1+r)/(1-r)**3)
 val=sum(c[n]*t**n for n in range(N+1))
 print('t',float(t),'CT period',float(val),'rigorous tail',float(tail))
print('PASS deterministic local GKZ germ and coefficient checks; analytic continuation, cycle basis and Hodge pairing unresolved')
