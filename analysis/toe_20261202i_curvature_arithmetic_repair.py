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
# Canonical curvature pair on the CSS constraints.
gram=np.diag([1 if i==j else 2 for i,j in pairs]);gi=np.linalg.inv(gram)
def curvature(k):
 q=2*np.sin(np.array(k)/2);r=q@q;I=np.eye(3);x,y,z=q;J=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));V=np.exp(-.5j*sum(k))*U
 def vec(h):return np.array([h[i,j] for i,j in pairs])
 def cotton(h):
  R=(r*h+np.outer(q,q)*np.trace(h)-np.outer(q,h@q)-np.outer(h@q,q))/2
  S=R-I*np.trace(R)/4;v=J@S
  return vec(1j*(v+v.T))
 E=np.column_stack([vec(J@h@J.T) for h in globals()['B']])
 L=np.column_stack([vec(.5j*(J@h+(J@h).T)) for h in globals()['B']])
 D=np.column_stack([cotton(h) for h in globals()['B']])
 return 2*U.conj().T@gram@E@U,4*V.conj().T@gram@L@U@gi,8*U.conj().T@gram@D@V
es=[];bs=[];ds=[]
for k in itertools.product(range(N),repeat=3):
 e,b,d=curvature(2*np.pi*np.array(k)/N);es.append(e);bs.append(b);ds.append(d)
ET,BT,DT=terms(es,(6,6)),terms(bs,(6,6)),terms(ds,(6,6))
# Product is exact in the integer Laurent ring, not just cyclic sample.
def convolution(A,B,transpose=False):
 out={}
 for a,X in A:
  for b,Y in B:
   k=tuple(x-y if transpose else x+y for x,y in zip(a,b));M=X@(Y.T if transpose else Y)
   if k not in out:out[k]=np.zeros_like(M)
   out[k]+=M
 return {k:v for k,v in out.items() if np.any(v)}
assert not convolution(ET,G)
assert not convolution(BT,C,True)
P=convolution(ET,BT,True);Q={k:-v for k,v in DT}
assert P.keys()==Q.keys() and all(np.array_equal(v,Q[k]) for k,v in P.items())

# All-size local curvature corrections; exact ranks at fixed periods.
rng=np.random.default_rng(20261202);rows=[]
for l in [4,5]:
 g,c,a,k,e,b=map(lambda x:make(l,x, x[0][1].shape[0],x[0][1].shape[1]),[G,C,A,K,ET,BT])
 assert not np.any(e@g) and not np.any(b@c.T)
 H=null(c,3);P=null(g.T,3);_,_,hp=rref(P.T@H,3);_,_,pp=rref(H.T@P,3);H=H[:,hp];P=P[:,pp];k0=H.T@k@H%3;a0=P.T@a@P%3
 result=dict(L=l,logical_pairs=len(hp),targetK=len(hp)-6,targetA=len(pp))
 for label,mat,base,V,target in [('K',e,k0,H,len(hp)-6),('A',b,a0,P,len(pp))]:
  Q=mat@V%3;pieces=[Q[i::6].T@Q[i::6]%3 for i in range(6)];initial=rref(base,3)[0];best=initial;winner=None
  weights=list(itertools.product(range(3),repeat=6));rng.shuffle(weights)
  for trial,w in enumerate(weights):
   R=(base+sum(v*x for v,x in zip(w,pieces)))%3;rank=rref(R,3)[0]
   if rank>best:best=rank;winner=list(w)
   if best==target:break
  result[label]=dict(initial=initial,best=best,weights=winner,tested=trial+1)
 rows.append(result)
 print(result,flush=True)
print('RESULT '+json.dumps(rows),flush=True)
