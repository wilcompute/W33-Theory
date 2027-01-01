"""First-order neutral bundle deformation of visible down channels, finite field."""
from exterior import *
import exterior as E
from moduli import hom
import sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 101
def md(v):return mod(v,p)
def ar(r):return {i:md(v)for i,v in r.items()if md(v)}
def ss(cols,wit=False):
 cols=[ar(r)for r in cols]; count=co.Counter(i for r in cols for i in r);P={};ex={};ker=[]
 def ax(r,u,a):
  for i,b in u.items():
   x=(r.get(i,0)+a*b)%p
   if x:r[i]=x
   else:r.pop(i,None)
 def red(r,e=None):
  r=ar(r);e={}if e is None else e.copy()
  while True:
   i=next((i for i in r if i in P),None)
   if i is None:return r,e
   a=r.pop(i);ax(r,P[i],-a)
   if wit:ax(e,ex[i],-a)
 for k in sorted(range(len(cols)),key=lambda k:len(cols[k])):
  r,e=red(cols[k],{k:1}if wit else {})
  if not r:
   if wit:ker.append(e)
   continue
  i=min(r,key=lambda i:count[i]);a=pow(r.pop(i),-1,p)
  P[i]={j:b*a%p for j,b in r.items()}
  if wit:ex[i]={j:b*a%p for j,b in e.items()}
 return P,red,ker
def mulcols(cols,v):
 r=co.Counter()
 for i,a in v.items():
  for j,b in cols[i].items():r[j]+=md(a)*md(b)
 return {j:x%p for j,x in r.items()if x%p}
def neg(r):return {i:-x%p for i,x in r.items()}
def sub(r,v):
 q=co.Counter(r);q.subtract(v);return {i:x%p for i,x in q.items()if x%p}
def solve(red,r):
 q,e=red(r);assert not q;return neg(e)
# equation linearization, full kernel and gauge quotient
t=0;X=hom(0,1,t);Y=hom(1,2,t);T=hom(0,2,t);idx={v:i for i,v in enumerate(T)}
cols=[]
for a,j,m in X:
 r=co.Counter()
 for i in range(3):
  for n,v in FP[i][j]:r[idx[a,i,add(m,n)]]+=v
 cols.append(r)
for j,i,m in Y:
 r=co.Counter()
 for n,v in GP[j]:r[idx[0,i,add(m,n)]]+=v
 cols.append(r)
_,_,ker=ss(cols,True);assert len(ker)==49
def maps(v):
 dg=[s.S(0)]*9;df=s.zeros(3,9)
 for i,a in v.items():
  if i<len(X):_,j,m=X[i];dg[j]+=a*math.prod(z**b for z,b in zip(Z,m))
  else:j,k,m=Y[i-len(X)];df[k,j]+=a*math.prod(z**b for z,b in zip(Z,m))
 return dg,df
G=s.Matrix(g);gau=[]
for k in range(3):
 for a,b,m in hom(k,k,0):
  d=[1,9,3][k];A=s.zeros(d);A[b,a]=math.prod(z**c for z,c in zip(Z,m))
  dg=s.zeros(9,1);df=s.zeros(3,9)
  if k==0:dg=-G*A
  if k==1:dg=A*G;df=-F*A
  if k==2:df=A*F
  r={}
  for i,(_,j,m)in enumerate(X):
   v=s.Poly(dg[j],*Z).coeff_monomial(m)
   if v:r[i]=v
  for i,(j,l,m)in enumerate(Y):
   v=s.Poly(df[l,j],*Z).coeff_monomial(m)
   if v:r[len(X)+i]=v
  assert not mulcols(cols,r)
  gau.append(r)
assert len(ss(gau)[0])==38
dirs=[];base=gau.copy()
for x in ker:
 if ss(base)[1](x)[0]:dirs.append(x);base.append(x)
assert len(dirs)==11
print('directions',len(dirs),flush=True)
# all base pair data
cache={}
def data(t,u):
 B,C,M=dcols(1,0,t);P,_,_=ss(M);ten=[C[i]for i in range(len(C))if i not in P]
 B,C,A=dcols(2,0,u);U,V,M=dcols(2,1,u);assert C==U
 _,rr,K=ss(M,True);_,r0,_=ss(A);bars=[];q=[]
 for v in K:
  z,_=r0(v)
  if z and ss(q)[1](z)[0]:bars.append(z);q.append(z)
 U3,C3,M3=dcols(3,1,(t+u)%5);P3,r3,_=ss(M3,True);idx={v:i for i,v in enumerate(C3)}
 def prod(ten,b):
  (a,J,c),m=ten;r=co.Counter()
  for i,v in b.items():
   (aa,K,d),n=C[i]
   for z,q in red(add(m,n)).items():r[idx[(0,K,add(c,d)),z]]+=v*q
  return {i:x%p for i,x in r.items()if x%p}
 bets=[[solve(r3,prod(te,ba))for te in ten]for ba in bars]
 return ten,bars,rr,r3,prod,bets
pairs=[(3,1),(1,3),(0,1),(3,3)]
for t,u in pairs:cache[t,u]=data(t,u)
baseFP=E.FP;baseGP=E.GP
out=[]
for k,v in enumerate(dirs):
 dg,df=maps(v)
 E.FP=[[[(m,x)for m,x in s.Poly(df[i,j],*Z).terms()if x]for j in range(9)]for i in range(3)]
 E.GP=[[(m,x)for m,x in s.Poly(q,*Z).terms()if x]for q in dg]
 tests=[]
 for t,u in pairs:
  ten,bars,r2,r3,prod,bets=cache[t,u]
  _,_,M2=dcols(2,1,u);_,_,M3=dcols(3,1,(t+u)%5)
  rs=[]
  for ba,bet in zip(bars,bets):
   db=solve(r2,neg(mulcols(M2,ba)))
   for te,bb in zip(ten,bet):
    rr,_=r3(sub(prod(te,db),mulcols(M3,bb)));rs.append(rr)
  tests.append(dict(pair=[t,u],count=len(rs),derivative_rank=len(ss(rs)[0])))
 out.append(tests);print(k,tests,flush=True)
E.FP=baseFP;E.GP=baseGP
Path(__file__).with_name(f"jets_{p}.json").write_text(json.dumps(dict(prime=p,moduli=11,tests=out),indent=2)+'\n')
