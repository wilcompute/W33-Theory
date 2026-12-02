import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,sympy as s,subprocess,io,json,itertools
ref='c0c3cd34dc636655275faeafed5592b674852454'
path='artifacts/e6_27rep_basis_export/E6_basis_78.npy'
import hashlib
raw=open(path,'rb').read(); sha=hashlib.sha256(raw).hexdigest(); B0=np.load(io.BytesIO(raw)); assert np.all(B0.imag==0) and np.all(B0.real==B0.real.astype(int)); B=B0.real.astype(int)
ids=[j for j,b in enumerate(B) if np.array_equal(b,np.diag(np.diag(b)))]
Y=sum(c*np.diag(B[j]) for c,j in zip([2,4,6,0,3,0],ids))
A=s.Matrix(np.array([np.ones(27,dtype=int)]+[np.diag(B[j]) for j in ids]).T)
assert A.rank()==7
proj=s.eye(27)-A*(A.T*A).inv()*A.T
def integer(v):
 d=s.ilcm(*[x.q for x in v]);return np.array([int(x*d) for x in v],dtype=np.int64)
def rr(M,p=101):
 M=np.array(M,dtype=np.int64)%p;n=0
 for j in range(M.shape[1]):
  u=np.flatnonzero(M[n:,j])
  if not len(u):continue
  i=n+u[0];M[[n,i]]=M[[i,n]];M[n]=M[n]*pow(int(M[n,j]),-1,p)%p
  v=M[:,j].copy();v[n]=0;M=(M-v[:,None]*M[n])%p;n+=1
  if n==len(M):break
 return n
def stab(q=None,n=2):
 cols=[]
 for b in B:
  c=list(b[:,:n].ravel())
  if q is not None:c+=list((b*(q[None,:]-q[:,None])).ravel())
  cols.append(c)
 return 78-rr(np.array(cols).T)
base=stab(Y)
assert base==12
rows=[]
for k in range(2,7):
 q=integer(proj*s.Matrix([int(x)**k for x in Y]));assert np.all(np.array(A.T.tolist(),dtype=np.int64)@q==0)
 for n in [0,1,2]:
  rows.append(dict(power=k,n27=n,stabilizer=stab(q,n),q=q.tolist(),nonzero=bool(np.any(q))))
# Combine generic 650 projected diagonal polynomials, use a single scalar multiplet.
q=integer(proj*s.Matrix([int(y)**2+3*int(y)**3+7*int(y)**4 for y in Y]))
assert stab(q)==12
# show all SM generators of baseline remain by exact rational kernel equality.
C=s.Matrix(np.column_stack([np.r_[b[:,:2].ravel(),(b*(Y[None,:]-Y[:,None])).ravel()] for b in B]).tolist())
K=C.nullspace();assert len(K)==12
D=s.Matrix(np.column_stack([np.r_[b[:,:2].ravel(),(b*(q[None,:]-q[:,None])).ravel()] for b in B]).tolist())
assert all(D*v==s.zeros(D.rows,1) for v in K)
print('RESULT '+json.dumps(dict(basis_sha256=sha,rows=rows,combined_q=q.tolist(),hypercharge=Y.tolist(),combined_stab=12,exact_SM_kernel=True,b0_nonSUSY={'gauge':44,'three_Weyl_27':-6,'real_650':-25,'two_complex_27_pairs':-4,'total':9},scope='Exact Lie stabilizer with supplied real Hermitian 650 tensor and two 27 vectors, local exported basis (SHA256 recorded); not vacuum potential or all physical masses/chirality. One-loop inventory assumes specified nonSUSY field content.' )),flush=True)
