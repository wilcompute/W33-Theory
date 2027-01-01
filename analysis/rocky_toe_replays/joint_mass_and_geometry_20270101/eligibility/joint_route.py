"""Actual Fock-space dynamic geometry check on a two-sheet length-six route."""
from native_geometry import *
from scipy.sparse import coo_matrix,csr_matrix,eye,bmat,diags
from scipy.sparse.linalg import eigsh
from pathlib import Path
import json

def parent(twist,h):
 A=np.diag(np.repeat([1.,-1.,1.,-1.,1.,-1.],2))
 for j in range(6):
  for s in range(2):
   a=2*j+s;b=2*((j+1)%6)+(s^twist if j==5 else s)
   A[a,b]=A[b,a]=-h
 return A

def fock(A):
 n=len(A);m=n//2
 states=[sum(1<<i for i in c)for c in it.combinations(range(n),m)];ix={x:i for i,x in enumerate(states)};row=[];col=[];v=[]
 hops=list(zip(*np.nonzero(np.triu(A,1))))
 for i,x in enumerate(states):
  row.append(i);col.append(i);v.append(sum(A[j,j]for j in range(n)if x>>j&1))
  for a,b in hops:
   a=int(a);b=int(b)
   if ((x>>a)^(x>>b))&1:
    y=x^(1<<a)^(1<<b);sign=(-1)**((x&((1<<b)-(1<<(a+1)))).bit_count())
    row.append(ix[y]);col.append(i);v.append(A[a,b]*sign)
 K=coo_matrix((v,(row,col)),shape=(len(states),len(states))).tocsr();assert (K-K.T).nnz==0
 return K,states

def main():
 out=[]
 for h in (.5,1.,4.,40.):
  a,b=parent(0,h),parent(1,h);e0,V0=np.linalg.eigh(a);e1,V1=np.linalg.eigh(b);E0=float(sum(e0[:6]));E1=float(sum(e1[:6]))
  overlap=float(abs(np.linalg.det(V0[:,:6].T@V1[:,:6])))
  assert abs(E0-2*ring_energy(3,1,h))<1e-11 and abs(E1-ring_energy(3,2,h))<1e-11
  A,st=fock(a);B,st2=fock(b);assert st==st2
  x=float(eigsh(A,k=1,which='SA',return_eigenvectors=False)[0]);y=float(eigsh(B,k=1,which='SA',return_eigenvectors=False)[0])
  assert max(abs(x-E0),abs(y-E1))<1e-9
  I=eye(len(st),format='csr');controls=[]
  for J in (.001,.1,1.,10.,100.):
   K=bmat([[A+J/2*I,-J/2*I],[-J/2*I,B+J/2*I]],format='csr')
   vals,W=eigsh(K,k=2,which='SA',tol=1e-11);Psi=W[:,0].reshape(2,-1)
   rho=Psi@Psi.T;prob=float(rho[1,1]);purity=float(np.sum(rho*rho));exact=float(vals[0])
   # Unprojected matter/geometry H bounded by diagonal minimum static energy + same kinetic;
   # restricting to the two true Slater minima is a distinct upper variational bound.
   bare=np.array([[E0+J/2,-J/2],[-J/2,E1+J/2]])
   adiabatic=np.linalg.eigvalsh(bare)[0]
   dressed=np.linalg.eigvalsh(np.array([[E0+J/2,-J*overlap/2],[-J*overlap/2,E1+J/2]]))[0]
   assert adiabatic-1e-8<=exact<=dressed+1e-8
   res=float(np.linalg.norm(K@W[:,0]-exact*W[:,0]))
   assert res<1e-7
   controls.append(dict(J=J,twisted_probability=prob,geometry_purity=purity,joint_energy=exact,
     lower_static_compression=float(adiabatic),upper_Slater_projection=float(dressed),joint_gap=float(vals[1]-vals[0]),residual=res))
  out.append(dict(h=h,untwisted_energy=E0,twisted_energy=E1,twisted_gap=E1-E0,Slater_overlap_magnitude=overlap,
                  fermion_basis_states=len(st),joint_basis_states=2*len(st),controls=controls))
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS joint Fock route',[(a['h'],a['Slater_overlap_magnitude'],a['controls'][2]['geometry_purity'])for a in out])
if __name__=='__main__':main()
