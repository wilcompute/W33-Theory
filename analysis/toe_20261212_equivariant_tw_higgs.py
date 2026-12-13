"""Equivariant commutative Thom-Whitney Cech-Koszul model and wedge-square lifting."""
import itertools as it
from collections import defaultdict
from pathlib import Path
from math import comb
import json,numpy as np
# Use prior invariant cohomology basis and fixed polynomial.
exec(Path(__file__).with_name('toe_20261212_cyclic_tertiary_cech.py').read_text(encoding='utf-8').split('allout=[]')[0])
import sys
from fractions import Fraction
P0=None if '--exact' in sys.argv else 101
def clean(A):return {k:v for k,v in A.items() if v} if P0 is None else {k:int(v)%P0 for k,v in A.items() if v%P0}
def add(*args):
 out=defaultdict(int)
 for c,A in args:
  for k,v in A.items():out[k]+=c*v
 return clean(out)
def deg(A):return next(iter(A))[0].bit_count() if A else 0
def sign(A):return (-1)**deg(A)
def wedge_sign(m,n):return (-1)**sum((n&((1<<i)-1)).bit_count() for i in range(4) if (m>>i)&1)
sg={(m,n):wedge_sign(m,n) for m in range(16) for n in range(16) if not m&n}
def mul(A,B):
 out=defaultdict(int)
 if not A or not B:return {}
 # group by differential form mask
 aa=defaultdict(list);bb=defaultdict(list)
 for (m,z,t),v in A.items():aa[m].append((z,t,v))
 for (m,z,t),v in B.items():bb[m].append((z,t,v))
 for m,lst in aa.items():
  for n,ls in bb.items():
   if m&n:continue
   s=sg[m,n]
   for z,t,v in lst:
    for zz,tt,w in ls:
     out[m|n,tuple(z[i]+zz[i] for i in range(4)),tuple(t[i]+tt[i] for i in range(4))]+=s*v*w
 return clean(out)
def d(A):
 out=defaultdict(int)
 for (m,z,t),v in A.items():
  for i in range(4):
   if (m>>i)&1 or not t[i]:continue
   tt=list(t);tt[i]-=1
   out[m|1<<i,z,tuple(tt)]+=v*t[i]*(-1)**((m&((1<<i)-1)).bit_count())
 return clean(out)
def inv(n):return Fraction(1,n) if P0 is None else pow(n%P0,-1,P0)
def plocal(bit,z,t,k):
 a=z>=0;b=z<=k
 if not bit and a and b:return [(0,0,1 if t==0 else inv(2))]
 if bit and not a and not b:return [(1,0,inv(t+1))]
 return []
def hlocal(bit,z,t,k):
 if not bit:return []
 a=z>=0;b=z<=k;c=inv(t+1)
 out=[(0,t+1,c)]
 if not a and not b:out.append((0,1,-c))
 elif a and not b:out.append((0,0,-c))
 elif a and b:out.append((0,0,-c*inv(2)))
 return out
def applyloc(A,K,homotopy=False):
 out=defaultdict(int)
 for (m,z,t),v in A.items():
  bits=[(m>>i)&1 for i in range(4)]
  pp=[plocal(b,n,s,k) for b,n,s,k in zip(bits,z,t,K)]
  if not homotopy:
   for choices in it.product(*pp):
    out[sum(b<<i for i,(b,s,c) in enumerate(choices)),z,tuple(s for b,s,c in choices)]+=v*prod0(c for b,s,c in choices)
  else:
   for i in range(4):
    hh=hlocal(bits[i],z[i],t[i],K[i]);rest=[[(b,s,1)] for b,s in zip(bits[i+1:],t[i+1:])]
    for ch in it.product(*(pp[:i]+[hh]+rest)):
     out[sum(b<<j for j,(b,s,c) in enumerate(ch)),z,tuple(s for b,s,c in ch)]+=v*prod0(c for b,s,c in ch)*(-1)**sum(bits[:i])
 return clean(out)
def prod0(a):
 v=1
 for x in a:v*=x
 return v
def proj(A,K):return applyloc(A,K)
def hom(A,K):return applyloc(A,K,True)
def coh(K,C):
 out=defaultdict(int)
 for idx,v in np.ndenumerate(C):
  if not v:continue
  j=iter(idx);z=[];m=0
  for i,k in enumerate(K):
   a=next(j) if k!=0 else 0
   if k>=0:z.append(a)
   elif k<=-2:z.append(-a-1);m|=1<<i
   else:raise ValueError(K)
  out[m,tuple(z),(0,0,0,0)]+=int(v)
 return clean(out)
def group(A,K,swap):
 out=defaultdict(int)
 for (m,z,t),v in A.items():
  if not swap:out[m,z,t]+=v*(-1 if sum(z)%2 else 1);continue
  zz=tuple(k-n for k,n in zip(K,z))
  for s in it.product(*(range(n+1) for n in t)):
   out[m,zz,s]+=v*(-1)**(m.bit_count()+sum(s))*prod0(comb(n,r) for n,r in zip(t,s))
 return clean(out)
def invariant(A,K):return group(A,K,True)==A and group(A,K,False)==A
# Fixed polynomial, same seed as prior.
rng=np.random.default_rng(221);coeff={}
for ex in it.product((0,2),repeat=4):
 if ex not in coeff:coeff[ex]=coeff[tuple(2-n for n in ex)]=int(rng.integers(1,20))
if '--break-sign' in sys.argv:
 # Generic quotient-invariant odd-coordinate monomials, pairing complement.
 for ex in it.product(range(3),repeat=4):
  if sum(ex)%2==0 and any(n%2 for n in ex) and ex not in coeff:
   coeff[ex]=coeff[tuple(2-n for n in ex)]=int(rng.integers(-5,6))
Fpoly=coh((2,2,2,2),np.array([coeff.get(a,0) for a in it.product(range(3),repeat=4)]).reshape((3,)*4))
assert invariant(Fpoly,(2,2,2,2))
def delta(A):return add((sign(A),mul(A,Fpoly)))
def plus(*args):return tuple(add(*[(c,a[i]) for c,a in args]) for i in (0,1))
def D(A):a,b=A;return add((1,d(a)),(1,delta(b))),d(b)
def M(A,B):a,b=A;c,e=B;return mul(a,c),add((1,mul(a,e)),(sign(c),mul(b,c)))
def zero(A):return not A[0] and not A[1]
def P(A,K):
 a,b=A;L=tuple(x-2 for x in K)
 return proj(add((1,a),(-1,delta(hom(b,L)))),K),proj(b,L)
def H(A,K):
 a,b=A;L=tuple(x-2 for x in K);y=hom(b,L)
 return hom(add((1,a),(-1,delta(y))),K),y
def invpair(A,K):return invariant(A[0],K) and invariant(A[1],tuple(x-2 for x in K))
def checked_primitive(A,K):
 assert zero(D(A)) and zero(P(A,K))
 h=plus((-1,H(A,K)))
 assert zero(plus((1,D(h)),(1,A))) and invpair(h,K)
 return h
def accum(out,k,v):out[k]=plus((1,out.get(k,({},{}))),(1,v))
def productmat(A,B):
 out={}
 for (i,j),a in A.items():
  for (u,k),b in B.items():
   if i==k:accum(out,(u,j),M(a,b))
 return {k:v for k,v in out.items() if not zero(v)}
a,b,ker=cases[0];A1={}
for j in (1,2):
 e=coh(line(0,j,2),(E@a).reshape(2,4));A1[0,j]=(add((-1,hom(delta(e),line(0,j)))),e)
 A1[j,3]=(coh(line(j,3),(F@b).reshape(3,2,2)),{})
A1[3,0]=(coh(line(3,0),(R@ker[0]).reshape(3,2,2,3)),{})
assert all(zero(D(v)) and invpair(v,line(*ij)) for ij,v in A1.items())
orders=[{},A1];rows=[]
for n in range(2,4):
 o={}
 for k in range(1,n):
  for ij,v in productmat(orders[k],orders[n-k]).items():accum(o,ij,v)
 o={ij:v for ij,v in o.items() if not zero(v)}
 assert all(zero(D(v)) and invpair(v,line(*ij)) for ij,v in o.items())
 nn={str(ij):sum(map(len,P(v,line(*ij)))) for ij,v in o.items() if not zero(P(v,line(*ij)))}
 rows.append(dict(order=n,terms=sum(sum(map(len,v)) for v in o.values()),nonzero=nn))
 print('TW MC',n,rows[-1],flush=True)
 if nn:break
 orders.append({ij:checked_primitive(v,line(*ij)) for ij,v in o.items()})
# Wedge-square representation over graded-commutative DGA.
pairs=list(it.combinations(range(4),2))
def degree2(pair):return tuple(sum(B[i][j] for i in pair) for j in range(4))
def liftw(A):
 out={}
 for q in pairs:
  for l,i in enumerate(q):
   for (u,j),v in A.items():
    if u!=i or j==q[1-l]:continue
    w=list(q);w[l]=j;s=1 if w[0]<w[1] else -1;w=tuple(sorted(w))
    accum(out,(q,w),plus((s,v)))
 return out
W=[{}]+[liftw(A) for A in orders[1:]]
C=invbasis((2,2),1);assert C.shape[1]==1
pair=(1,2);w0=(coh(degree2(pair),C[:,0].reshape(2,2,1)),{})
assert zero(D(w0)) and invpair(w0,degree2(pair))
ws=[{pair:w0}];wr=[]
for n in range(1,len(W)):
 obs={}
 for k in range(1,n+1):
  for (u,v),a0 in W[k].items():
   if u in ws[n-k]:
    v0=M(a0,ws[n-k][u]);obs[v]=plus((1,obs.get(v,({},{}))),(1,v0))
 assert all(zero(D(v)) and invpair(v,degree2(q)) for q,v in obs.items())
 pp={str(q):[[(str(k),str(x)) for k,x in c.items()] for c in P(v,degree2(q))] for q,v in obs.items() if not zero(P(v,degree2(q)))}
 wr.append(dict(order=n,cochain_terms=sum(sum(map(len,v)) for v in obs.values()),projections=pp))
 print('TW WEDGE',wr[-1],flush=True)
 if pp:break
 ws.append({q:checked_primitive(v,degree2(q)) for q,v in obs.items()})
data=Path(__file__).resolve().parents[1]/'data'
(data/('toe_20261212_equivariant_tw_higgs_exact.json' if P0 is None else 'toe_20261212_equivariant_tw_higgs.json')).write_text(json.dumps(dict(prime=P0,MC=rows,wedge=wr,scope='equivariant commutative cochain model; prime null means exact rational arithmetic; higher correction freedom not classified'),indent=2),encoding='utf-8')
