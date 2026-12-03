import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from scipy.sparse import diags,eye,kron,csr_matrix
from scipy.sparse.linalg import eigsh
N=8;K0=2*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0)
def haar():
 W=[np.ones(N)/np.sqrt(N)]
 for w in [8,4,2]:
  for i in range(0,N,w):
   v=np.zeros(N);v[i:i+w//2]=1/np.sqrt(w);v[i+w//2:i+w]=-1/np.sqrt(w);W.append(v)
 return np.array(W)
def run(m,mode,d):
 U=np.eye(N) if mode=='site' else haar();K=U@(K0+m*m*np.eye(N))@U.T;freq=np.sqrt(np.diag(K));ds=[d]*N
 def emb(A,i):
  R=csr_matrix([[1.]])
  for j in range(N):R=kron(R,A if i==j else eye(ds[j]),format='csr')
  return R
 qs=[];H=csr_matrix((d**N,d**N),dtype=float)
 for i,w in enumerate(freq):
  a=diags(np.sqrt(np.arange(1,d)),1,shape=(d,d),format='csr');Q=(a+a.T)/np.sqrt(2*w)
  qs.append(emb(Q,i));H+=emb(diags(w*(np.arange(d)+.5),format='csr'),i)
 for i in range(N):
  for j in range(i+1,N):
   if abs(K[i,j])>1e-12:H+=K[i,j]*(qs[i]@qs[j])
 E,V=eigsh(H,k=10,which='SA',tol=1e-10,v0=np.random.default_rng(20261202).normal(size=d**N));ix=np.argsort(E);E=E[ix];V=V[:,ix]
 x=sum(c*q for c,q in zip(U@np.ones(N)/np.sqrt(N),qs));v=x@V[:,0];res=abs(V.T@v)**2
 exact=np.sqrt(m*m+4*np.sin(np.pi*np.arange(N)/N)**2)
 # first moment and variance of spectral measure for first nonzero cosine mode (no diagonalization needed)
 f=np.sqrt(2/N)*np.cos(2*np.pi*np.arange(N)/N);Y=sum(c*q for c,q in zip(U@f,qs));w=Y@V[:,0];w-=V[:,0]*(V[:,0]@w);a=(H@w)-E[0]*w
 wt=w@w;mean=w@a/wt;var=a@a/wt-mean*mean
 return dict(m=m,mode=mode,d=d,ground_error=float(E[0]-exact.sum()/2),gap=float(E[1]-E[0]),gap_exact=m,zero_residue=float(res[1]),zero_exact=1/(2*m),zero_total=float(v@v),k1_weight=float(wt),k1_exact_weight=float(1/(2*exact[1])),k1_mean=float(mean),k1_exact=float(exact[1]),k1_variance=float(var))
rows=[run(m,mode,3) for m in [.25,.05] for mode in ['site','haar']]
print('RESULT '+json.dumps(dict(rows=rows,scope='Eight-site scalar harmonic chain encoded in supplied finite logical registers; global uniform Haar coordinate explicitly separated, local detail couplings retained. No native tensor derivation or causal finite-register theorem.')),flush=True)
