"""Does kinetic exchange energy favor live native orientation sectors?
Numerical spectral extrema bracketed by Collatz--Wielandt."""
import numpy as np,json
from collections import deque
from scipy.sparse import csr_matrix
N=6**7;P=6**np.arange(7);x=np.arange(N,dtype=np.int64);p=(x[:,None]//P)%6
base=(1,3,2,6,4,5);edges=[(i,j) for i in range(7) for j in range(i+1,7)]
def bounds(A,iterations=500):
 if A.shape[0]==0:return None
 # (I+A) positive power iterate; exact real-arithmetic CW upper+Rayleigh lower.
 v=np.ones(A.shape[0]);upper=float('inf')
 for i in range(iterations):
  y=A@v
  upper=min(upper,float(np.max(y/v)))
  # avoid underflow in isolated components; clipping retains positivity.
  v=np.maximum((v+y)/np.max(v+y),1e-200)
 lo=float(v@(A@v)/(v@v))
 return {'lower_rayleigh':lo,'upper_collatz':upper,'gap':upper-lo,'iterations':iterations}
def run(mask):
 L=[[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
 inv=[{j:k for k,j in enumerate(row)} for row in L]
 src=[];dst=[];out=np.zeros(N,np.int8)
 for i,j in edges:
  a,b=inv[i][j],inv[j][i];idx=np.flatnonzero((p[:,i]==a)&(p[:,j]==b));out[idx]+=1;src.extend(idx.tolist());dst.extend((idx+P[i]*(1 if a<5 else -5)+P[j]*(1 if b<5 else -5)).tolist())
 G=csr_matrix((np.ones(len(src),np.int8),(src,dst)),shape=(N,N));R=G.T.tocsr();A=(G+R).astype(float)
 dead=np.zeros(N,bool);roots=np.flatnonzero(out==0);dead[roots]=True;q=deque(roots.tolist())
 while q:
  z=q.popleft()
  for k in R.indices[R.indptr[z]:R.indptr[z+1]]:
   if not dead[k]:dead[k]=True;q.append(int(k))
 live=np.flatnonzero(~dead);ds=np.flatnonzero(dead);assert A[live][:,ds].nnz==0
 return {'mask':mask,'live':len(live),'dead':len(ds),'live_kinetic_radius':bounds(A[live][:,live]),'dead_kinetic_radius':bounds(A[ds][:,ds])}
print(json.dumps([run(m) for m in [0,1,3,7,11]],indent=2))
