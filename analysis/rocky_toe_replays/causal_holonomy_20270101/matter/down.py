"""Rational down faces and perturbative heavy-triplet Massey products, no imposed texture."""
from exterior import *
import time
start=time.time()
def solver(cols,n=None,witness=False):
 count=co.Counter(i for r in cols for i in r);piv={};expr={};ker=[]
 def axpy(r,u,a):
  if not a:return
  for i,b in u.items():
   v=r.get(i,0)+a*b
   if v:r[i]=v
   else:r.pop(i,None)
 def reduce(r,e=None):
  r={i:Fraction(v)for i,v in r.items()if v}
  e={}if e is None else e.copy()
  while True:
   j=next((i for i in r if i in piv),None)
   if j is None:return r,e
   a=r.pop(j);axpy(r,piv[j],-a)
   if witness:axpy(e,expr[j],-a)
 for k in sorted(range(len(cols)),key=lambda k:len(cols[k])):
  r,e=reduce(cols[k],{k:Fraction(1)}if witness else {})
  if not r:
   if witness:ker.append(e)
   continue
  j=min(r,key=lambda i:count[i]);a=1/r.pop(j)
  piv[j]={i:b*a for i,b in r.items()}
  if witness:expr[j]={i:b*a for i,b in e.items()}
 return piv,reduce,ker
def h1rep(t):
 B,C,M=dcols(1,0,t);P,rr,_=solver(M)
 return [C[i]for i in range(len(C))if i not in P]
def bars(t):
 B,C,A=dcols(2,0,t);U,V,M=dcols(2,1,t);assert C==U
 _,_,ker=solver(M,witness=True);P,rr,_=solver(A)
 # select independent residues in quotient
 out=[];allr=[]
 for v in ker:
  z,_=rr(v)
  if not z:continue
  r,rt,_=solver(allr);q,_=rt(z)
  if q:out.append(z);allr.append(z)
 return C,out
def pair(t,u):
 ten=h1rep(t);B,b=bars(u);I,C,M=dcols(3,1,(t+u)%5);p,rr,_=solver(M);idx={v:i for i,v in enumerate(C)}
 A,C4,D=dcols(3,2,(t+u)%5);assert C==A
 cols=[]
 for ((a,J,c),m),x in it.product(ten,b):
  assert a==0 and not J;r=co.Counter()
  for i,v in x.items():
   (b_,K,d),n=B[i];assert b_==0 and len(K)==1
   for z,q in red(add(m,n)).items():r[idx[(0,K,add(c,d)),z]]+=v*q
  z=co.Counter()
  for i,v in r.items():
   for j,coef in D[i].items():z[j]+=v*coef
  assert not any(z.values())
  R,_=rr(r);cols.append(R)
 q=solver(cols)[0]
 return dict(t=t,u=u,ten=len(ten),bars=len(b),rank_row_zero=len(q),closed=True)
# convention used in exterior: negate parallel characters (since charge=BC-w)
out=[]
for t,u in [(3,1),(1,3),(0,1),(3,3)]:
 r=pair(t,u);out.append(r);print(r,"sec",time.time()-start,flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
