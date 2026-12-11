#!/usr/bin/env python3
"""Exact equivariant classical Kahler-sector Yukawa tensor of Tian-Yau cover.
27 Fermat cubic surface lines; no normalized B-model (27)^3 Yukawas or
vectorlike mass computation. All arithmetic in Q or Z[zeta3].
"""
import itertools as it
import sympy as s
from collections import Counter
parts=[(0,1,2,3),(0,2,1,3),(0,3,1,2)]
lines=[(p,a,b) for p in range(3) for a,b in it.product(range(3),repeat=2)]
idx={l:i for i,l in enumerate(lines)}
def relations(l):
 p,a,b=l;i,j,k,m=parts[p];return [(i,j,3+2*a),(k,m,3+2*b)]
def dim(l,m):
 adj=[[] for i in range(4)]
 for i,j,a in relations(l)+relations(m):
  adj[j].append((i,a));adj[i].append((j,-a))
 d=0;seen={}
 for i in range(4):
  if i in seen:continue
  seen[i]=0;stack=[i];good=True
  while stack:
   j=stack.pop()
   for k,a in adj[j]:
    v=(seen[j]+a)%6
    if k in seen:good &= seen[k]==v
    else:seen[k]=v;stack.append(k)
  d+=good
 return d
M=s.Matrix(27,27,lambda i,j:-1 if i==j else int(dim(lines[i],lines[j])==1))
assert M.rank()==7 and all(sum(M.row(i))==9 for i in range(27))
assert all(sum(M[i,j]==1 for j in range(27))==10 for i in range(27))
weights=[0,0,1,2]
def action(l):
 p,a,b=l;i,j,k,m=parts[p];return p,(a+weights[i]-weights[j])%3,(b+weights[k]-weights[m])%3
perm=[idx[action(l)] for l in lines]
assert all(perm[perm[perm[i]]]==i for i in range(27))
assert M.extract(perm,perm)==M
orbits=[];seen=set()
for i in range(27):
 if i in seen:continue
 o=sorted({i,perm[i],perm[perm[i]]});seen.update(o);orbits.append(o)
print('line orbit lengths',Counter(map(len,orbits)))
# Work in line class space modulo radical of intersection form.
piv=list(M.rref()[1]);B=M.extract(piv,piv);assert B.det()!=0
coords=B.inv()*M.extract(piv,range(27))
z=s.symbols('z')
def red(x):return s.rem(s.expand(x),z*z+z+1,z)
def vec_red(v):return v.applyfunc(red)
T=coords.extract(range(7),[perm[i] for i in piv]);assert T**3==s.eye(7)
# Orbit Fourier vectors; choose independent using exact reduction mod 7, z=2.
def rank7(A):
 a=[[int(x)%7 for x in row] for row in A.tolist()];r=0
 for j in range(A.cols):
  p=next((i for i in range(r,A.rows) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];a[r]=[x*pow(a[r][j],-1,7)%7 for x in a[r]]
  for i in range(A.rows):
   if i!=r:a[i]=[(x-a[i][j]*y)%7 for x,y in zip(a[i],a[r])]
  r+=1
 return r
vs=[];labels=[]
for c in range(3):
 A=s.zeros(7,0)
 for o in orbits:
  i=o[0];v=vec_red(sum((z**((-c*k)%3)*coords[:,j] for k,j in enumerate([i,perm[i],perm[perm[i]]])),s.zeros(7,1)))
  if c==0:v=v/3 if len(o)==1 else v
  test=A.row_join(v)
  # coords denominators are prime to 7; convert rational mod7.
  mod=test.subs(z,2).applyfunc(lambda q:int(s.numer(q))*pow(int(s.denom(q)),-1,7)%7)
  if rank7(mod)>A.cols:
   A=test;vs.append(v);labels.append(c)
   assert vec_red(T*v-z**c*v)==s.zeros(7,1)
 assert A.cols==[3,2,2][c]
P=s.Matrix.hstack(*vs);L=(s.ones(1,7)*P).applyfunc(red)
pair=(P.T*B*P).applyfunc(red)
assert all(pair[i,j]==0 for i,j in it.product(range(7),repeat=2) if (labels[i]+labels[j])%3)
assert all(L[i]==0 for i in range(7) if labels[i])
print('character basis labels',labels,'intersection pair matrix',pair,'anticanonical degree',L)
# X is anticanonical section of Sx x Sy. Cubic = intersection on one
# surface times anticanonical degree on other, with symmetrization.
def yuk(i,j,k):
 a=[v%7 for v in (i,j,k) if v<7];b=[v%7 for v in (i,j,k) if v>=7]
 if len(a)==2:return red(pair[a[0],a[1]]*L[b[0]])
 if len(b)==2:return red(pair[b[0],b[1]]*L[a[0]])
 return s.Integer(0)
c=Counter()
for i,j,k in it.product(range(14),repeat=3):
 val=yuk(i,j,k);key=tuple(sorted([labels[v%7] for v in (i,j,k)]))
 if val:
  assert sum(key)%3==0;c[key]+=1
print('nonzero ordered cubic entries by characters',c)
iv=[0,1,2,7,8,9]
# Quotient integral is cover/3 on invariant classes; basis is rational
# descent basis, not asserted integral primitive lattice.
Y=[s.Matrix(6,6,lambda i,j:yuk(iv[i],iv[j],k)/3) for k in iv]
print('quotient six invariant cubic slices',Y)
print('individual slice ranks',[m.rank() for m in Y])
generic=sum((m*(i+1) for i,m in enumerate(Y)),s.zeros(6));assert generic.rank()==6
print('generic invariant multiplication rank',generic.rank(),'determinant',generic.det())
print('PASS classical anti-family cubic; physical kinetic metrics, instantons, complex structure Yukawas and singlet masses not evaluated')
