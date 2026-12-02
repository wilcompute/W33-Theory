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
rows=[]
for L in [2,3,4,5]:
 A=make(L,G,6,3);B=make(L,C,1,6);assert not np.any(B@A)
 for p in [3,5]:
  rx=rref(A.T,p)[0];rz=rref(B,p)[0];n=A.shape[0];k=n-rx-rz
  dx,x=distance12(B,A.T,p);dz,z=distance12(A.T,B,p)
  row=dict(L=L,p=p,n=n,rankX=rx,rankZ=rz,k=k,expected_semisimple=2*(L**3-1)+6,logical_X_weight_le2=dx,logical_Z_weight_le2=dz,witnessX=x,witnessZ=z)
  rows.append(row);print('CONTROL',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,G=[[list(k),a.tolist()] for k,a in G],C=[[list(k),a.tolist()] for k,a in C],scope='Exact commuting CSS displacement and scalar-curvature checks on staggered cubic lattice. Integer stencil via FFT reconstruction, checked integer C G=0. No Hamiltonian or continuum graviton spectrum; null constant modes retained.' )),flush=True)
