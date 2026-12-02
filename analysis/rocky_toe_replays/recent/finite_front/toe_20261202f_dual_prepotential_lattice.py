import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json,itertools
from scipy.linalg import null_space,eigvalsh
B=[];ij=[]
for i in range(3):
 for j in range(i,3):
  h=np.zeros((3,3));h[i,j]=h[j,i]=1 if i==j else 1/np.sqrt(2);B.append(h);ij.append((i,j))
B=np.array(B)
def vec(h):return np.einsum('aij,ij->a',B,h)
def matrices(k):
 q=2*np.sin(np.array(k)/2);r=q@q;I=np.eye(3);P=r*I-np.outer(q,q)
 x,y,z=q;C=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
 def cotton(h):
  v=h@q;R=(r*h+np.outer(q,q)*np.trace(h)-np.outer(q,v)-np.outer(v,q))/2
  S=R-I*np.trace(R)/4;D=C@S
  return 1j*(D+D.T)
 K=np.column_stack([vec(P@h@P-P*np.trace(P@h)/2) for h in B])
 D=np.column_stack([vec(cotton(h)) for h in B])
 G=np.column_stack([vec(np.outer(q,v)+np.outer(v,q)) for v in I]+[vec(I)])
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in ij])))
 V=np.exp(-.5j*sum(k))*U
 return q,K,D,G,U,V
rng=np.random.default_rng(20261202);rows=[]
for k in [[.01,0,0],[.1,.2,.3],[np.pi,0,0],[np.pi,np.pi,np.pi],*rng.uniform(-np.pi,np.pi,(60,3))]:
 q,K,D,G,U,V=matrices(k);r=q@q;T=null_space(G.T);assert T.shape==(6,2)
 kt=T.T@K@T;dt=T.T@D@T
 # Positive first-order action, antisymmetric symplectic block J tensor D.
 omega=np.block([[np.zeros((2,2)),dt],[-dt,np.zeros((2,2))]])
 H=np.kron(np.eye(2),kt);E=np.linalg.eigvals(np.linalg.solve(omega,H))
 assert np.max(abs(E.real))<1e-8
 assert np.max(abs(np.sort(E.imag)-np.array([-1,-1,1,1])*np.sqrt(r)))<1e-8
 rows.append(dict(k=list(k),qnorm=float(np.sqrt(r)),gauge_res=float(max(np.linalg.norm(K@G),np.linalg.norm(D@G))),cotton=eigvalsh(dt).tolist(),energy=eigvalsh(kt).tolist(),frequencies=np.sort(E.imag).tolist()))
# Prove finite-range candidate by extracting periodic Laurent coefficients, then replay off grid.
N=9;grid=np.zeros((N,N,N,12,12),complex)
def raw(k):
 q,K,D,G,U,V=matrices(k)
 return np.block([[U.conj().T@K@U,U.conj().T@D@V],[-V.conj().T@D@U,V.conj().T@K@V]])
for a in itertools.product(range(N),repeat=3):grid[a]=raw(2*np.pi*np.array(a)/N)
co=np.fft.fftn(grid,axes=(0,1,2))/N**3
terms=[]
for a in itertools.product(range(N),repeat=3):
 if np.max(abs(co[a]))>1e-10:terms.append((np.array([i if i<=N//2 else i-N for i in a]),co[a]))
err=max(np.linalg.norm(raw(k)-sum((M*np.exp(1j*n@k) for n,M in terms),np.zeros((12,12),complex))) for k in rng.uniform(-np.pi,np.pi,(30,3)))
print('RESULT '+json.dumps(dict(rows=rows,stencil_terms=len(terms),max_coordinate_range=int(max(abs(n).max() for n,M in terms)),max_manhattan_range=int(max(sum(abs(n)) for n,M in terms)),stencil_replay=float(err),max_imag_coeff=float(max(np.max(abs(M.imag)) for n,M in terms)),scope='Supplied dual prepotential lattice action, positive semidefinite energy and derivative presymplectic form. Exact algebra on nonzero q; no microscopic derivation, k=0 global modes excluded, no nonlinear or matter coupling.')),flush=True)

