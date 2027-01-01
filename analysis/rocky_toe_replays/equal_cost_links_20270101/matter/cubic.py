"""Actual three-term monad cubic via determinant Koszul complex, GF(p) exact reductions."""
import itertools as it, math, collections, json, time, numpy as np, sympy as s
from pathlib import Path
Z=s.symbols("z0:5");z0,z1,z2,z3,z4=Z
# Re-use explicit maps only, without re-running certificates.
exec(Path(__file__).with_name("extra.py").read_text().split("assert all(s.expand")[0])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(i,n):return tuple(int(i==j) for j in range(n))
def cv(c):return sum(i*x for i,x in zip(CC,c))
def reduce(m):
 if m[4]<5:return {m:1}
 v=list(m);v[4]-=5
 r=collections.Counter()
 for j in range(4):r.subtract(reduce(add(v,tuple(5*int(i==j)for i in range(5)))))
 return r
from functools import lru_cache
mons=lru_cache(None)(lambda d,n=5:tuple(_mons(d,n)))
def _mons(d,n):
 if n==1:yield (d,);return
 for i in range(d+1):
  for m in mons(d-i,n-1):yield (i,)+m
FP=[[[(m,b)for m,b in s.Poly(F[i,j],*Z).terms()if b]for j in range(7)]for i in range(3)]
GP=[list(s.Poly(q,*Z).terms())for q in g]
def classify(seq,sw,d):return [(m)for m in mons(d)if m[4]<5 and (sw-w(m))%5==seq]
def getbasis(k,t):
 a=4-k; out=[]
 for J in it.combinations(range(7),a):
  for c in mons(k,3):
   d=sum(BD[j]for j in J)+2*k+1
   out.extend((J,c,m) for m in classify(t,sum(BC[j]for j in J)+cv(c),d))
 return out
def dcol(item,idx):
 J,c,m=item;out=collections.Counter()
 for ell,j in enumerate(J):
  K=J[:ell]+J[ell+1:]
  for i in range(3):
   v=add(c,unit(i,3))
   for n,b in FP[i][j]:
    for r,a in reduce(add(m,n)).items():out[idx[K,v,r]]+=int(b)*a*(-1)**ell
 return {i:a for i,a in out.items()if a}
def rankmod_rows(cols,n,p,extra=[]):
 """Incremental sparse Gaussian elimination. Rows sorted by size; pivot least appearing index."""
 cols=[{i:int(v)%p for i,v in row.items()if int(v)%p}for row in cols]
 count=collections.Counter(i for row in cols for i in row)
 piv={}
 def rr(r):
  r={i:int(v)%p for i,v in r.items()if int(v)%p}
  while True:
   j=next((i for i in r if i in piv),None)
   if j is None:return r
   a=r.pop(j)
   for i,b in piv[j].items():
    if (q:=(r.get(i,0)-a*b)%p):r[i]=q
    elif i in r:del r[i]
 for r in sorted(cols,key=len):
  r=rr(r)
  if r:
   j=min(r,key=lambda i:count[i]);a=pow(r.pop(j),-1,p)
   piv[j]={i:b*a%p for i,b in r.items()}
 return len(piv), [rr(r)for r in extra]
def getreps(t):
 C=[(i,m)for i in range(3)for m in classify(t,CC[i],2)]
 B=[(j,m)for j in range(7)for m in classify(t,BC[j],BD[j])]
 J={v:i for i,v in enumerate(C)}
 M=s.zeros(len(C),len(B))
 for k,(j,m)in enumerate(B):
  for i in range(3):
   for n,x in FP[i][j]:M[J[i,add(m,n)],k]+=x
 free=sorted(set(range(len(C)))-set(M.T.rref()[1]))
 return [C[i]for i in free]
reps=[getreps(t)for t in range(5)]
if __name__=="__main__":
 print("reps",reps,flush=True)
 t=time.time();B2=getbasis(2,0);B3=getbasis(3,0);B4=getbasis(4,0);i3={v:i for i,v in enumerate(B3)};i4={v:i for i,v in enumerate(B4)}
 print("dims",len(B2),len(B3),len(B4),flush=True)
 cols=[dcol(c,i3)for c in B2]
 triples=[];prods=[]
 pool=[(t,i,r)for t in range(5)for i,r in enumerate(reps[t])]
 for a,b,c in it.combinations_with_replacement(pool,3):
  if (a[0]+b[0]+c[0])%5:continue
  triples.append([[x[0],x[1]]for x in (a,b,c)])
  ex=(0,0,0);m=(0,)*5
  for x in (a,b,c):
   i,n=x[2];ex=add(ex,unit(i,3));m=add(m,n)
  out=collections.Counter()
  for j in range(7):
   for n,v in GP[j]:
    for r,k in reduce(add(m,n)).items():out[i3[((j,),ex,r)]]+=int(v)*k
  prods.append(dict(out))
 # Closed (integer) certificate via degree 4 differential
 dc=[dcol(c,i4)for c in B3]
 def closed(row):
  res=collections.Counter()
  for i,v in row.items():
   for j,b in dc[i].items():res[j]+=v*b
  return not any(res.values())
 assert all(closed(row)for row in prods+cols)
 allout=[]
 for p in [101,103,107]:
  rank,normal=rankmod_rows(cols,len(B3),p,prods);print("rank",p,rank,"nonzero",sum(bool(x)for x in normal),"time",time.time()-t,flush=True)
  base=next((i for i,r in enumerate(normal)if r),None);assert base is not None
  key=next(iter(normal[base]));den=pow(normal[base][key],-1,p);values=[r.get(key,0)*den%p for r in normal]
  assert all(all(r.get(i,0)==values[j]*v%p for i,v in normal[base].items())and all(i in normal[base]for i in r)for j,r in enumerate(normal))
  allout.append(dict(p=p,rank=rank,base=base,values=values,normal_support=len(normal[base])))
  print("done",p,flush=True)
 Path(__file__).with_suffix(".json").write_text(json.dumps(dict(basis_dims=[len(B2),len(B3),len(B4)],reps=reps,triples=triples,modular=allout,closed_integer=True),indent=2)+"\n")
