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
def distance12(S,T,p):
 r,R,pv=rref(T,p)
 def logical(v):
  for a,j in zip(R,pv):v=(v-v[j]*a)%p
  return bool(np.any(v))
 # S checks commutation, T are same-type stabilizers.
 groups={};n=S.shape[1]
 for i in range(n):
  a=S[:,i]%p
  for b in range(1,p):
   v=np.zeros(n,dtype=np.int64);v[i]=b
   if not np.any(a):
    if logical(v):return 1,[i,b]
   else:
    key=bytes((b*a%p).astype(np.uint8));opp=bytes((-b*a%p).astype(np.uint8))
    for j,c in groups.get(opp,[]):
     if j!=i:
      w=v.copy();w[j]=c
      if logical(w):return 2,[j,c,i,b]
    groups.setdefault(key,[]).append((i,b))
 return None,[]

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
rows=[]
for L in [2,4,5]:
 A=make(L,G,6,3);C0=make(L,C,1,6);E=make(L,ET,6,6);M=make(L,BT,6,6);D=make(L,DT,6,6)
 assert not np.any(E@A) and not np.any(M@C0.T) and np.array_equal(E@M.T,-D)
 # Z^E rows and X^M rows commute with both stabilizer families.
 p=3;re=rref(E,p)[0];rb=rref(M,p)[0];rd=rref(D,p)[0]
 rx=rref(A.T,p)[0];rz=rref(C0,p)[0];k=6*L**3-rx-rz
 e_log=rref(np.vstack([E,C0]),p)[0]-rz;b_log=rref(np.vstack([M,A.T]),p)[0]-rx
 row=dict(L=L,code_logicals=k,curvature_pairs=rd,curvature_Z_logical_rank=e_log,curvature_X_logical_rank=b_log,unseen_logical_pairs=k-rd,max_E_weight=int(max(np.count_nonzero(E%p,axis=1))),max_B_weight=int(max(np.count_nonzero(M%p,axis=1))))
 rows.append(row);print('CONTROL',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,stencil_offsets=[len(ET),len(BT),len(DT)],integer_Laurent_identity=True,scope='Exact local integer Laurent identities E G=0, B C^*=0, E B^*=-D; modular canonical CSS code curvature algebra. Real-field linear gravity kinematics, finite code not a Hamiltonian or physical emergent graviton.')),flush=True)
