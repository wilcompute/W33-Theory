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
K=terms([fp(2*np.pi*np.array(k)/N) for k in itertools.product(range(N),repeat=3)],(6,6))
def conv(P,Q,star=False):
 out={}
 for a,X in P:
  for b,Y in Q:
   z=tuple(x-y if star else x+y for x,y in zip(a,b));out[z]=out.get(z,0)+X@(Y.T if star else Y)
 return {k:v for k,v in out.items() if np.any(v)}
AC=conv(A,C,True)
F=[((0,0,0),-np.ones((3,1),dtype=int))]+[(tuple(int(i==j) for i in range(3)),np.eye(3,dtype=int)[:,j:j+1]) for j in range(3)]
assert not conv(K,G)
assert all(np.array_equal(AC[k],v) for k,v in conv(G,F).items()) and AC.keys()==conv(G,F).keys()
assert all(np.array_equal(X,Y.T) for a,X in K for b,Y in K if tuple(-x for x in a)==b)
def null(A,p):
 r,R,piv=rref(A,p);free=[i for i in range(A.shape[1]) if i not in piv];V=np.zeros((A.shape[1],len(free)),dtype=np.int64);V[free,np.arange(len(free))]=1
 V[piv,:]=-R[:,free]%p
 return V
rows=[]
for L in [2,4,5]:
 G0=make(L,G,6,3);C0=make(L,C,1,6);K0=make(L,K,6,6);A0=make(L,A,6,6);F0=make(L,F,3,1);n=len(K0)
 assert not np.any(K0@G0) and np.array_equal(A0@C0.T,G0@F0) and np.array_equal(K0,K0.T) and np.array_equal(A0,A0.T)
 for p in [3,5]:
  H=null(C0,p);P=null(G0.T,p);rx=rref(G0,p)[0];rz=rref(C0,p)[0];k=n-rx-rz
  rk=rref(np.column_stack([C0.T,K0@H]),p)[0]-rz
  ra=rref(np.column_stack([G0,A0@P]),p)[0]-rx
  # T-I fixed vector on quotient requires both shear shifts vanish.
  rows.append(dict(L=L,p=p,k=k,rank_kinetic=ra,rank_stiffness=rk,fixed_dimension=2*k-ra-rk))
# Real physical quotient using orthonormal TT basis; also actual weak constraint and symplectic map test.
rng=np.random.default_rng(20261202);samples=[]
for k in [np.array([x,0.,0.]) for x in [.0001,.001,.01,.1,1.,np.pi]]+[np.array([np.pi]*3)]+list(rng.uniform(-np.pi,np.pi,(30,3))):
 q=2*np.sin(k/2);r=q@q;Gk,Ck=sym(k);Kk=fp(k);U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])))
 _,_,vt=np.linalg.svd(np.array([q@h for h in B]).T);# instead solve transversality and trace explicitly
 _,_,vt=np.linalg.svd(np.vstack([np.array([q@h for h in B]).T,t]));V=vt[-2:].T;V=V@np.linalg.inv(np.linalg.cholesky(V.T@M@V).T);X=U.conj().T@V;Y=U.conj().T@M@V
 s=.25;I=np.eye(6);Ak=kin(k);T0=np.block([[I-s*s*Ak@Kk,s*Ak],[-s*Kk,I]])
 J=np.block([[np.zeros((6,6)),I],[-I,np.zeros((6,6))]])
 R=np.block([[X,np.zeros_like(X)],[np.zeros_like(Y),Y]]);L0=np.block([[Y.conj().T,np.zeros_like(Y.conj().T)],[np.zeros_like(X.conj().T),X.conj().T]])
 T=L0@T0@R;freq=np.sort(np.angle(np.linalg.eigvals(T)));theta=2*np.arcsin(s*np.sqrt(2*r)/2)
 assert np.max(abs(freq-np.array([-theta,-theta,theta,theta])))<1e-9
 assert np.linalg.norm(T0.conj().T@J@T0-J)<1e-10 and np.linalg.norm(T0@R-R@T)<1e-10
 samples.append(dict(k=k.tolist(),qnorm=float(np.sqrt(r)),theta=float(theta),omega=float(theta/s),speed_ratio=float(theta/(s*np.sqrt(2*r))),constraint_residual=float(max(np.linalg.norm(Ck@X),np.linalg.norm(Gk.conj().T@Y)))))
print('RESULT '+json.dumps(dict(rows=rows,samples=samples,K_stencil=[[list(k),x.tolist()] for k,x in K],A_stencil=[[list(k),x.tolist()] for k,x in A],exact_Laurent=True,scope='Exact finite-prime Clifford normalizer via weak invariance; real symplectic TT comparison has two linear branches; no finite-p quasienergy identification, local positive microscopic Hamiltonian, or nonlinear gravity.' )),flush=True)
