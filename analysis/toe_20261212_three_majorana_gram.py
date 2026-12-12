"""Three-insertion Majorana Gram of actual strong Spin11 singlet.
Constructed exactly from audited two-insertion Gram and PH/reality."""
import inspect,json
from itertools import combinations
from collections import defaultdict,Counter
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,eye,bmat
import toe_20261212_spin11_induced as old

def gram4():
 src=inspect.getsource(old.run)
 a=src.index('    # Adjoint action')
 b=src.index('    # Transform O_N')
 c=src.index('    X=mul(mul(U.conj().T,chi),U)')
 body=src[:a]+'    Id=eye(dim,dtype=complex,format="csr")\n'+src[b:c]+'''    X=mul(mul(U.conj().T,H),U)
    return X,pN
'''
 ns=dict(vars(old));exec(compile(body.replace('def run():','def extract():',1),'<strong Gram>','exec'),ns)
 X,p=ns['extract']()
 # i gamma_i gamma_j are Hermitian unitaries.
 assert np.array_equal(X.diagonal(),3680*np.ones(len(p)))
 assert np.all(X.data.imag==0)
 out={}
 for i,j in zip(*X.nonzero()):
  a,b=p[i];c,d=p[j]
  if i==j:continue
  z=(a,b,c,d);assert len(set(z))==4
  key=tuple(sorted(z));s=(-1)**sum(x>y for t,x in enumerate(z) for y in z[t+1:])
  # <L_ij L_kl>=-<gamma_i gamma_j gamma_k gamma_l>
  v=-s*int(X[i,j].real)
  if key in out:assert out[key]==v
  out[key]=v
 assert all(sum(i>=32 for i in k)%2==0 for k in out)
 return out

def run():
 coeff=gram4()
 P=list(combinations(range(64),3));ix={v:i for i,v in enumerate(P)};n=len(P)
 # scaled Gram <gamma_triple† gamma_triple>; triple adjoint sign -.
 rr=list(range(n));cc=rr.copy();vv=[3680]*n
 for key,v in coeff.items():
  for k in range(64):
   if k in key:continue
   for a,b in combinations(key,2):
    x=tuple(sorted((a,b,k)));y=tuple(sorted(tuple(z for z in key if z not in (a,b))+(k,)))
    w=x+y
    sg=(-1)**sum(s>t for i,s in enumerate(w) for t in w[i+1:])
    rr.append(ix[x]);cc.append(ix[y]);vv.append(-sg*v)
 G=coo_matrix((vv,(rr,cc)),shape=(n,n),dtype=np.int64).tocsr()
 assert (G-G.T).nnz==0 and G.diagonal().sum()==3680*n
 # Singles and triples share only when disjoint (quartic expectations).
 rr=[];cc=[];vv=[]
 for key,v in coeff.items():
  for i,k in enumerate(key):
   t=tuple(x for x in key if x!=k)
   rr.append(k);cc.append(ix[t]);vv.append((-1)**i*v)
 C=coo_matrix((vv,(rr,cc)),shape=(64,n),dtype=np.int64).tocsr()
 H=bmat([[3680*eye(64,dtype=np.int64),C],[C.T,G]],format='csr')
 # Schur complement removes single-insertion components exactly.
 K=3680*G-C.T@C;K.eliminate_zeros()
 assert (K-K.T).nnz==0
 # trace and purity exact, PSD checked via sampled submatrices.
 rng=np.random.default_rng(412)
 for _ in range(20):
  z=rng.choice(n,128,replace=False);assert np.linalg.eigvalsh(K[z,:][:,z].toarray().astype(float)).min()>-1e-6
 tr=int(K.diagonal().sum());tr2=sum(int(v)**2 for v in K.data)
 # rank lower bound from Cauchy-Schwarz on positive spectrum.
 from fractions import Fraction as F
 r=F(tr*tr,tr2)
 return dict(quartic_correlations=len(coeff),quartic_value_histogram=dict(Counter(coeff.values())),
  triple_dimension=n,full_odd_gram_dimension=n+64,gram_nonzeros=H.nnz,
  irreducible_triple_gram_nonzeros=K.nnz,trace_scaled=tr,trace_squared_scaled=tr2,
  triple_rank_lower=(r.numerator+r.denominator-1)//r.denominator,
  scope='exact static three-insertion Gram for strong Spin11 point from real PH ground and prior 2-RDM; no three-insertion dynamical inverse yet')
if __name__=='__main__':print(json.dumps(run(),indent=2))
