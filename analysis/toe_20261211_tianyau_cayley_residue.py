#!/usr/bin/env python3
"""Cayley Jacobian graded ring for explicit Tian-Yau (Fermat, monomial bilinear).
Exact sparse rational elimination in invariant sector; mod-prime cross checks.
Classical holomorphic cubic up to common residue normalization; not physical
Yukawas. The Jacobian quotient is used for polynomial deformation products.
"""
from itertools import product,combinations_with_replacement
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
import json
zero=(0,)*11
weights=(0,0,1,2,0,0,1,2,0,0,0)
degrees=[(0,1,0)]*4+[(0,0,1)]*4+[(1,-3,0),(1,0,-3),(1,-1,-1)]
def mon(**kw):
 a=list(zero)
 for k,v in kw.items():a[int(k[1:])]=v
 return tuple(a)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def char(a):return sum(x*y for x,y in zip(a,weights))%3
def grade(a):return tuple(sum(a[i]*degrees[i][j] for i in range(11)) for j in range(3))
@lru_cache(None)
def comp(n,k):
 if n<0:return ()
 if k==1:return ((n,),)
 return tuple((i,)+x for i in range(n+1) for x in comp(n-i,k-1))
@lru_cache(None)
def mons(n,a,b,c):
 return tuple(x+y+p for p in comp(n,3) for x in comp(a+3*p[0]+p[2],4)
 for y in comp(b+3*p[1]+p[2],4) if char(x+y+p)==c)
W={}
for i in range(4):
 W[mon(**{'v'+str(i):3,'v8':1})]=1
 W[mon(**{'v'+str(4+i):3,'v9':1})]=1
for i,j,w in [(0,0,1),(1,1,2),(2,3,3),(3,2,4)]:
 W[mon(**{'v'+str(i):1,'v'+str(4+j):1,'v10':1})]=w
der=[]
for i in range(11):
 d={}
 for m,v in W.items():
  if m[i]:
   a=list(m);a[i]-=1;d[tuple(a)]=v*m[i]
 der.append(d)
def ring(n,c,prime=None):
 basis=mons(n,0,0,c);idx={m:i for i,m in enumerate(basis)};piv={}
 def conv(x):return x%prime if prime else F(x)
 for i,d in enumerate(der):
  if not d:continue
  a,b,e=degrees[i]
  for t in mons(n-1+a,b,e,(c+weights[i])%3):
   row={idx[add(m,t)]:conv(v) for m,v in d.items()}
   while row:
    k=min(row);v=row[k]
    if k not in piv:
     inv=pow(int(v),-1,prime) if prime else 1/v
     piv[k]={j:conv(w*inv) for j,w in row.items()};break
    for j,w in piv[k].items():
     z=conv(row.get(j,0)-v*w)
     if z:row[j]=z
     elif j in row:del row[j]
 free=[j for j in range(len(basis)) if j not in piv]
 print('grade',n,'char',c,'prime',prime,'monomials',len(basis),'quotient',len(free),flush=True)
 return basis,idx,piv,free
B=[]
for c in range(3):
 b,_,_,f=ring(1,c);B.append([b[j] for j in f])
assert list(map(len,B))==[9,7,7]
# Exact invariant degree 3; use reverse substitution for residue functional.
b,idx,piv,free=ring(3,0)
assert len(free)==1
v=[F(0)]*len(b);v[free[0]]=F(1)
for i in sorted(piv,reverse=True):v[i]=-sum(a*v[j] for j,a in piv[i].items() if j!=i)
assert all(sum(a*v[j] for j,a in row.items())==0 for row in piv.values())
C={}
for i,j,k in combinations_with_replacement(range(9),3):
 t=add(add(B[0][i],B[0][j]),B[0][k]);z=v[idx[t]]
 if z:C[i,j,k]=z
print('invariant basis',B[0],flush=True)
print('residue normalizer',b[free[0]],'nonzero symmetric triples',len(C),'of 165',flush=True)
print('exact coefficients',[(k,str(a)) for k,a in C.items()],flush=True)
# All character-admissible family blocks, ordered tensor counts.
cnt=Counter()
for a,b0,c in product(range(3),repeat=3):
 if (a+b0+c)%3:continue
 for x,y,z in product(B[a],B[b0],B[c]):
  if v[idx[add(add(x,y),z)]]:cnt[a,b0,c]+=1
print('ordered nonzero counts',cnt,flush=True)
# Independent modular check on rank and residue coefficients.
for p in [1009,1013]:
 bb,ii,pp,ff=ring(3,0,p);assert bb==b and ff==free
 vv=[0]*len(bb);vv[ff[0]]=1
 for i in sorted(pp,reverse=True):vv[i]=-sum(a*vv[j] for j,a in pp[i].items() if j!=i)%p
 assert all((x.numerator*pow(x.denominator,-1,p)-y)%p==0 for x,y in zip(v,vv))
print('PASS exact polynomial cubic with two modular replays; residue normalization arbitrary')
