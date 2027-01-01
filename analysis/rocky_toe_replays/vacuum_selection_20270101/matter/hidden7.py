"""Exact integer invariant symplectic hidden bundle with all q=0 ranks over Q."""
import sympy as s,itertools as it,collections as co,math,json
from pathlib import Path
from fractions import Fraction
Z=s.symbols('z0:5');k=7;n=k+2;N=2*n
x=Z[:3];y=(Z[3],Z[4],7*Z[0])
f=s.zeros(k,N)
for i in range(k):
 for d in range(3):f[i,i+d]=x[d];f[i,n+i+d]=y[d]
J=s.zeros(N)
for j in range(n):J[j,n+n-1-j]=1;J[n+n-1-j,j]=-1
assert J.det()==1 and J.T==-J
g=J*f.T;assert all(s.expand(v)==0 for v in f*g)
# Parallel convention w(m)+s; c0=k+4=11; twist by q=2 so c0+2q=0 mod5.
row=[(i+2)%5 for i in range(k)];col=[(j+2)%5 for j in range(n)]+[(j+5)%5 for j in range(n)]
al=[(-c)%5 for c in row]
w=lambda m:sum(i*a for i,a in enumerate(m))%5
for i,j in it.product(range(k),range(N)):
 if f[i,j]:assert all((w(m)+row[i])%5==col[j]for m,v in s.Poly(f[i,j],*Z).terms())
 if g[j,i]:assert all((w(m)+col[j])%5==al[i]for m,v in s.Poly(g[j,i],*Z).terms())
assert all((col[i]+col[j])%5==0 for i,j in it.product(range(N),repeat=2)if J[i,j])
def mons(d,n=5):
 if d<0:return
 if n==1:yield(d,);return
 for i in range(d+1):
  for m in mons(d-i,n-1):yield(i,)+m
def linear(src,tgt,D,t):
 B=[(i,m)for i,(d,c)in enumerate(src)for m in mons(d)if (w(m)+c)%5==t]
 T=[(i,m)for i,(d,c)in enumerate(tgt)for m in mons(d)if (w(m)+c)%5==t];I={v:i for i,v in enumerate(T)};cols=[]
 for i,m in B:
  r=co.Counter()
  for j,p in D[i]:
   if p:
    for n,v in s.Poly(p,*Z).terms():r[I[j,tuple(a+b for a,b in zip(m,n))]]+=Fraction(v)
  cols.append(r)
 return cols,len(B),len(T)
def rank(cols):
 count=co.Counter(i for r in cols for i in r);P={}
 for r in sorted(cols,key=len):
  r=dict(r)
  while True:
   i=next((i for i in r if i in P),None)
   if i is None:break
   a=r.pop(i)
   for j,b in P[i].items():
    q=r.get(j,0)-a*b
    if q:r[j]=q
    else:r.pop(j,None)
  if r:
   i=min(r,key=lambda i:count[i]);a=1/r.pop(i);P[i]={j:b*a for j,b in r.items()}
 return len(P)
B=[(0,c)for c in col];C=[(1,c)for c in row];D=[[(i,f[i,j])for i in range(k)if f[i,j]]for j in range(N)]
bb=list(it.combinations(range(N),2));ac=list(it.product(range(k),repeat=2));bc=list(it.product(range(N),range(k)));ib={x:i for i,x in enumerate(bc)};cc=list(it.combinations_with_replacement(range(k),2));ic={x:i for i,x in enumerate(cc)}
S0=[(0,col[i]+col[j])for i,j in bb]+[(0,al[j]+row[i])for j,i in ac];S1=[(1,col[j]+row[i])for j,i in bc];S2=[(2,row[i]+row[j])for i,j in cc]
d0=[[(ib[j,i],f[i,a])for i in range(k)if f[i,a]]+[(ib[a,i],-f[i,j])for i in range(k)if f[i,j]]for a,j in bb]+[[(ib[a,i],g[a,j])for a in range(N)if g[a,j]]for j,i in ac]
d1=[[(ic[min(i,j),max(i,j)],f[j,a])for j in range(k)if f[j,a]]for a,i in bc]
out=[]
for t in range(5):
 A,m,n=linear(B,C,D,t);r=rank(A);X,l,v=linear(S0,S1,d0,t);Y,v2,z=linear(S1,S2,d1,t);assert v==v2;a,b=rank(X),rank(Y)
 out.append(dict(char=t,h0=m-r,h1=n-r,wedge2_row0=[l-a,v-a-b,z-b]));print(out[-1],flush=True)
assert all(not r['h0']for r in out)and sum(r['wedge2_row0'][0]for r in out)==1
# Spin(11) spinor representation index 4, vector 1 (long roots normalized),
# invariant spinor and vector counts. Remaining q=3 modes can only lower b.
ns=out[0]['h1'];nv=out[0]['wedge2_row0'][1];beta_upper=27-4*ns-nv
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(k=k,J_det=int(J.det()),J_clock_invariant=True,composition=True,rank_everywhere_proof="nonzero banded convolution x or y",row=out,hidden_beta_upper=beta_upper,spinor=ns,vector_lower=nv),indent=2)+'\n')
