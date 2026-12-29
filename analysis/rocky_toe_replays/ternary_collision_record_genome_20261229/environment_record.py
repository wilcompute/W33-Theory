"""Environment-assistance recovery of the native collision."""
import numpy as np,json
from prior_magic_pair import group
def test(ds):
 g,ad,su,ha,ch=group(ds);n=len(g)
 # uniform arbitrary phases and nonuniform strictly positive arbitrary program
 out=[]
 for flat in (True,False):
  amp=np.ones(n) if flat else np.arange(1,n+1,dtype=float)
  v=amp*np.exp(1j*np.arange(n)**2*.374);v/=np.linalg.norm(v);s0=min(abs(v))
  # K_e acts x -> 2e−x with amplitude psi(x−e).
  K=[];err=0
  for e in range(n):
   A=np.zeros((n,n),complex);S=np.zeros_like(A)
   ix=su[ad[e,e]];A[ix,np.arange(n)]=v[su[:,e]]
   S[ix,np.arange(n)]=1
   B=S.conj().T@A
   C=np.diag(s0/v[su[:,e]])@S.conj().T
   assert np.linalg.svd(C,compute_uv=False).max()<1+1e-12
   err=max(err,float(np.max(abs(C@A-s0*np.eye(n)))))
   K.append(A)
  gram=np.array([[np.trace(A.conj().T@B) for B in K] for A in K])
  assert np.linalg.matrix_rank(gram)==n and np.max(abs(gram-np.eye(n)))<1e-12
  assert err<1e-12
  out.append(dict(group=ds,flat=flat,krausGramRank=int(np.linalg.matrix_rank(gram)),success=float(n*s0*s0),minimumOutcomeLabelsForFlat=(n if flat else None),maxRecoveryError=err))
 return out
if __name__=='__main__':print(json.dumps([x for d in ([3],[5],[9],[3,3]) for x in test(d)],indent=2))
