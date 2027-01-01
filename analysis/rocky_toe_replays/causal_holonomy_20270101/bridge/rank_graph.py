"""Modular exact lower bounds on simultaneous complementary transport curvature."""
import numpy as np,itertools as it,json
from pathlib import Path
def complete(n):return n,list(it.combinations(range(n),2))
def cube():return 8,[(a,a^(1<<i)) for a in range(8) for i in range(3) if a<a^(1<<i)]
def octa():return 6,[(a,b) for a,b in it.combinations(range(6),2) if a//2!=b//2]
def heawood():return 14,[(a,7+b) for a in range(7) for b in range(7) if (a-b)%7 in (0,1,3)]
def petersen():return 10,[(a,(a+1)%5) for a in range(5)]+[(a,a+5) for a in range(5)]+[(a+5,5+(a+2)%5) for a in range(5)]
MOD=1000033
def rank(A):
 A=np.array(A,dtype=np.int64)%MOD; p=0
 for j in range(A.shape[1]):
  w=np.flatnonzero(A[p:,j])
  if not len(w):continue
  k=p+w[0]; A[[p,k]]=A[[k,p]]
  A[p]=(A[p]*pow(int(A[p,j]),-1,MOD))%MOD
  A[p+1:]=(A[p+1:]-A[p+1:,j,None]*A[p])%MOD
  p+=1
  if p==A.shape[0]:break
 return p
def inv(A):
 n=len(A); X=np.hstack([A,np.eye(n,dtype=np.int64)])%MOD
 for j in range(n):
  k=j+np.flatnonzero(X[j:,j])[0];X[[j,k]]=X[[k,j]]
  X[j]=X[j]*pow(int(X[j,j]),-1,MOD)%MOD
  a=X[:,j].copy();a[j]=0;X=(X-a[:,None]*X[j])%MOD
 return X[:,n:]
def case(g,z):
 n,E=g;m=len(E)
 B=np.array([[int(i==a)-int(i==b) for a,b in E] for i in range(n-1)],dtype=np.int64)*z
 P=B.T@inv(B@B.T%MOD)%MOD@B%MOD;Q=(np.eye(m,dtype=np.int64)-P)%MOD
 assert np.array_equal(P@P%MOD,P)
 real=[];mixed=[]
 for e in range(m):
  for f in range(e,m):
   X=Q[e,f]*np.outer(P[:,e],P[:,f])%MOD;Y=P[e,f]*np.outer(Q[:,e],Q[:,f])%MOD
   if e!=f:real.append((X-X.T+Y-Y.T).ravel()%MOD)
   mixed.append((X+X.T-Y-Y.T).ravel()%MOD)
 r,s=n-1,m-n+1
 rr=rank(real);rm=rank(mixed)
 return dict(nodes=n,edges=m,cut=r,cycle=s,real_rank=rr,real_upper=r*(r-1)//2+s*(s-1)//2,mixed_rank=rm,mixed_upper=r*(r+1)//2+s*(s+1)//2-1)
if __name__=='__main__':
 rows={}
 for name,g in [('tetrahedron',complete(4)),('cube',cube()),('octahedron',octa()),('heawood',heawood()),('petersen',petersen()),('K7',complete(7))]:
  m=len(g[1]);rows[name]={}
  for label,z in [('equal',np.ones(m,dtype=np.int64)),('heterogeneous',np.arange(1,m+1,dtype=np.int64))]:
   rows[name][label]=case(g,z)
  print(name,rows[name],flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
