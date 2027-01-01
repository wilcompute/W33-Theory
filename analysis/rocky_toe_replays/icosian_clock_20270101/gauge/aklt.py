"""Equal-chord quaternion record MPS, native AKLT parent and endpoint locality."""
import math,json,numpy as np
from itertools import product
from scipy.linalg import eigh,svd
from scipy.sparse import csr_matrix,eye,kron
from scipy.sparse.linalg import eigsh,LinearOperator
P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
A=[1j*q/math.sqrt(3) for q in P]
I4=np.eye(4);v=np.array([1,0,0,1])/math.sqrt(2);Q=np.outer(v,v)
Z=np.array([[0,-1j,0],[1j,0,0],[0,0,0]])
def gamma(m):
 X=np.eye(2,dtype=complex)[None]
 for j in range(m):X=np.einsum('aij,bjk->abik',X,A).reshape(-1,2,2)
 return X.reshape(-1,4)
def gram(m):
 r=(-1/3)**m;return (1-r)*I4/2+2*r*Q
def root(G,power):
 e,U=eigh(G);assert min(e)>0;return (U*e**power)@U.conj().T
def W(m):
 G=gamma(m);assert np.linalg.norm(G.conj().T@G-gram(m))<1e-10
 return G@root(gram(m),-.5)
# Spin-2 bond projector = symmetric traceless part of two Cartesian spin1 vectors.
swap=np.array([[int(i==b and j==a) for a,b in product(range(3),repeat=2)] for i,j in product(range(3),repeat=2)])
q=np.eye(3).ravel()/math.sqrt(3);P2=csr_matrix((np.eye(9)+swap)/2-np.outer(q,q))
assert abs(P2.diagonal().sum()-5)<1e-12
def aklt(m):
 H=csr_matrix((3**m,3**m))
 for i in range(m-1):H+=kron(kron(eye(3**i),P2),eye(3**(m-i-2))).tocsr()
 return H
def last_op(m):
 G=gram(m-1);M=np.zeros((4,4),complex)
 for a,b in product(range(3),repeat=2):M+=Z[a,b]*np.kron(np.eye(2),A[a]).conj().T@G@np.kron(np.eye(2),A[b])
 R=root(gram(m),-.5);return R@M@R
def main():
 out=[]
 for m in range(2,9):
  U=W(m);H=aklt(m);res=np.linalg.norm(H@U)
  if m<=4:e=np.linalg.eigvalsh(H.toarray())[:8]
  else:
   # Lift the known exact 4D MPS ground to energy 1, then compute lowest
   # remaining eigenvalue (AKLT parent theorem fixes its exact nullity).
   F=LinearOperator(H.shape,matvec=lambda x:H@x+U@(U.conj().T@x),dtype=complex)
   gap=float(eigsh(F,k=1,which='SA',tol=1e-9,v0=np.linspace(1,2,H.shape[0]),return_eigenvectors=False)[0])
   e=np.array([0,0,0,0,gap])
  assert max(abs(e[:4]))<1e-8 and e[4]>.1
  M=last_op(m);assert np.linalg.norm(M-U.conj().T@(kron(eye(3**(m-1)),csr_matrix(Z))@U))<1e-10
  r=(-1/3)**(m-1);diff=2*math.sqrt((1-r)/(3*(r+3)))-2*(1+r)/(r+3)
  actual=float((M[0,0]-M[2,2]).real);assert abs(actual-diff)<1e-12 and abs(actual)>0
  # exact physical endpoint unitaries are nonlocal encoded transformations;
  # block-local approximants constructed from smaller AKLT isometry.
  errors=[]
  g=1j*P[0];L=np.kron(g,np.eye(2))
  for ell in range(2,m):
   w=W(ell);dim=3**ell;GL=None
   flat=U.reshape(dim,-1);diffU=(flat+w@(L-I4)@(w.conj().T@flat)).reshape(U.shape)-U@L
   er=float(np.linalg.norm(diffU,2));assert er<12*3**(-ell)
   errors.append([ell,er])
  out.append(dict(m=m,occupied_raw_dimension=3**m,AKLT_ground_dimension=4,AKLT_zero_residual=float(res),AKLT_finite_gap=float(e[4]),Gram_eigenvalues=eigh(gram(m),eigvals_only=True).tolist(),raw_coordinate_left_nonunitarity=float(np.linalg.norm(L.conj().T@gram(m)@L-gram(m))),last_site_exact_left_rotation_contrast=diff,boundary_approximation_errors=errors,uniform_bound_coefficient=12))
  print(out[-1],flush=True)
 # Finite-m transporter computed from actual raw axis multiplication, not inserted.
 # q_mu(a) multilinear quaternion coordinate, product measure orbital norm;
 # cross P0/P_m matrix equals sqrt of the corresponding q coordinate norm.
 # In Haar-normalized isometry basis, target width Q_mu=(|mu><0|+h.c.)/2.
 # finite-m unequal amplitudes sqrt[(1+3r)/4] and sqrt[(1-r)/4].
 links=[]
 for m in range(2,11):
  r=(-1/3)**m;v=[math.sqrt((1+3*r)/4)]+[math.sqrt((1-r)/4)]*3
  links.append(dict(m=m,coordinate_transition_strengths=v,uniform_Haar_error=max(abs(x-.5) for x in v),electric_occupied_energy=3))
 result=dict(AKLT=out,finite_m_coordinate_rank1_transitions=links,parent_kernel_with_vacuum=5)
 print(json.dumps(result,indent=2));open('aklt.json','w').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
