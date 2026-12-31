import numpy as np,json
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
def wrap(k,N):return (k+N//2)%N-N//2
def d(k,m,N,local=False):
 p=lambda x:np.sin(2*np.pi*x/N)*N/(2*np.pi) if local else x
 return (p(k)+p(wrap(k+m,N)))/2
def defect(k,m,n,N,local=False):
 return d(k,n,N,local)*d(wrap(k+n,N),m,N,local)-d(k,m,N,local)*d(wrap(k+m,N),n,N,local)-(n-m)*d(k,m+n,N,local)
# Differential operator D_m=e^{imx/2}(-i d/dx)e^{imx/2}: commutator (n-m) D_{m+n}.
rows=[]
for N in [27,81,243,729]:
 k=np.arange(-N//2+1,N//2+1); p=np.array([wrap(x+1,N)-x-1 for x in k]);assert np.count_nonzero(p)==1 and np.max(abs(p))==N
 for m in range(-4,5):
  for n in range(-4,5):
   a=np.array([defect(i,m,n,N) for i in k])
   assert np.max(abs(a[abs(k)<=N//2-abs(m)-abs(n)]),initial=0)==0
 # m=1,n=-1 explicit boundary support 
 err=np.array([defect(i,1,-1,N) for i in k]); assert np.count_nonzero(err)==2
 loc=np.array([defect(i,1,-2,N,True) for i in k]); safe=abs(k)<=3
 rows.append(dict(N=N,commutator_rank=2,commutator_norm=float(max(abs(err))),trace_shift_defect_norm=float(max(abs(p))),local_IR=float(max(abs(loc[safe]))),local_full=float(max(abs(loc)))))
# real shift generator cos x times momentum, compare finite banks to larger model on smooth initial mode.
def evolve(N,t):
 k=np.arange(-N//2+1,N//2+1); e=np.zeros(N);e[N//2+1]=1
 M=coo_matrix((np.r_[d(k,1,N)/2,d(k,-1,N)/2],(np.r_[wrap(k+1,N),wrap(k-1,N)]+N//2,np.tile(np.arange(N),2))),shape=(N,N)).tocsc()
 return expm_multiply(-1j*t*M,e)
dynamics=[]
for t in (.2,.6,1.):
 big=evolve(729,t)
 for N in (27,81,243):
  sm=evolve(N,t); out=big[364-N//2:365+N//2]; err=np.sqrt(np.linalg.norm(out-sm)**2+np.linalg.norm(big[:364-N//2])**2+np.linalg.norm(big[365+N//2:])**2)
  dynamics.append(dict(t=t,N=N,vector_error=float(err),norm=float(np.linalg.norm(sm))))
# closure over an exact finite prime on small banks. Integral matrices 2D_m.
def closure(N):
 k=np.arange(-N//2+1,N//2+1); prime=1009
 def mat(m):
  A=np.zeros((N,N),dtype=np.int64);A[wrap(k+m,N)+N//2,np.arange(N)]=k+wrap(k+m,N);return A
 gen=[mat(m) for m in (-1,0,1)]; basis={}; queue=[]
 def add(A):
  v=A.ravel()%prime
  for i,b in basis.items():
   if v[i]:v=(v-v[i]*b)%prime
  nz=np.flatnonzero(v)
  if len(nz):
   i=int(nz[0]);v=(v*pow(int(v[i]),-1,prime))%prime;basis[i]=v;queue.append(v.reshape(N,N))
 for A in gen:add(A)
 for A in queue:
  for B in gen:add(A@B-B@A)
 assert len(basis)==N*(N-1)//2
 # All generators preserve symmetric anti-diagonal bilinear form, so char-zero rank equals modular lower bound.
 R=np.fliplr(np.eye(N,dtype=int));assert all(not np.any(A.T@R+R@A) for A in gen)
 return [N,len(basis)]
print(json.dumps(dict(rows=rows,dynamics=dynamics,closure=[closure(n) for n in (3,5,7,9,11,27)]),indent=2))
