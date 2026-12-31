import numpy as np, json, itertools
from collections import Counter
from fractions import Fraction as F
from math import comb
from scipy.linalg import expm
E=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(1,6),(6,7),(7,8),(8,9),(9,0)]
adj={i:[] for i in range(10)}
for u,v in E:
 k=1 if (u,v)==(5,0) else 2 if (u,v)==(9,0) else 0
 adj[u].append((v,k));adj[v].append((u,-k))
def canon(w):
 w=list(w)
 while len(w)>1 and w[0]==-w[-1]:w=w[1:-1]
 if not w:return ()
 return min(tuple(w[i:]+w[:i]) for i in range(len(w)))
def words(n):
 c=Counter()
 def visit(i,j,w,left):
  if not left:
   if i==j:c[canon(w)]+=1
   return
  for k,a in adj[j]:
   x=w if not a else (w[:-1] if w and w[-1]==-a else w+(a,))
   visit(i,k,x,left-1)
 for i in [0,2,4,6,8]:visit(i,i,(),n)
 return c
# check exact color/weak weights and cross quartics in SM15
reps=[(3,2,F(1,6)),(-3,1,F(-2,3)),(-3,1,F(1,3)),(1,2,F(-1,2)),(1,1,F(1))]
mom2=[F(0)]*3; mixed=[F(0)]*3
for c,w,y in reps:
 d=abs(c);a=F(1,2) if d==3 else 0;b=F(1,2) if w==2 else 0
 mom2[0]+=w*a;mom2[1]+=d*b;mom2[2]+=d*w*y*y
 mixed[0]+=a*b;mixed[1]+=w*a*y*y;mixed[2]+=d*b*y*y
assert mom2==[2,2,F(10,3)] and mixed==[F(1,4),F(11,36),F(1,6)]

def su(N):
 t=[]
 for i in range(N):
  for j in range(i+1,N):
   A=np.zeros((N,N),complex);A[i,j]=A[j,i]=.5;t.append(A)
   A=np.zeros((N,N),complex);A[i,j]=-.5j;A[j,i]=.5j;t.append(A)
 for k in range(1,N):
  A=np.diag([1]*k+[-k]+[0]*(N-k-1))/np.sqrt(2*k*(k+1));t.append(A)
 return t
def haar(N,rng):
 z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Q,R=np.linalg.qr(z);Q=Q@np.diag(np.diag(R)/abs(np.diag(R))).conj();return Q/np.linalg.det(Q)**(1/N)
def rep(U,V,y,record):
 c,w,q=record
 return np.exp(1j*float(q)*y)*np.kron(U if c==3 else U.conj() if c==-3 else np.ones((1,1)),V if w==2 else np.ones((1,1)))
def moment(X,Y,h):
 d=len(X);A=np.zeros((10*d,10*d),complex)
 for u,v in E:
  M=X if (u,v)==(5,0) else Y if (u,v)==(9,0) else np.eye(d)
  A[u*d:(u+1)*d,v*d:(v+1)*d]=M;A[v*d:(v+1)*d,u*d:(u+1)*d]=M.conj().T
 i=np.concatenate([np.arange(j*d,(j+1)*d) for j in [0,2,4,6,8]]);j=np.setdiff1d(np.arange(10*d),i)
 B=A[np.ix_(i,j)];K=B@B.conj().T
 ev=np.linalg.eigvalsh(K)
 return [-np.sum(np.sqrt(1+h*h*ev)),[np.trace(np.linalg.matrix_power(K,k)).real for k in range(1,6)]]
def main():
 rng=np.random.default_rng(44);cs=[words(n) for n in (2,4,6,8,10)]; printcounts=[{str(k):v for k,v in c.items()} for c in cs]
 assert cs[2][(1,)]==3 and cs[2][(-1,)]==3 and cs[4][(-2,1)]==5 and cs[4][(-1,2)]==5
 assert all(len(w)<=1 for c in cs[:4] for w in c)
 tests=0;err=0.;gaugeerr=0.;relative=[];mixdata=[]
 for r in range(18):
  ux,uy,vx,vy=haar(3,rng),haar(3,rng),haar(2,rng),haar(2,rng)
  for rec in reps:
   X=rep(ux,vx,.32,rec);Y=rep(uy,vy,-.61,rec)
   e,m=moment(X,Y,.2);d=len(X)
   for c,actual in zip(cs,m):
    pred=0j
    for w,count in c.items():
     A=np.eye(d,dtype=complex)
     for k in w:A=A@({1:X,-1:X.conj().T,2:Y,-2:Y.conj().T}[k])
     pred+=count*np.trace(A)
    err=max(err,abs(pred-actual)/(1+abs(actual)));tests+=1
   Z=haar(d,rng) if d>1 else np.ones((1,1))
   e2,_=moment(Z@X@Z.conj().T,Z@Y@Z.conj().T,.2)
   gaugeerr=max(gaugeerr,abs(e-e2))
 assert err<1e-11
 # relative orientation experiment: same individual characters, different product.
 X=np.diag(np.exp(1j*np.array([.8,-.8,0.])));Y=X.copy();P=np.roll(np.eye(3),1,axis=0);Y2=P@Y@P.T
 for h in [.08,.12,.2,.3]:
  e1,m1=moment(X,Y,h);e2,m2=moment(X,Y2,h)
  coef=-F(7,256)*(m1[-1]-m2[-1])
  relative.append({'h':h,'energy_difference':float(e1-e2),'leading_order10':float(coef)*h**10,'individual_traces_equal':bool(abs(np.trace(Y)-np.trace(Y2))<1e-12)})
 # Exact group generator matrices for shared path. Fundamental x fundamental and fundamental x conjugate.
 recoup=[]
 for N in [2,3,4]:
  ts=su(N);I=np.eye(N);cf=(N*N-1)/(2*N)
  for same in [True,False]:
   C=np.zeros((N*N,N*N),complex)
   for t in ts:
    G=np.kron(t,I)+np.kron(I,t if same else -t.conj());C+=G@G
   ev=np.linalg.eigvalsh(C)
   target=sorted(([ (N-2/N)-1]*(N*(N-1)//2)+[(N-2/N)+1]*(N*(N+1)//2)) if same else [0]+[N]*(N*N-1))
   assert max(abs(ev-target))<1e-10
   # traces as orthonormal basis product A and orthogonalized crossed B
   s=np.sqrt(1-1/N**2)
   if same:
    H=np.array([[2*cf,s],[s,N-3/N]])
    maxP=s*s
   else:
    H=N*np.array([[s*s,-s/N],[-s/N,1/N**2]])
    maxP=4*s*s/N**2
   t0=np.pi/(max(ev)-min(ev));U=expm(-1j*t0*H)
   assert abs(abs(U[1,0])**2-maxP)<1e-12
   recoup.append({'N':N,'orientation':'same' if same else 'opposite','shared_Casimir_matrix':H.tolist(),'eigenvalues':np.linalg.eigvalsh(H).tolist(),'max_conversion':maxP,'time_of_max_conversion':t0})
 print(json.dumps({'word_counts':printcounts,'trace_trials':tests,'max_trace_residual':err,'gauge_rotation_energy_error':gaugeerr,'quadratic_indices':list(map(str,mom2)),'mixed_fourth_indices':list(map(str,mixed)),'relative_holonomy':relative,'quantum_shared_link_recoupling':recoup},indent=2))
if __name__=='__main__':main()
