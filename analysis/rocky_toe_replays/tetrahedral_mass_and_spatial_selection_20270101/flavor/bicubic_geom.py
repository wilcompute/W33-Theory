"""Algebraic-closure certificate for actual parallel support16960, p7 seed1.
Input is the frozen exact D.build output, not a newly sampled system."""
import itertools,json,sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from sympy import symbols,Poly,resultant
data=json.loads(Path(__file__).with_name('bicubic_geom_source.json').read_text())
p=data['prime'];W=(0,1,2,0,1,2)
dec=lambda v:{tuple(m):c%p for m,c in v if c%p}
f,g,polys=[[dec(x)for x in data[k]]for k in ('f','g','p')]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def pw(f,i):
 return {tuple(x-(k==i)for k,x in enumerate(m)):c*m[i]%p for m,c in f.items()if m[i] and c*m[i]%p}
def mix(f,g,a=1,b=1):
 d={}
 for x,z in [(f,a),(g,b)]:
  for m,c in x.items():d[m]=(d.get(m,0)+z*c)%p
 return {m:c for m,c in d.items()if c}
def mul(f,g):
 d={}
 for m,a in f.items():
  for n,b in g.items():k=add(m,n);d[k]=(d.get(k,0)+a*b)%p
 return {m:c for m,c in d.items()if c}
fg={}
for a,b in zip(f,g):fg=mix(fg,mul(a,b))
assert not fg
assert all(g[i]=={tuple(int(j==i)for j in range(6)):1}for i in range(6))
wt=lambda m:sum(x*y for x,y in zip(m,W))%3
@lru_cache(None)
def mons(d,n=6):
 if n==1:return [(d,)]
 return [(i,)+m for i in range(d+1)for m in mons(d-i,n-1)]
def inverse(A):
 n=len(A);A=np.hstack([A.copy()%p,np.eye(n,dtype=np.int64)])
 for i in range(n):
  j=i+np.flatnonzero(A[i:,i])[0];A[[i,j]]=A[[j,i]]; A[i]=A[i]*pow(int(A[i,i]),-1,p)%p
  h=A[:,i].copy();h[i]=0;A=(A-np.outer(h,A[i]))%p
 return A[:,n:]
def rank(A,step=64):
 # Exact-integer float64 block elimination: input entries 0..6; dot products
 # at most 64*6^2, well below 2^53, modulo immediately after each panel.
 A=A.astype(np.float64)%p;r=0
 while A.shape[1] and len(A):
  w=min(step,A.shape[1]);Y=A[:,:w].copy();free=np.ones(len(A),bool);order=[];cols=[]
  for j in range(w):
   h=np.flatnonzero((Y[:,j]!=0)&free)
   if not len(h):continue
   k=h[0];h=h[1:];free[k]=False;Y[k]=Y[k]*pow(int(Y[k,j]),-1,p)%p
   Y[h]=(Y[h]-np.outer(Y[h,j],Y[k]))%p;order.append(k);cols.append(j)
  r+=len(order)
  if order:
   R=inverse(A[np.ix_(order,cols)].astype(np.int64)).astype(float)@A[order]%p;B=A[free];L=B[:,cols];A=(B[:,w:]-L@R[:,w:])%p
  else:A=A[:,w:]
  A=A[A.any(1)]
 return r
def macaulay(polys,d,tc):
 M=[m for m in mons(d) if wt(m)==tc];ix={m:i for i,m in enumerate(M)};rows=[]
 for f in polys:
  if not f:continue
  deg=sum(next(iter(f)));chs={wt(m)for m in f};assert len(chs)==1;c0=next(iter(chs))
  for m in mons(d-deg):
   if (wt(m)+c0)%3 != tc:continue
   a=np.zeros(len(M),np.int8)
   for n,c in f.items():a[ix[add(m,n)]]=c
   rows.append(a)
 A=np.array(rows);r=rank(A);assert r==len(M)
 return [*A.shape,r]
x,y=symbols('x y');rr=[]
for i,j in [(0,3),(1,4),(2,5)]:
 binary=[sum(c*x**m[i]*y**m[j] for m,c in P.items()if all(not m[k]for k in range(6)if k not in (i,j)))for P in polys]
 v=int(resultant(binary[0].subs(y,1),binary[1].subs(y,1),x)%p)
 inf=all(z.subs({x:1,y:0})%p==0 for z in binary);assert v and not inf
 rr.append(dict(eigenspace=[i,j],affine_resultant=v,common_infinity=inf))
minors=[mix(mul(pw(polys[0],i),pw(polys[1],j)),mul(pw(polys[0],j),pw(polys[1],i)),1,-1)for i,j in itertools.combinations(range(6),2)]
out=dict(source_commit=data['commit'],prime=p,seed=data['seed'],support=data['support'],free=rr,untorn_degree=5,untorn=[macaulay(f+polys,5,c)for c in range(3)],smooth_degree=10,smooth=[macaulay(minors+polys,10,c)for c in range(3)],composition_zero=True,input_injective=True)
print(json.dumps(out,indent=2))
