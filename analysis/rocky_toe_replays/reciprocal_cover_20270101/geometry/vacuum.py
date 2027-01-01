"""Massive and thermal matter selects projective-plane graph components.
Local row-defect certificate, graph-free competitors and filling counterexample.
"""
from pathlib import Path
from itertools import product,combinations
import math,json,numpy as np
from fractions import Fraction as F
rng=np.random.default_rng(20270101)
def plane(q):
 if q==1:return np.ones((3,3),dtype=np.int64)-np.eye(3,dtype=np.int64)
 if q==4:
  def mul(x,y):
   r=0
   while y:
    if y&1:r^=x
    y>>=1;x<<=1
    if x&4:x^=7
   return r
  pts=[a for a in product(range(4),repeat=3) if next((k for k in a if k),0)==1]
  return np.array([[int(mul(a[0],b[0])^mul(a[1],b[1])^mul(a[2],b[2])==0) for b in pts] for a in pts],dtype=np.int64)
 pts=[a for a in product(range(q),repeat=3) if next((k for k in a if k),0)==1]
 return np.array([[int(sum(x*y for x,y in zip(a,b))%q==0) for b in pts] for a in pts],dtype=np.int64)
def connected(B):
 C=B@B.T;seen={0};Q=[0]
 for i in Q:
  for j in np.flatnonzero(C[i]):
   if j not in seen:seen.add(int(j));Q.append(int(j))
 return len(seen)==len(B)
def random_regular(n,d):
 # Random degree-preserving switches from cyclic d-regular seed.
 B=np.zeros((n,n),np.int64)
 for i in range(n):
  for j in range(d):B[i,(i+j)%n]=1
 for _ in range(100*n):
  i,j=rng.choice(n,2,replace=False); u=int(rng.choice(np.flatnonzero(B[i])));v=int(rng.choice(np.flatnonzero(B[j])))
  if u!=v and not B[i,v] and not B[j,u]:
   B[i,u]=B[j,v]=0;B[i,v]=B[j,u]=1
 return B
def chain_planes(q,k):
 A=plane(q);n=len(A);B=np.kron(np.eye(k,dtype=np.int64),A)
 # use distinct edge rows/cols for left and right rewires inside each block.
 edges=list(zip(*np.nonzero(A)));e0=edges[0];e1=next(e for e in edges if e[0]!=e0[0] and e[1]!=e0[1])
 for i in range(k-1):
  x,y=e1[0]+i*n,e1[1]+i*n;u,v=e0[0]+(i+1)*n,e0[1]+(i+1)*n
  assert B[x,y] and B[u,v] and not B[x,v] and not B[u,y]
  B[x,y]=B[u,v]=0;B[x,v]=B[u,y]=1
 assert connected(B)
 return B
def f(x,m,h,T):
 e=np.sqrt(m*m+h*h*np.maximum(x,0))
 if T==0:return e
 return 2*T*np.logaddexp(e/(2*T),-e/(2*T))
def fp(x,m,h,T):
 e=math.sqrt(m*m+h*h*x)
 return h*h/(2*e)*(1 if T==0 else math.tanh(e/(2*T)))
def cost(B):
 n=len(B);d=int(B.sum(1)[0]);a=d-1;b=d*d
 assert np.all(B.sum(0)==d) and np.all(B.sum(1)==d)
 X=B@B.T;C=X-a*np.eye(n,dtype=np.int64);L=b*np.eye(n,dtype=np.int64)-X
 Q=int(np.sum(C*(L@C)));edge=0;bad=set()
 for i,j in zip(*np.nonzero(np.triu(X,1))):
  z=int(np.sum((C[i]-C[j])**2));edge+=int(X[i,j])*z
  if z:bad.update([int(i),int(j)])
 assert Q==edge and Q>=len(bad)
 c4=int((np.trace(X@X)-n*(2*d*d-d))//4);assert c4>=0
 # if one bad-free point has all overlapping rows equal, its component is projective plane.
 if connected(B): assert not bad or len(bad)==n
 eig=np.linalg.eigvalsh(X)
 assert np.min(eig)>-1e-8 and np.max(eig)<=b+1e-8
 rows=[]
 for m,h,T in [(1,.5,0),(.2,1.,0),(2,1.,0),(1,.5,.1),(1,.5,.8),(.2,1.,2.)]:
  n0=d*d-d+1;gold=float((f(b,m,h,T)+(n0-1)*f(a,m,h,T))/n0)
  actual=float(np.mean(f(eig,m,h,T)));loss=gold-actual
  p2=float((f(b,m,h,T)-f(a,m,h,T)-fp(a,m,h,T)*(b-a))/(b-a)**2)
  c=h**6/(16*(m*m+h*h*b)**2.5) if T==0 else 2*T*h**6/(3*(math.pi**2*T*T+m*m+h*h*b)**3)
  lower=-p2*4*c4/n+c*Q/n
  assert loss+1e-12>=lower>=0
  if not bad:assert abs(loss)<1e-12
  rows.append(dict(m=m,h=h,T=T,plane_gain=gold,actual_gain=actual,plane_preference=loss,certified_lower=lower,uniform_bad_component_lower=c*len(bad)/n))
 return dict(n=n,d=d,squares=c4,spectral_defect_Q=Q,bad_points=len(bad),connected=connected(B),controls=rows)
def filling(d,m,h):
 ed=math.sqrt(m*m+h*h*d*d);ea=math.sqrt(m*m+h*h*(d-1));n=d*d-d+1
 star=((ed-m)/d-(ed-ea)/n)/(ea-m);assert 1/d<star<1
 return dict(d=d,m=m,h=h,crossing=star,examples=[dict(fraction=x,plane_gain=min(x,1/n)*ed+max(0,x-1/n)*ea,complete_bipartite_gain=min(x,1/d)*ed+max(0,x-1/d)*m) for x in [0.05,.15,.3,.5,.7,.9,1.]])
def degree_selection():
 # Fixed supplied edge chemical cost per point-line pair, varying regular degree.
 # Rational interval check for d=0..5; concavity/Jensen bounds all d>=6.
 k=F(6,25);q=10**12
 def sqrt_i(x):
  z=math.isqrt(x*q*q);return F(z,q),F(z+1,q)
 def gain(d):
  if d<=1:return sqrt_i(1+d)
  n=d*d-d+1;a=sqrt_i(1+d*d);b=sqrt_i(d)
  return tuple((x+(n-1)*y)/n for x,y in zip(a,b))
 iv=[tuple(v-k*d for v in gain(d)) for d in range(6)]
 assert all(iv[3][0]>v[1] for d,v in enumerate(iv) if d!=3)
 tail=sqrt_i(7)[1]-6*k
 assert tail<iv[3][0] and 1<4*k*k*7
 return dict(chemical_cost=str(k),selected_regular_degree=3,finite_intervals=[[float(a),float(b)]for a,b in iv],all_degree_ge6_upper=float(tail))
def main():
 rows=[]
 for q in [1,2,3,4,5]:
  rows.append(dict(kind='plane',q=q,**cost(plane(q))))
 for d in [2,3,4,5,6]:
  for n in sorted(set([d,d+1,d*d-d+1,2*(d*d-d+1)])):
   for i in range(4):rows.append(dict(kind='random_switch',sample=i,**cost(random_regular(n,d))))
 for q in [2,3,4]:
  for k in [2,3,5,10]:rows.append(dict(kind='connected_planes',q=q,k=k,**cost(chain_planes(q,k))))
 out=dict(degree_selection=degree_selection(),graph_controls=rows,filling=[filling(d,m,h) for d in [3,4,5] for m,h in [(1,.5),(.1,1),(10,.5)]])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
 print('Passed',len(rows),'graphs',sum(len(x['controls']) for x in rows),'vacuum comparisons')
if __name__=='__main__':main()
