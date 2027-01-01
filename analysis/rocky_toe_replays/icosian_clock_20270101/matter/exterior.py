"""Exterior monad complexes, finite-field exact cohomology and stable-height test."""
import json,itertools as it,collections as co,math,sympy as s
from functools import lru_cache
from pathlib import Path
from fractions import Fraction
Z=s.symbols('z0:5')
raw=json.load(open(Path(__file__).with_name('height.json')))
BD=raw['BD'];BC=raw['BC'];CC=raw['CC'];g=list(map(s.sympify,raw['g']));F=s.Matrix(raw['f']).applyfunc(s.sympify)
FP=[[[(m,v)for m,v in s.Poly(F[i,j],*Z).terms()if v]for j in range(9)]for i in range(3)]
GP=[[(m,v)for m,v in s.Poly(q,*Z).terms()if v]for q in g]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(i,n):return tuple(int(i==j)for j in range(n))
def w(m):return sum(i*a for i,a in enumerate(m))%5
@lru_cache(None)
def mons(d,n=5):
 if d<0:return ()
 if n==1:return ((d,),)
 return tuple((i,)+m for i in range(d+1)for m in mons(d-i,n-1))
@lru_cache(None)
def red(m):
 if m[4]<5:return {m:1}
 v=list(m);v[4]-=5;r=co.Counter()
 for j in range(4):r.subtract(red(add(v,tuple(5*int(i==j)for i in range(5)))))
 return {k:x for k,x in r.items()if x}
def cv(c):return sum(i*x for i,x in zip(CC,c))
def summands(k,p):
 return [(a,J,c)for a in range(k+1)for z in (p+a,) if z>=0 and k-a-z>=0 for J in it.combinations(range(9),k-a-z)for c in mons(z,3)]
def degch(x):
 a,J,c=x;return -a+sum(BD[j]for j in J)+2*sum(c),sum(BC[j]for j in J)+cv(c)
def basis(k,p,t,dual=False):
 if dual:p=-p
 out=[]
 for x in summands(k,p):
  d,h=degch(x)
  if dual:d,h=-d,-h
  out.extend((x,m)for m in mons(d)if m[4]<5 and (h-w(m))%5==t)
 return out
def dterms(x):
 a,J,c=x
 if a:
  for j in range(9):
   if j in J:continue
   K=tuple(sorted((j,)+J));sg=(-1)**sum(i<j for i in J)*a
   yield (a-1,K,c),[(m,v*sg)for m,v in GP[j]]
 for ell,j in enumerate(J):
  K=J[:ell]+J[ell+1:]
  for i in range(3):
   yield (a,K,add(c,unit(i,3))),[(m,v*(-1)**ell)for m,v in FP[i][j]]
def dcols(k,p,t,dual=False):
 B=basis(k,p,t,dual);C=basis(k,p+1,t,dual);I={v:i for i,v in enumerate(C)}
 if dual:
  dd=co.defaultdict(list)
  for x in summands(k,-p-1):
   for y,r in dterms(x):dd[y].append((x,r))
 cols=[]
 for x,m in B:
  out=co.Counter()
  for y,r in (dd[x] if dual else dterms(x)):
   for n,v in r:
    for q,z in red(add(m,n)).items():out[I[y,q]]+=z*v
  cols.append({i:v for i,v in out.items()if v})
 return B,C,cols
def mod(v,p):
 a,b=s.fraction(v);return int(a)%p*pow(int(b),-1,p)%p
def rank(cols,p):
 cols=[{i:mod(v,p)for i,v in r.items()if mod(v,p)}for r in cols]
 count=co.Counter(i for r in cols for i in r);piv={}
 for r in sorted(cols,key=len):
  while True:
   j=next((i for i in r if i in piv),None)
   if j is None:break
   a=r.pop(j)
   for i,b in piv[j].items():
    if (q:=(r.get(i,0)-a*b)%p):r[i]=q
    elif i in r:del r[i]
  if r:
   j=min(r,key=lambda i:count[i]);a=pow(r.pop(j),-1,p);piv[j]={i:b*a%p for i,b in r.items()}
 return len(piv)
def gen(k,t,dual=False,p=101):
 data={};ms={}
 for d in range(-k,k+1):
  B,C,M=dcols(k,d,t,dual);ms[d]=M
  data[d]=[len(B),rank(M,p)]
 for d in range(-k,k-1):
  for col in ms[d]:
   r=co.Counter()
   for i,v in col.items():
    for j,x in ms[d+1][i].items():r[j]+=v*x
   assert not any(r.values())
 for i,(dim,r)in list(data.items()):data[i].append(dim-r-data.get(i-1,[0,0])[1]);assert data[i][-1]>=0
 return data
if __name__=='__main__':
 res={}
 for k,dual,t in it.product((1,2),(False,True),range(5)):
  a=gen(k,t,dual,101);b=gen(k,t,dual,103);assert a==b;res[str((k,dual,t))]=a
  print(k,dual,t,{p:x[-1]for p,x in a.items()},flush=True)
 # q=3 from dual q0, E2 H^-2 vanishes for k2 by surjectivity. H1,H2 stable at E2.
 h={}
 for k in (1,2):
  for dual in (False,True):
   dat=[]
   for t in range(5):
    a=res[str((k,dual,t))];b=res[str((k,not dual,(-t)%5))]
    assert a[0][-1]==0
    if k==2:assert not (b[2][-1] and a[2][-1]), (k,dual,t,b)
    dat.append([a[1][-1]+b.get(2,[0,0,0])[-1],a.get(2,[0,0,0])[-1]+b[1][-1]])
   h[str((k,dual))]=dat
 print("coh H1,H2", h,flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(dict(data=res,h=h),indent=2)+"\n")
