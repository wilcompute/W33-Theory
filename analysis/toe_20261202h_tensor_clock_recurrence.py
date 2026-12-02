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

from scipy.sparse import csr_matrix
rng=np.random.default_rng(20261202)
rows=[]
for L,p,period in [(2,3,12),(4,3,12),(4,5,60),(5,3,120)]:
 G0=make(L,G,6,3);C0=make(L,C,1,6);K0=make(L,K,6,6);A0=make(L,A,6,6);F0=make(L,F,3,1);n=len(K0)
 H=null(C0,p);P=null(G0.T,p)
 x0=np.column_stack([H,np.zeros_like(P)]);z0=np.column_stack([np.zeros_like(H),P])
 x=x0.copy();z=z0.copy();a=csr_matrix(A0%p);k=csr_matrix(K0%p);s=pow(4,-1,p)
 # Test candidate returns; can use constraint duality to check differences modulo gauge.
 found=None
 for j in range(1,period+1):
  z=(z-s*(k@x))%p;x=(x+s*(a@z))%p
  if period%j==0:
   if not np.any((P.T@(x-x0))%p) and not np.any((H.T@(z-z0))%p):found=j;break
 # Independent affine source propagation with local arbitrary momentum kick and coordinate kick.
 h=rng.integers(0,p,n);v=rng.integers(0,p,n);f=rng.integers(0,p,n);b=rng.integers(0,p,n)
 rho=C0@h%p;j0=G0.T@v%p
 vp=(v-s*(K0@h)+s*f)%p;hp=(h+s*(A0@vp)+s*b)%p
 j1=(j0+s*G0.T@f)%p;r1=(rho+s*F0.T@j1+s*C0@b)%p
 assert np.array_equal(j1,G0.T@vp%p) and np.array_equal(r1,C0@hp%p)
 def schedule(M):
  R=M%p;edges=list(zip(*np.where(np.triu(R,1)!=0)));colors=[set() for _ in range(n)];used=0
  for a,b in sorted(edges,key=lambda e:-(np.count_nonzero(R[e[0]])+np.count_nonzero(R[e[1]]))):
   c=0
   while c in colors[a] or c in colors[b]:c+=1
   colors[a].add(c);colors[b].add(c);used=max(used,c+1)
  return dict(controlled_phase_gates=len(edges),greedy_two_qudit_depth=used,max_degree=int(max(map(len,colors))),single_qudit_phases=int(np.count_nonzero(np.diag(R))))
 row=dict(L=L,p=p,n=n,tested_period_bound=period,logical_Weyl_label_period=found,affine_source_residual=0,kinetic=schedule(A0),stiffness=schedule(K0))
 rows.append(row);print('CONTROL',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,scope='Exact modular label evolution, logical recurrence tested over divisors of supplied bound, not physical energy spectrum; greedy edge coloring of commuting quadratic phase gates, ignores geometry routing. Affine source updates algebraic only.')),flush=True)
