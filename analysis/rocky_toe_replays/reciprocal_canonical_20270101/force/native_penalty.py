"""Native central three-cycle penalty spectral syndrome decomposition and exact force response."""
import math,json
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.linalg import svd,eigh
import h27base as h

def share():
 # Ordered pairs of distinct transpositions sharing exactly one center.
 # Encode row-count orbits base12, precompute changes of all ordered triples.
 w=[12**i for i in range(16)]
 idx={sum(a*b for a,b in zip(z,w)):i for i,z in enumerate(h.A)}
 ds={}
 for l in range(16):
  for m in range(16):
   for n in range(16):
    a,b,c=list(h.B[l]),list(h.B[m]),list(h.B[n])
    a[0],b[0]=b[0],a[0];a[1],c[1]=c[1],a[1]
    ds[l,m,n]=w[h.ixB[tuple(a)]]+w[h.ixB[tuple(b)]]+w[h.ixB[tuple(c)]]-w[l]-w[m]-w[n]
 rows=[];cols=[];data=[]
 for i,a in enumerate(h.A):
  non=[j for j,k in enumerate(a) if k];code=sum(v*q for v,q in zip(a,w));cnt=Counter()
  for l in non:
   for m in non:
    c=a[l]*(a[m]-(l==m))
    if not c:continue
    for n in non:
     z=c*(a[n]-(n==m)-(n==l))
     if z:cnt[idx[code+ds[l,m,n]]]+=z
  assert sum(cnt.values())==11*10*9
  for j,z in cnt.items():
   q=z*h.N[i];assert q%h.N[j]==0
   rows.append(j);cols.append(i);data.append(q//h.N[j])
 return coo_matrix((data,(rows,cols)),shape=(len(h.A),len(h.A)),dtype=np.int64).tocsr()

def basis(p):
 rng=np.random.default_rng(2527);Y=rng.integers(0,p,(len(h.A),32),dtype=np.int64)
 for D,Q in h.DQs:
  for k in range(5,0,-1):Y=(Y-pow(k*(k+2),-1,p)*(Q@Y%p))%p
 c=h.pivotrows(Y.T,p);Y=Y[:,c];r=h.pivotrows(Y,p);assert len(r)==27
 Y=Y@h.inv(Y[r],p)%p
 return Y,r

def modular_certificate(S,p,candidates):
 Y,r=basis(p)
 def comp(M):
  W=M@Y%p;X=W[r];assert not np.any((Y@X-W)%p);return X
 A,B=comp(h.Ms[0]),comp(S)
 assert np.array_equal(A@B%p,B@A%p)
 # A and B are diagonal scalar on each rational multiplicity-one constituent.
 # Eigenvalues integers (integral matrices preserving rational code).
 # Z=A+111B unique code of the pair and |Z|<=55+111*990< p/2.
 Z=(A+111*B)%p;n=len(Z);I=np.eye(n,dtype=np.int64);Q=I.copy()
 coeff=[1]
 for k in range(1,n+1):
  X=Z@Q%p;c=(-int(np.trace(X))*pow(k,-1,p))%p;Q=(X+c*I)%p;coeff.append(c)
 assert not np.any(Q)
 pol=[1]
 for c,s in candidates:
  z=(c+111*s)%p;pol=[(a-z*b)%p for a,b in zip(pol+[0],[0]+pol)]
 assert coeff==pol
 return dict(prime=p,all_27_joint_eigenpairs_certified=True)
def main():
 S=share()
 # Joint numerical diagonalization identifies candidate integer eigenpairs.
 sqrtN=np.sqrt(np.array(h.N));M1=diags(sqrtN);M2=diags(1/sqrtN)
 rng=np.random.default_rng(2527);Y=rng.normal(size=(len(h.A),35))
 for D,Q in h.DQs:
  H=M1@Q@M2
  for k in range(5,0,-1):Y-=H@Y/(k*(k+2))
 V,s,_=svd(Y,full_matrices=False);V=V[:,:27]
 C=V.T@(M1@h.Ms[0]@M2@V);S27=V.T@(M1@S@M2@V)
 assert np.linalg.norm(S27@C-C@S27)<1e-7
 z,B=eigh(C+111*S27)
 ce=np.diag(B.T@C@B);se=np.diag(B.T@S27@B)
 candidates=list(zip(map(int,np.rint(ce)),map(int,np.rint(se))))
 assert max(np.max(abs(ce-np.rint(ce))),np.max(abs(se-np.rint(se))))<1e-7
 # Native central class gaps from contents squares.
 def gap(lam):
  return 1-F(sum((j-i)**2 for i,n in enumerate(lam) for j in range(n))-55,330)
 g10,g44=gap((10,1)),gap((9,2))
 assert (g10,g44)==(F(3,10),F(6,11))
 # Same-replica Gram under each syndrome-energy projector, computed by characters.
 # Central e=f counts 1, shared count18, disjoint count36.
 mean=F(h.char((2,)+(1,)*9),132);c3=F(h.char((3,)+(1,)*8),132);c22=F(h.char((2,2)+(1,)*7),132)
 self10=F(2,11)+18*F(7,99)*c3-36*F(4,99)*c22
 self44=1-mean*mean-self10
 out=[]
 for c,s in sorted(candidates):
  G10=(2*F(c)+F(s)-F(1600,11))/495
  G44=F(c,55)-mean*mean-G10
  assert abs(G10)<=self10 and abs(G44)<=self44
  vals=dict(C=c,shared=S if False else s,G10=str(G10),G44=str(G44),native_cross_susceptibility=str(-2*(G10/g10+G44/g44)),native_cross_QGT=str(G10/g10**2+G44/g44**2),native_cross_inertia=str(2*(G10/g10**3+G44/g44**3)))
  out.append(vals)
 cert=[modular_certificate(S,p,candidates) for p in [1000003,1000033]]
 res=dict(native_3cycle_gaps=[str(g10),str(g44)],single_error_mean=str(mean),single_error_spectral_gram=[str(self10),str(self44)],
  native_single_error_susceptibility=str(-2*(self10/g10+self44/g44)),certificates=cert,actual_shared_operator_nnz=S.nnz,channels=out)
 print(json.dumps(res,indent=2));open('native_penalty.json','w').write(json.dumps(res,indent=2)+'\n')
if __name__=='__main__':main()
