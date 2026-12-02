import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,itertools,json
pairs=list(itertools.combinations_with_replacement(range(3),2));B=np.array([np.array([[int((a,b)==(i,j) or (b,a)==(i,j)) for b in range(3)] for a in range(3)]) for i,j in pairs])
def sym(k):
 q=2*np.sin(np.array(k)/2);P=(q@q)*np.eye(3)-np.outer(q,q)
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));V=np.diag(np.exp(-.5j*np.array(k)))
 G=np.array([[q[i]*int(j==a)+q[j]*int(i==a) for a in range(3)] for i,j in pairs])
 C=np.einsum('ij,aij->a',P,B)[None,:]
 return U.conj().T@(1j*G)@V,C@U
N=7;g=[];c=[]
for k in itertools.product(range(N),repeat=3):
 a,b=sym(2*np.pi*np.array(k)/N);g.append(a);c.append(b)
def terms(v,shape):
 v=np.fft.fftn(np.array(v).reshape((N,)*3+shape),axes=(0,1,2))/N**3
 assert np.max(abs(v-np.rint(v.real)))<1e-9
 return [(tuple(i if i<=N//2 else i-N for i in k),np.rint(v[k].real).astype(np.int64)) for k in itertools.product(range(N),repeat=3) if np.max(abs(v[k]))>.1]
G,C=terms(g,(6,3)),terms(c,(1,6))
def rref(A,p):
 A=A.copy()%p;n=0;pv=[]
 for j in range(A.shape[1]):
  v=np.flatnonzero(A[n:,j])
  if not len(v):continue
  i=n+v[0];A[[n,i]]=A[[i,n]];A[n]=A[n]*pow(int(A[n,j]),-1,p)%p
  z=A[:,j].copy();z[n]=0;A=(A-z[:,None]*A[n])%p;pv.append(j);n+=1
  if n==len(A):break
 return n,A[:n],pv
def make(L,terms,m,n):
 pts=list(itertools.product(range(L),repeat=3));idx={a:i for i,a in enumerate(pts)};A=np.zeros((m*len(pts),n*len(pts)),dtype=np.int64)
 for a,i in idx.items():
  for k,B in terms:
   j=idx[tuple((x+y)%L for x,y in zip(a,k))];A[m*i:m*i+m,n*j:n*j+n]+=B
 return A

# Weakly invariant canonical Fierz-Pauli shears on the exact prior CSS code.
M=np.diag([1 if i==j else 2 for i,j in pairs]);t=np.array([int(i==j) for i,j in pairs])
Ac=(2*np.linalg.inv(M)-np.outer(t,t)).astype(np.int64)
def kin(k):
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));return U.conj().T@Ac@U
A=terms([kin(2*np.pi*np.array(k)/N) for k in itertools.product(range(N),repeat=3)],(6,6))
def fp(k):
 q=2*np.sin(np.array(k)/2);r=q@q;I=np.eye(3);U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])))
 def f(h):
  v=h@q;R=r*h-np.outer(q,v)-np.outer(v,q)+np.outer(q,q)*np.trace(h)+I*(q@v-r*np.trace(h))
  return np.array([R[i,j] for i,j in pairs])
 return U.conj().T@M@np.column_stack([f(h) for h in B])@U

# Alternative subsystem encoding: both canonical sectors discard displacement and trace.
def trsym(k):
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));return U.conj().T@t[:,None]
T=terms([trsym(2*np.pi*np.array(k)/N) for k in itertools.product(range(N),repeat=3)],(6,1))
# Staggered Gram diagonal M. Positive free oscillator evolution:
# A=2 M^-1, K(k)=r M, exactly preserves X span W and Z span M W.
Ap=2*np.linalg.inv(M).astype(float);Ap=Ap.astype(np.int64)
# Above expression includes offdiag 1 exactly.
rows=[]
for L in [2,4,5]:
 G0=make(L,G,6,3);T0=make(L,T,6,1);W=np.column_stack([G0,T0]);M0=np.kron(np.eye(L**3,dtype=int),M);Z=M0@W;n=len(W)
 A0=np.kron(np.eye(L**3,dtype=int),Ap);assert np.array_equal(A0@Z,2*W)
 K0=make(L,[((0,0,0),6*M)]+[(tuple(s*int(j==i) for j in range(3)),-M) for i in range(3) for s in [-1,1]],6,6)
 # K0 W lies in span Z by scalar convolution.
 for p in [3,5,7]:
  w=rref(W,p)[0];r=rref(W.T@Z,p)[0];st=2*(w-r);k=n-st-r
  assert rref(np.column_stack([Z,K0@W]),p)[0]==w
  rows.append(dict(L=L,p=p,n=n,gauge_rank_each=w,gauge_pairs=r,central_stabilizers=st,logical_pairs=k))
print('RESULT '+json.dumps(dict(rows=rows,scope='Exact subsystem gauge normalizer with positive real canonical scalar wave dynamics. Gauge degrees also gapless in full real model; physical restriction is imposed, not energetic emergence. Characteristic-p isotropic degeneracies alter count.')),flush=True)
