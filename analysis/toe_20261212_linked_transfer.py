"""Exact linked fourth-order transfer for two independent quartet baths
coupled to overlapping linear combinations of two probe cells.
All 65536 Fock states represented sparsely, integer scaled resolvents."""
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,kron,eye
from fractions import Fraction as F
from itertools import product
import json
def clean(X):
 X=X.tocsr();X.eliminate_zeros();return X
def mul(A,B):
 # conservative absolute integer row-sum bound on each matrix product.
 ma=int(np.max(np.asarray(abs(A).sum(axis=1))))
 mb=int(np.max(abs(B.data))) if B.nnz else 0
 assert ma*mb<2**63
 return clean(A@B)
def run():
 n=65536;I=eye(256,dtype=np.int64,format='csr')
 P=np.zeros((3,16,16),dtype=np.int64)
 # twice each one-cell spectral projector (energies 0,1,8/7)
 P[0][0,0]=P[0][15,15]=P[0][0,15]=P[0][15,0]=1
 for j in range(16):
  if j.bit_count()%2:P[1,j,j]=2
  elif j not in (0,15):P[2,j,j]=2
 P[2][0,0]=P[2][15,15]=1;P[2][0,15]=P[2][15,0]=-1
 assert np.array_equal(P.sum(0),2*np.eye(16,dtype=int))
 es=[F(0),F(1),F(8,7)];den=960
 R=np.zeros((256,256),dtype=np.int64)
 for i,j in product(range(3),repeat=2):
  if i+j:
   v=F(den,4)/(es[i]+es[j]);assert v.denominator==1
   R+=int(v)*np.kron(P[i],P[j])
 R=kron(csr_matrix(R),I,format='csr')
 x=np.arange(256,dtype=np.int64)
 U=coo_matrix((np.ones(1024,dtype=np.int64),(np.concatenate([x+(a<<8)+(b<<12) for a,b in product((0,15),repeat=2)]),np.tile(x,4))),shape=(n,256)).tocsr()
 assert not clean(R@U).nnz
 m=np.arange(n,dtype=np.int64)
 parity=np.array([i.bit_count()%2 for i in range(n)],dtype=np.int64)
 def hop(D):
  rr=[];cc=[];vv=[]
  for a,b in product(range(2),repeat=2):
   if not D[a,b]:continue
   for f in range(4):
    i=4*b+f;j=8+4*a+f
    v=m[((m>>i)^(m>>j))&1!=0]
    rr.append(v^((1<<i)|(1<<j)));cc.append(v)
    vv.append(D[a,b]*(1-2*parity[v&((1<<j)-(1<<(i+1)))]))
  return coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(n,n)).tocsr()
 def eff(D):
  T=hop(D);V=mul(T,U);W=mul(R,V)
  s=mul(V.T,W).toarray();r=mul(W.T,W).toarray()
  assert np.array_equal(s,s[0,0]*np.eye(256,dtype=np.int64))
  assert np.array_equal(r,r[0,0]*np.eye(256,dtype=np.int64))
  Y=mul(T,W);Z=mul(R,Y)
  X=mul(Y.T,Z).toarray()
  # denominator 16*den^3; exact integer bound on final subtraction
  sr=int(s[0,0])*int(r[0,0])
  assert abs(sr)+4*int(np.max(abs(X)))<2**63
  M=sr*np.eye(256,dtype=np.int64)-4*X
  assert np.array_equal(M,M.T)
  return M
 rows=[]
 for D in (np.array([[2,-1],[-1,2]]),np.array([[1,-1],[-1,1]]),np.array([[1,2],[3,-1]])):
  A=eff(D);B=eff(D*np.array([[1],[0]]))+eff(D*np.array([[0],[1]]))
  assert int(np.max(abs(A)))+int(np.max(abs(B)))<2**63
  C=A-B
  assert np.array_equal(C,C[0,0]*np.eye(256,dtype=np.int64))
  e=np.linalg.eigvalsh(A.astype(float)/(16*den**3))
  rows.append(dict(hopping=D.tolist(),cross_scalar=str(F(int(C[0,0]),16*den**3)),exact_nonscalar_linked_residual=0,rank=int(np.linalg.matrix_rank(D)),lowest_energy=float(e[0]),ground_degeneracy=int(sum(abs(e-e[0])<1e-7)),gap=float(next(z-e[0] for z in e if z-e[0]>1e-7))))
 assert rows[1]['ground_degeneracy']==16
 return dict(rows=rows,scope='exact integer fourth-order connected cancellation for two four-flavor baths with overlapping probe modes; no full 32-mode multi-cell diagonalization')
if __name__=='__main__':print(json.dumps(run(),indent=2))
