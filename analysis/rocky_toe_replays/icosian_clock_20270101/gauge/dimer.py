"""Exact local endpoint link parent with explicit virtual axis spinors and occupancy."""
import numpy as np,math,json
from itertools import product
from scipy.sparse import csr_matrix,eye,kron
from scipy.linalg import eigvalsh,svd
from aklt import P,W
s=np.array([0,1,-1,0],complex)/math.sqrt(2);sing=np.outer(s,s.conj())
eps=np.array([[0,1],[-1,0]],complex)
T=np.column_stack([(p@eps).ravel()/math.sqrt(2) for p in P]);assert np.linalg.norm(T.conj().T@T-np.eye(3))<1e-12
assert np.linalg.norm(T@T.conj().T-(np.eye(4)-sing))<1e-12
n=np.diag([0,1,1,1,1]);I=np.eye(5)
match=np.kron(n,I)+np.kron(I,n)-2*np.kron(n,n)
# occupied-occupied virtual sequence (left_i,right_i,left_j,right_j);
# bond acts only on the middle pair. Outside occupancy block it is zero.
bond=np.zeros((25,25),complex)
occ=[5*i+j for i in range(1,5) for j in range(1,5)]
bond[np.ix_(occ,occ)]=np.kron(np.kron(np.eye(2),np.eye(4)-sing),np.eye(2))
h=csr_matrix(match+bond)
def op_site(A,i,m):return kron(kron(eye(5**i),csr_matrix(A)),eye(5**(m-i-1))).tocsr()
def ground(m):
 D=np.zeros((5**m,5),complex);D[0,0]=1
 for left,right in product(range(2),repeat=2):
  for p in product(range(4),repeat=m-1):
   # p gives each internal bond pair (right_i,left_(i+1))
   amp=math.prod(s[k] for k in p)
   if not amp:continue
   sites=[]
   for j in range(m):
    l=left if j==0 else p[j-1]%2
    r=right if j==m-1 else p[j]//2
    sites.append(1+2*l+r)
   x=0
   for a in sites:x=x*5+a
   D[x,1+2*left+right]=amp
 assert np.linalg.norm(D.conj().T@D-np.eye(5))<1e-12
 return D
def main():
 out=[]
 for m in range(2,5):
  D=ground(m);H=csr_matrix((5**m,5**m),dtype=complex)
  terms=[]
  for i in range(m-1):
   z=kron(kron(eye(5**i),h),eye(5**(m-i-2))).tocsr();terms.append(z);H+=z
  assert all(np.linalg.norm((a@b-b@a).data)<1e-12 for a in terms for b in terms)
  e=eigvalsh(H.toarray()) if m<5 else None
  assert max(abs(e[:5]))<1e-10 and e[5]>1-1e-9
  g=1j*P[0];L=np.eye(5,dtype=complex);R=L.copy();L[1:,1:]=np.kron(g,np.eye(2));R[1:,1:]=np.kron(np.eye(2),g.conj())
  LL=op_site(L,0,m);RR=op_site(R,m-1,m)
  predL=L;predR=R
  assert np.linalg.norm(LL@D-D@predL)<1e-12 and np.linalg.norm(RR@D-D@predR)<1e-12
  assert np.linalg.norm((LL@H-H@LL).data)<1e-12 and np.linalg.norm((RR@H-H@RR).data)<1e-12
  # Triplet projection of the occupied dimer is exactly AKLT ground space.
  dim=3**m
  # reshape occupied columns into 5^m then select occupied indices on all sites
  occidx=[]
  for p in product(range(1,5),repeat=m):
   q=0
   for a in p:q=5*q+a
   occidx.append(q)
  F=D[occidx,1:];M=T.conj().T
  for _ in range(m-1):M=np.kron(M,T.conj().T)
  F=M@F;u,sig,_=svd(F,full_matrices=False)
  assert min(sig)>0 and np.linalg.norm((np.eye(dim)-W(m)@W(m).conj().T)@u)<1e-10
  # raw rotor electric operator on deprojected occupied spinor pairs
  R0=np.zeros((5,5));R0[1:,1:]=(2*(np.eye(4)-sing)).real
  E=sum((3/(2*m))*op_site(R0,i,m) for i in range(m))
  EE=D.conj().T@(E@D);assert np.linalg.norm(EE-np.diag([0,2.25,2.25,2.25,2.25]))<1e-12
  out.append(dict(m=m,physical_dimension=5**m,ground_dimension=5,exact_gap=float(e[5]),parent_zero_residual=float(np.linalg.norm(H@D)),endpoint_action_residual=float(max(np.linalg.norm(LL@D-D@predL),np.linalg.norm(RR@D-D@predR))),triplet_projection_AKLT_subspace_residual=float(np.linalg.norm((np.eye(dim)-W(m)@W(m).conj().T)@u)),raw_rotor_projected_occupied_energy=2.25,raw_rotor_leakage=float(np.linalg.norm(E@D-D@EE)),occupancy_energy_occupied=3))
 print(json.dumps(out,indent=2));open('dimer.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
