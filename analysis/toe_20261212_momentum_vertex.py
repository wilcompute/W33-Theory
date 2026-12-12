"""Multi-momentum induced static quartet vertex and anomaly checks.
Exact modular Fourier identity, representation traces; no full spatial SMG proof."""
from itertools import product
from fractions import Fraction as F
import numpy as np
import json
def run():
 # Every bath site has row D of real Wilson Laplacian; rank one
 # zero external mode. Over finite field with primitive fifth root:
 p=101;N=5;z=next(a for a in range(2,p) if pow(a,N,p)==1)
 X=list(product(range(N),repeat=3));V=np.array(X,dtype=np.int64)
 E=np.array([[pow(z,int(k@x)%N,p) for x in V] for k in V],dtype=np.int64)
 ix={v:i for i,v in enumerate(X)}
 D=6*np.eye(len(X),dtype=np.int64)
 for i,x in enumerate(X):
  for j,s in product(range(3),(-1,1)):
   y=list(x);y[j]=(y[j]+s)%N;D[i,ix[tuple(y)]]-=1
 w=np.array([(6-sum(pow(z,k[j]*s%N,p) for j,s in product(range(3),(-1,1))))%p for k in X])
 assert np.array_equal(D@E.T%p,E.T*w%p)
 rng=np.random.default_rng(20261212);checks=0;conserving=0
 for cr in (0,2,4):
  for _ in range(400):
   ids=rng.integers(len(X),size=4).tolist()
   if _%2==0:
    sign=[1]*cr+[-1]*(4-cr)
    ids[-1]=ix[tuple((-sign[-1]*sum((sign[j]*V[ids[j]] for j in range(3)),np.zeros(3,int)))%N)]
   sgn=np.array([1]*cr+[-1]*(4-cr));signed=[ix[tuple((s*V[i])%N)] for s,i in zip(sgn,ids)]
   value=int(np.prod((D@E[signed].T%p),axis=1,dtype=np.int64).sum()%p)
   ok=not np.any((sgn[:,None]*V[ids]).sum(0)%N);conserving+=ok
   expect=int(len(X)*np.prod(w[ids],dtype=np.int64)%p) if ok else 0
   assert value==expect
   checks+=1
 assert w[0]==0 and not (D@np.ones(len(X),int)).any()
 # spinor trace in doubled D5 weight coordinates; exact perturbative
 # gauge anomaly test, not global cobordism or gauged lattice measure.
 W=np.array([v for v in product((-1,1),repeat=5) if v.count(-1)%2==0])
 assert W.shape==(16,5) and not W.sum(0).any() and not np.einsum('ai,aj,ak->ijk',W,W,W).any()
 # SM decomposition (d3,d2,6Y,SU3 cubic anomaly,SU3 Dynkin2T,SU2 Dynkin2T)
 fields=[(3,2,1,1,1,1),(3,1,-4,-1,1,0),(3,1,2,-1,1,0),(1,2,-3,0,0,1),(1,1,6,0,0,0),(1,1,0,0,0,0)]
 A=[sum(a*b*y for a,b,y,c,d,e in fields),sum(a*b*y**3 for a,b,y,c,d,e in fields),
   sum(b*c for a,b,y,c,d,e in fields),sum(b*y*d for a,b,y,c,d,e in fields),sum(a*y*e for a,b,y,c,d,e in fields)]
 assert A==[0]*5
 doublets=sum(a for a,b,*_ in fields if b==2);assert doublets==4
 low=[]
 for k in (.1,.05,.025,.0125):
  s=1-np.cos(k);low.append(dict(k=k,vertex_ratio=float(s**4/k**8)))
 return dict(exact_fourier_checks=checks,conserving_checks=conserving,primitive_root=z,prime=p,
  zero_momentum_vertex=0,low_momentum_vertex_power=8,low_momentum_ratio=low,
  spin10_weight_cubic_trace_zero=True,SM_anomalies=A,SU2_doublets=doublets,spin_Z4_16_mod16=0,
  scope='leading static fourth-order induced local bath vertex after linked cancellation; no kinetic energy denominator treatment, multi-cell thermodynamic gap or full anomaly matching')
if __name__=='__main__':print(json.dumps(run(),indent=2))
