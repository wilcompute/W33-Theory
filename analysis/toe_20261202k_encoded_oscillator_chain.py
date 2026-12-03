import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json,itertools
from scipy.sparse import diags,eye,kron,csr_matrix
from scipy.sparse.linalg import eigsh
N=4
def run(d,m):
 w=np.sqrt(m*m+2);a=diags(np.sqrt(np.arange(1,d)),1,shape=(d,d),format='csr');Q=(a+a.T)/np.sqrt(2*w);P=(a-a.T)/(1j)*np.sqrt(w/2)
 top=diags([0]*(d-1)+[1],format='csr');q2=Q@Q+d/(2*w)*top;p2=(P@P).real+d*w/2*top
 def emb(A,i):
  R=csr_matrix([[1.]])
  for j in range(N):R=kron(R,A if i==j else eye(d),format='csr')
  return R
 qs=[emb(Q,i) for i in range(N)];H=sum(emb((p2+(m*m+2)*q2)/2,i) for i in range(N))-sum(qs[i]@qs[(i+1)%N] for i in range(N))
 k=min(12,d**N-2);e,V=eigsh(H,k=k,which='SA',tol=1e-11,v0=np.random.default_rng(42).normal(size=d**N));idx=np.argsort(e);e=e[idx];V=V[:,idx];om=np.sqrt(m*m+4*np.sin(np.pi*np.arange(N)/N)**2);exact=sorted(sum(np.array(n)*om) for n in itertools.product(range(13),repeat=N))[:k]
 X=sum(qs)/np.sqrt(N);z=X@V[:,0];weights=abs(V.T@z)**2
 return dict(d=d,m=m,ground=float(e[0]),ground_exact=float(om.sum()/2),gap=float(e[1]-e[0]),gap_exact=float(m),max_low_gap_error=float(np.max(abs(e-e[0]-exact))),zero_momentum_residue=float(weights[1]),residue_exact=float(1/(2*m)),zero_momentum_total_weight=float(z@z),retained_spectral_weight=float(weights.sum()))
rows=[run(d,m) for m in [.7,.25] for d in [3,9]]
print('RESULT '+json.dumps(dict(rows=rows,scope='Four periodic oscillator chain, projected exact quadratic Fock matrices encoded in compact logical Weyl pairs, two qutrits per d9 oscillator. Exact CSS preservation by operator expansion, simulated logical chain only. Supplied scalar dispersion; not native spin2 dynamics, physical microscopic gates or continuum proof.')),flush=True)
