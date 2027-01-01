"""Compute hidden wedge-square hypercohomology differential on lifted bicubic.
Koszul on P5, sparse Laurent Cech contraction; initial and terminal ranks mod 7.
No numerical rank approximations."""
import itertools,json,time,sys
from collections import defaultdict,Counter
from pathlib import Path
from functools import lru_cache
import numpy as np
P=7; ALT="--alternate" in sys.argv; W=(0,1,2,0,1,2);k=4;n=12
D=json.loads(Path(__file__).with_name('finite_source.json').read_text())
polys=[{tuple(m):v%P for m,v in f}for f in D['p']]
z=[{tuple(int(i==j)for i in range(6)):1}for j in range(6)]
zero=(0,)*6
def add(m,n):return tuple(a+b for a,b in zip(m,n))
def wt(m):return sum(a*b for a,b in zip(m,W))%3
@lru_cache(None)
def mons(d,n=6):
 if d<0:return []
 if n==1:return [(d,)]
 return [(i,)+m for i in range(d+1)for m in mons(d-i,n-1)]
row=[(i+2)%3 for i in range(k)];col=[(j+2)%3 for j in range(6)]*2;al=[-x for x in row]
f=[[{}for i in range(n)]for a in range(k)]
for a in range(k):
 for d in range(3):f[a][a+d]=z[d];f[a][6+a+d]=z[3+d]
g=[[{}for a in range(k)]for i in range(n)]
for i in range(n):
 j=11-i
 for a in range(k):g[i][a]={m:v*(1 if i<6 else -1)%P for m,v in f[a][j].items()}
A2=list(itertools.combinations_with_replacement(range(k),2))
AB=list(itertools.product(range(k),range(n)))
BB=list(itertools.combinations(range(n),2))
AC=list(itertools.product(range(k),range(k)))
BC=list(itertools.product(range(n),range(k)))
C2=list(itertools.combinations_with_replacement(range(k),2))
def monomial_label(r,i):
 if r==-2:
  a,b=i;return -2,al[a]+al[b]
 if r==-1:
  a,b=i;return -1,al[a]+col[b]
 if r==0:
  tag,a,b=i;return 0,(col[a]+col[b] if tag=='BB'else al[a]+row[b])
 if r==1:
  a,b=i;return 1,col[a]+row[b]
 a,b=i;return 2,row[a]+row[b]
def labels(r):
 return {-2:A2,-1:AB,0:[('BB',a,b)for a,b in BB]+[('AC',a,b)for a,b in AC],1:BC,2:C2}[r]
@lru_cache(None)
def ediff(r,label):
 o=[]
 if r==-2:
  a,b=label
  for u,v in [(a,b),(b,a)]:
   for i in range(n):
    if g[i][v]:o.append(((u,i),g[i][v],1))
 elif r==-1:
  a,b=label
  for i in range(n):
   if i!=b and g[i][a]:o.append((('BB',min(i,b),max(i,b)),g[i][a],1 if i<b else -1))
  for c in range(k):
   if f[c][b]:o.append((('AC',a,c),f[c][b],1))
 elif r==0:
  tag,a,b=label
  if tag=='BB':
   for c in range(k):
    if f[c][a]:o.append(((b,c),f[c][a],1))
    if f[c][b]:o.append(((a,c),f[c][b],-1))
  else:
   for i in range(n):
    if g[i][a]:o.append(((i,b),g[i][a],1))
 elif r==1:
  b,c=label
  for a in range(k):
   if f[a][b]:o.append(((min(a,c),max(a,c)),f[a][b],1))
 return o
def modnull(A):
 A=np.array(A,np.int64)%P; r=0;piv=[]
 for j in range(A.shape[1]):
  h=np.flatnonzero(A[r:,j])
  if not len(h):continue
  i=r+h[0];A[[i,r]]=A[[r,i]];A[r]=A[r]*pow(int(A[r,j]),-1,P)%P
  v=A[:,j].copy();v[r]=0;A=(A-np.outer(v,A[r]))%P;piv.append(j);r+=1
  if r==len(A):break
 out=[]
 for j in set(range(A.shape[1]))-set(piv):
  v=np.zeros(A.shape[1],np.int64);v[j]=1;v[piv]=-A[:r,j]%P;out.append(v)
 return out,r
# K multiplet label: k=-2 means both exterior cubics, -1 indexed 0/1, 0 trivial.
# Cech monomial cochain key (r,label,k,klabel,exponents, subset bitmask).
@lru_cache(None)
def edges(r,label,k,kl):
 R=[(r+1,l,k,kl,m,v*sg%P)for l,poly,sg in ediff(r,label)for m,v in poly.items()]
 if k==-2:
  for j,poly,sg in [(0,polys[1],-1),(1,polys[0],1)]:
   R.extend((r,label,-1,j,m,v*sg*(-1 if r%2 else 1)%P)for m,v in poly.items())
 elif k==-1:
  R.extend((r,label,0,0,m,v*(-1 if r%2 else 1)%P)for m,v in polys[kl].items())
 return R
@lru_cache(None)
def negmask(m):return sum(1<<i for i,a in enumerate(m)if a<0)
def dh(vec,h=True):
 out=defaultdict(int)
 for (r,label,k,kl,ex,I),a in vec.items():
  for rr,ll,kk,jj,m,b in edges(r,label,k,kl):
   e=add(ex,m);N=negmask(e)
   if h:
    if N==63:continue
    t=1<<(((~N)&63).bit_length()-1) if ALT else ((~N)&63)&-((~N)&63)
    if not (I&t):continue
    # Cech contraction removes selected nonnegative variable.
    J=I^t;sg=(-1)**((I&(t-1)).bit_count())
    if not J:continue
   else:
    if N or I!=(32 if ALT else 1):continue
    J=I;sg=1
   key=(rr,ll,kk,jj,e,J)
   out[key]=(out[key]+a*b*sg)%P
 return {k:v for k,v in out.items()if v}
def initial(ch):
 # H5 of E^-2(-6) and E^-1(-6), represented by all-negative monomials.
 bs=[]
 for r in [-2,-1]:
  B=[]
  for l in labels(r):
   d,w=monomial_label(r,l)
   for m in mons(-d):
    ex=tuple(-1-a for a in m)
    if (wt(ex)+w)%3==ch:B.append((r,l,-2,0,ex,63))
  bs.append(B)
 src,tgt=bs;ix={v:i for i,v in enumerate(tgt)};A=np.zeros((len(tgt),len(src)),np.int64)
 for j,(r,l,k,kl,ex,I)in enumerate(src):
  for rr,ll,kk,jj,m,v in edges(r,l,k,kl):
   e=add(ex,m)
   if rr==-1 and kk==-2 and negmask(e)==63:
    A[ix[rr,ll,kk,jj,e,63],j]=(A[ix[rr,ll,kk,jj,e,63],j]+v)%P
 basis,rank=modnull(A);return [dict((a,int(b))for a,b in zip(src,v)if b)for v in basis],A.shape,rank
def final(ch,vs):
 L=[(2,l,0,0,m,1)for l in labels(2)for m in mons(2)if (wt(m)+monomial_label(2,l)[1])%3==ch];I={v:i for i,v in enumerate(L)}
 rows=[]
 for l in labels(1):
  for m in mons(1):
   if (wt(m)+monomial_label(1,l)[1])%3!=ch:continue
   a=np.zeros(len(L),np.int64)
   for rr,ll,kk,jj,n,v in edges(1,l,0,0):
    a[I[rr,ll,kk,jj,add(m,n),1]]+=v
   rows.append(a%P)
 B=np.array(rows,np.int64);_,r=modnull(B);R=[]
 for v in vs:
  a=np.zeros(len(L),np.int64)
  for key,z in v.items():a[I[(*key[:-1],1)]]=z
  R.append(a)
 _,rr=modnull(np.vstack([B,*R]));return dict(target_dimension=len(L)-r,differential_rank=rr-r)
def verify_d2():
 count=0
 for r in range(-2,3):
  for l in labels(r):
   for k,kl in [(-2,0),(-1,0),(-1,1),(0,0)]:
    d=defaultdict(int)
    for rr,ll,kk,jj,m,v in edges(r,l,k,kl):
     for r2,l2,k2,j2,n,w in edges(rr,ll,kk,jj):key=(r2,l2,k2,j2,add(m,n));d[key]=(d[key]+v*w)%P
    assert not any(d.values());count+=1
 return count
ncheck=verify_d2()
out=[]
for ch in range(3):
 starts,Ash,ar=initial(ch);print('start',ch,len(starts),Ash,ar,flush=True,file=__import__('sys').stderr)
 vs=[];sizes=[]
 for v in starts:
  ss=[]
  for i in range(5):
   v=dh(v);ss.append(len(v))
  v=dh(v,False);ss.append(len(v));sizes.append(ss);vs.append(v)
  print(ch,ss,flush=True,file=__import__('sys').stderr)
 out.append(dict(char=ch,source_dimension=len(starts),source_matrix=list(Ash),source_rank=ar,history_sizes=sizes,**final(ch,vs)))
print(json.dumps(dict(chain_d2_checks=ncheck,alternate=ALT,rows=out),indent=2))
