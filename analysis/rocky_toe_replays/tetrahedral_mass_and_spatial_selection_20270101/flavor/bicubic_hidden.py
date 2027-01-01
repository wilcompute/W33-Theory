"""Exact integer invariant symplectic hidden bundle with all q=0 ranks over Q."""
import sympy as s,itertools as it,collections as co,math,json
from pathlib import Path
from fractions import Fraction
Z=s.symbols('z0:6');k=4;n=k+2;N=2*n
x=Z[:3];y=Z[3:]
f=s.zeros(k,N)
for i in range(k):
 for d in range(3):f[i,i+d]=x[d];f[i,n+i+d]=y[d]
J=s.zeros(N)
for j in range(n):J[j,n+n-1-j]=1;J[n+n-1-j,j]=-1
assert J.det()==1 and J.T==-J
g=J*f.T;assert all(s.expand(v)==0 for v in f*g)
# Repaired coordinate bands: row weight i+1; constant J pairing invariant modulo five.
row=[(i+2)%3 for i in range(k)];col=[(j+2)%3 for j in range(n)]*2
al=[(-c)%3 for c in row]
w=lambda m:sum(i*a for i,a in enumerate(m))%3
for i,j in it.product(range(k),range(N)):
 if f[i,j]:assert all((w(m)+row[i])%3==col[j]for m,v in s.Poly(f[i,j],*Z).terms())
 if g[j,i]:assert all((w(m)+col[j])%3==al[i]for m,v in s.Poly(g[j,i],*Z).terms())
assert all((col[i]+col[j])%3==0 for i,j in it.product(range(N),repeat=2)if J[i,j])
def mons(d,n=6):
 if d<0:return
 if n==1:yield(d,);return
 for i in range(d+1):
  for m in mons(d-i,n-1):yield(i,)+m
def linear(src,tgt,D,t):
 B=[(i,m)for i,(d,c)in enumerate(src)for m in mons(d)if (w(m)+c)%3==t]
 T=[(i,m)for i,(d,c)in enumerate(tgt)for m in mons(d)if (w(m)+c)%3==t];I={v:i for i,v in enumerate(T)};cols=[]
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
for t in range(3):
 A,m,n=linear(B,C,D,t);r=rank(A);X,l,v=linear(S0,S1,d0,t);Y,v2,z=linear(S1,S2,d1,t);assert v==v2;a,b=rank(X),rank(Y)
 out.append(dict(char=t,h0=m-r,h1=n-r,wedge2_row0=[l-a,v-a-b,z-b]));pass
assert all(not r['h0']for r in out)and sum(r['wedge2_row0'][0]for r in out)==1

# Anticipated Spin(9) index without pure Wilson effects on neutral directions:
# all spinor16 charges ±1 have equal multiplicities h1=4.
hv=[r['wedge2_row0'][1] for r in out]
upper=[hv[t]+out[-t%3]['wedge2_row0'][2] for t in range(3)]
assert [r['h1'] for r in out]==[4,4,4]
# formal Chern c2: all c1 vanish mod3, product via ch2 half of signed second moments.
def c2(terms):
    # signed triples (multiplicity, line degree, character)
    assert sum(a*b for a,b,c in terms)==0 and sum(a*c for a,b,c in terms)%3==0
    return (-sum(a*b*b for a,b,c in terms)//2,(-sum(a*b*c for a,b,c in terms))%3,(-sum(a*c*c for a,b,c in terms)*2)%3)
vis=c2([(1,0,-w)for w in [0,1,2,0,1,2]]+[(1,1,-1),(-1,-1,0),(-1,2,-1)])
tan=c2([(1,1,-w)for w in [0,1,2,0,1,2]]+[(-2,3,0)])
hid=c2([(1,0,c)for c in col]+[(-1,-1,-r)for r in row]+[(-1,1,r)for r in row])
assert (vis,tan,hid)==((2,2,1),(6,0,1),(4,1,2))
q=(0,0,0,0,4);wilson=(-sum(a*a for a in q)//2)%3
assert tuple((vis[i]+hid[i]+(wilson if i==2 else 0))%3 for i in range(3))==tuple(x%3 for x in tan)
beta=(21-16-upper[0],21-16-hv[0])
print(json.dumps(dict(row=out,visible_c2=vis,tangent_c2=tan,hidden_c2=hid,hidden_wilson=q,wilson_c2=wilson,neutral_vector_h1_bounds=[hv[0],upper[0]],B4_beta_bounds=beta),indent=2))
