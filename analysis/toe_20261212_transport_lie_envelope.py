"""Exact transport Lie-closure and fixed-stencil Jacobi obstruction.
One spatial dimension, not full 3+1 ADM."""
import json
from itertools import product
import numpy as np
from toe_20261212_exceptional_observability import modular_rank
def run():
 rows=[]
 for n in (4,5,8,12,16):
  def E(i,j):
   X=np.zeros((n,n),dtype=np.int64);X[i,j]=1;X[i,i]-=1;return X
  M={(i,(i+1)%n):E(i,(i+1)%n) for i in range(n)}
  for distance in range(2,n):
   for i in range(n):
    j=(i+distance-1)%n;k=(j+1)%n
    A=M[i,j];B=M[j,k];C=A@B-B@A+A
    assert np.array_equal(C,E(i,k))
    M[i,k]=C
  assert len(M)==n*(n-1)
  A=np.array([v.ravel() for v in M.values()])
  assert modular_rank(A)==n*(n-1)
  assert not np.array([v.sum(1) for v in M.values()]).any()
  rows.append(dict(n=n,local_generators=n,Lie_closure_dimension=n*(n-1),max_directed_range=n-1))
 # For the scalar Fourier transport bracket, ad_0 eigenvalue d(k).
 # Jacobi(0,k,l) -> (d(k+l)-d(k)-d(l))*(d(l)-d(k))=0.
 # For radius R, Laurent bidegree <=2R, so N>4R forces polynomial identity.
 # Laurent ring domain => d constant OR d multiplicative-additive identity,
 # both yield zero odd d. Test exact forward stencil modulo prime.
 tests=[]
 for n,p,z in [(5,101,36),(7,113,16),(9,109,3),(13,131,2)]:
  z=next(a for a in range(2,p) if pow(a,n,p)==1 and all(pow(a,j,p)!=1 for j in range(1,n)))
  d=np.array([(pow(z,k,p)-1)%p for k in range(n)])
  f=[int((d[(k+l)%n]-d[k]-d[l])*(d[l]-d[k])%p) for k,l in product(range(n),repeat=2)]
  assert any(f);tests.append(dict(n=n,prime=p,primitive_root=z,nonzero_Jacobi_triplets=sum(v!=0 for v in f)))
 # Low momentum centered/staggered comparator Jacobi defect decays but is not zero.
 conv=[]
 for n in (32,64,128,256):
  h=2*np.pi/n;d=lambda k:np.sin(k*h)/h
  defects=[abs((d(k+l)-d(k)-d(l))*(d(l)-d(k))) for k,l in product(range(-3,4),repeat=2)]
  conv.append(dict(n=n,max_lowmode_defect=max(defects)))
 return dict(rows=rows,modular_tests=tests,centered_lowmode_convergence=conv,
  scope='exact closure for row-sum-zero matrix transport; no-go for scalar difference-symbol bracket with fixed R and N>4R; not a no-go for arbitrary local nonlinear gravity or field-dependent frame algebra')
if __name__=='__main__':print(json.dumps(run(),indent=2))
