"""Local staggered spin-two Hamiltonian on an actual FCC primitive lattice.
Momentum-dependent positive inverse metric with reciprocal sign covariance,
polynomial adjugate kinetic operator. Free linearized theory only."""
import numpy as np,itertools as it
from scipy.linalg import null_space
B=np.array([[0,1,1],[1,0,1],[1,1,0]],float)
M0=np.linalg.inv(B.T@B);det0=np.linalg.det(M0);assert np.isclose(det0,.25)
I=np.eye(3);S=[]
for i,j in it.combinations_with_replacement(range(3),2):
 a=np.zeros((3,3));a[i,j]=a[j,i]=1 if i==j else 1/np.sqrt(2);S.append(a)
S=np.array(S)
def vec(h):return np.einsum('aij,ij->a',S,h)
def ops(theta):
 q=2*np.sin(theta/2)
 # Schur product M0 with rank<=2 cosine Gram, uniformly PD.
 M=M0*np.cos((theta[:,None]-theta[None,:])/2)
 assert np.linalg.eigvalsh(M)[0]>=.25-1e-12
 N=np.array([np.cross(M[1],M[2]),np.cross(M[2],M[0]),np.cross(M[0],M[1])]).T
 delta=np.linalg.det(M);assert np.allclose(M@N,delta*I)
 v=M@q;k=q@v
 C=np.outer(v,v)-k*M
 def kinetic(p):return (N@p@N-.5*N*np.trace(N@p))/det0**2
 def potential(h):
  t=np.trace(M@h);w=M@h@v
  return k*M@h@M-np.outer(v,w)-np.outer(w,v)+np.outer(v,v)*t+M*(v@h@v-k*t)
 K=np.column_stack([vec(kinetic(s)) for s in S]);E=np.column_stack([vec(potential(s)) for s in S])
 G=np.column_stack([vec(np.outer(q,e)+np.outer(e,q)) for e in I]);c=vec(C)
 assert np.allclose(E@G,0) and np.allclose(c@G,0)
 assert np.allclose(K,K.T) and np.allclose(E,E.T)
 # Cdot lies in momentum constraint span, first class.
 assert np.allclose(c@K,-.5*(delta/det0)**2*q@G.T)
 if k>1e-12:
  assert np.linalg.matrix_rank(G,tol=1e-10)==3
  # Orthogonal metric frame: canonical h'=M^1/2 h M^1/2,
  # p'=M^-1/2 p M^-1/2. Choose two transverse traceless modes.
  e,U=np.linalg.eigh(M);R=(U*np.sqrt(e))@U.T;Ri=np.linalg.inv(R);u=R@q
  Z=null_space(u[None,:]);a,b=Z.T
  TT=[(np.outer(a,a)-np.outer(b,b))/np.sqrt(2),(np.outer(a,b)+np.outer(b,a))/np.sqrt(2)]
  H=np.column_stack([vec(Ri@t@Ri) for t in TT]);P=np.column_stack([vec(R@t@R) for t in TT])
  assert np.allclose(H.T@P,np.eye(2)) and np.allclose(c@H,0) and np.allclose(G.T@P,0)
  assert np.allclose(H.T@E@H,k*np.eye(2)) and np.allclose(P.T@K@P,(delta/det0)**2*np.eye(2))
  assert np.allclose(K@P,(delta/det0)**2*H) and np.allclose(E@H,k*P)
 return q,M,K,E,G,c,np.sqrt(max(k,0))*delta/det0
rng=np.random.default_rng(12889)
for theta in [*it.product([-np.pi,0,np.pi],repeat=3),*rng.uniform(-np.pi,np.pi,(100,3))]:
 theta=np.array(theta);q,M,K,E,G,c,w=ops(theta)
 if np.any(theta):assert w>0
 for i in range(3):
  sig=np.ones(3);sig[i]=-1;D=np.diag(sig);T=np.column_stack([vec(D@s@D) for s in S])
  q1,M1,K1,E1,G1,c1,w1=ops(theta+2*np.pi*I[i])
  assert np.allclose(q1,D@q) and np.allclose(M1,D@M@D)
  assert np.allclose(K1,T@K@T) and np.allclose(E1,T@E@T) and np.allclose(G1,T@G@D) and np.allclose(c1,T@c)
  assert np.isclose(w,w1)
print('FCC primitive cell det',np.linalg.det(B),'uniform metric lower bound1/4, exact reciprocal covariance')
# At k small q=B^T k + O(k³), M0=(B^TB)^-1, det ratio->1.
for t in [.01,.1,.5]:
 vals=[]
 for n in [np.array(v)/np.linalg.norm(v) for v in [(1,0,0),(1,1,0),(1,1,1),(1,-1,0),(1,-1,1)]]:
  vals.append(ops(B.T@(t*n))[-1]/t)
 print('physical k',t,'omega/|k|',vals)
# All operators finite Laurent polynomials in exp(i theta_j/2);
# reciprocal sign covariance places h_ij,pi_ij at (b_i+b_j)/2,
# xi_i at b_i/2. Adjugate avoids inverse/nonlocality.
# Two physical positive modes at every nonzero momentum; free
# continuum light speed normalized1, finite-k cubic symmetry not
# exact, nonlinear constraints and universal matter coupling absent.
print('PASS local FCC staggered canonical linear spin-two with two positive TT oscillators and no nonzero-momentum doublers')
