"""Coxeter-cocycle Fourier rank census for simply laced ADE roots.
Exact cyclotomic field ranks via integer regular representation."""
from itertools import product
from collections import deque
import numpy as np
import sympy as sp
import json
def run_one(fam,n):
 if fam=='A':edges=[(i,i+1) for i in range(n-1)]
 elif fam=='D':edges=[(i,i+1) for i in range(n-2)]+[(n-3,n-1)]
 else:edges=[(i,i+1) for i in range(n-2)]+[(2,n-1)]
 G=2*np.eye(n,dtype=int)
 for i,j in edges:G[i,j]=G[j,i]=-1
 L=np.tril(G,-1)+np.eye(n,dtype=int)
 S=set(tuple(v) for v in np.eye(n,dtype=int));Q=deque(S)
 while Q:
  v=np.array(Q.popleft());w=G@v
  for i in range(n):
   z=v.copy();z[i]-=w[i];t=tuple(z)
   if t not in S:S.add(t);Q.append(t)
 R=np.array(sorted(S));A=(R@G@R.T==1).astype(int);B=A*(1-2*((R@L@R.T)%2));assert np.array_equal(B,-B.T)
 W=-np.array(sp.Matrix(L).inv(),int)@L.T;assert np.array_equal(W.T@L@W,L)
 ix={tuple(v):i for i,v in enumerate(R)};f=np.array([ix[tuple(W@v)] for v in R]);assert np.array_equal(B[np.ix_(f,f)],B)
 rem=set(range(len(R)));orbs=[]
 while rem:
  a=min(rem);o=[a];b=f[a]
  while b!=a:o.append(b);b=f[b]
  rem-=set(o);orbs.append(o)
 h=len(R)//n;assert len(orbs)==n and all(len(o)==h for o in orbs)
 T=np.array([[B[o[0],q] for q in orbs] for o in orbs])
 x=sp.symbols('x');rows=[];total=0
 for d in sp.divisors(h):
  poly=sp.Poly(sp.cyclotomic_poly(d,x),x);k=poly.degree()
  Z=np.zeros((k,k),dtype=np.int64)
  for i in range(k-1):Z[i+1,i]=1
  Z[:,-1]=[-int(poly.nth(i)) for i in range(k)]
  P=[np.eye(k,dtype=np.int64)]
  for i in range(1,h):P.append(P[-1]@Z)
  assert np.array_equal(P[-1]@Z,P[0])
  M=np.einsum('ijk,kab->iajb',T,np.array(P)).reshape(n*k,n*k)
  rank=sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(M)).rank()
  assert rank%k==0
  null=n-rank//k;total+=k*null
  rows.append(dict(order=int(d),cyclotomic_degree=k,rank=rank//k,nullity=null))
 assert rows[0]['nullity']==n
 return dict(type=fam+str(n),roots=len(R),coxeter_number=h,nullity=total,sectors=rows)
def run():
 rows=[run_one(f,n) for f,ns in [('A',range(2,13)),('D',range(4,13)),('E',range(6,9))] for n in ns]
 assert [r['nullity'] for r in rows[-3:]]==[8,8,8]
 assert all(r['nullity']==int(r['type'][1:])+(int(r['type'][1:])%2) for r in rows if r['type'][0]=='A')
 return dict(rows=rows,scope='exact finite ADE census for chosen ordered simple basis; no universal D_n formula proved')
if __name__=='__main__':print(json.dumps(run(),indent=2))
