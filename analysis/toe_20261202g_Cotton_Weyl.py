import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,itertools,json
# Cotton map on integer symmetric components, bilinear Frobenius pairing.
pairs=list(itertools.combinations_with_replacement(range(3),2))
B=np.array([np.array([[int((a,b)==(i,j) or (b,a)==(i,j)) for b in range(3)] for a in range(3)]) for i,j in pairs])
gram=np.diag([1 if i==j else 2 for i,j in pairs])
def raw(k):
 q=2*np.sin(np.array(k)/2);r=q@q;I=np.eye(3);x,y,z=q
 C=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
 def D(h):
  R=(r*h+np.outer(q,q)*np.trace(h)-np.outer(q,h@q)-np.outer(h@q,q))/2
  S=R-I*np.trace(R)/4;v=C@S
  return np.array([(1j*(v+v.T))[i,j] for i,j in pairs])
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));V=np.exp(-.5j*sum(k))*U
 return 8*U.conj().T@gram@np.column_stack([D(h) for h in B])@V
N=9;grid=np.array([raw(2*np.pi*np.array(k)/N) for k in itertools.product(range(N),repeat=3)]).reshape(N,N,N,6,6)
co=np.fft.fftn(grid,axes=(0,1,2))/N**3
err=float(np.max(abs(co-np.rint(co.real))));assert err<1e-9
terms=[(tuple(i if i<=N//2 else i-N for i in k),np.rint(co[k].real).astype(int)) for k in itertools.product(range(N),repeat=3) if np.max(abs(co[k]))>.1]
rng=np.random.default_rng(12);replay=max(np.linalg.norm(raw(k)-sum((M*np.exp(1j*np.dot(n,k)) for n,M in terms),np.zeros((6,6),complex))) for k in rng.uniform(-np.pi,np.pi,(20,3)))
def rank(A,p):
 A=A.copy()%p;n=0
 for j in range(A.shape[1]):
  v=np.flatnonzero(A[n:,j])
  if not len(v):continue
  i=n+v[0];A[[n,i]]=A[[i,n]];A[n]=A[n]*pow(int(A[n,j]),-1,p)%p
  v=A[:,j].copy();v[n]=0;A=(A-v[:,None]*A[n])%p;n+=1
  if n==len(A):break
 return n,A
rows=[]
for L in [2,4,5]:
 pts=list(itertools.product(range(L),repeat=3));idx={a:i for i,a in enumerate(pts)};n=6*len(pts);D=np.zeros((n,n),dtype=np.int32)
 for a,i in idx.items():
  for v,M in terms:
   j=idx[tuple((x+y)%L for x,y in zip(a,v))];D[6*i:6*i+6,6*j:6*j+6]+=M
 for p in [3,5,7]:
  r,R=rank(D,p);nonzero=int(np.count_nonzero(np.any(D%p,axis=1)))
  rows.append(dict(L=L,p=p,n=n,rank=r,expected=2*(L**3-1),center=n-r,nonzero_rows=nonzero,minimum_logical_support=1 if r else None))
print('RESULT '+json.dumps(dict(stencil_terms=len(terms),integer_residual=err,off_grid_replay=float(replay),rows=rows,stencil=[[list(k),M.tolist()] for k,M in terms],scope='Integer stencil reconstructed by rounded FFT (not symbolic identity); exact modular ranks of resulting matrices. Weyl representation X^u and Z^(D^T v), fix X^ker D center. Local logical operators imply distance one, not gravitational Hamiltonian.')),flush=True)
