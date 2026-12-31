"""Mirror Green-function inertia obstruction, atomic regular and pole self-energy controls."""
import numpy as np,itertools as it,json
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]);sig=[sx,sy,sz]
def parts(k,L):
 k=np.array(k);s=np.sin(k);M=float(np.sum(1-np.cos(k)));D=sum((u*v for u,v in zip(s,sig)),np.zeros((2,2),complex));W=M*np.eye(L)-np.diag(np.ones(L-1),-1)
 return M,s,D,W
def h(k,L,S=None,pole=None):
 M,s,D,W=parts(k,L)
 H=np.block([[np.kron(np.eye(L),D),np.kron(W,np.eye(2))],[np.kron(W.T,np.eye(2)),-np.kron(np.eye(L),D)]])
 if S is not None:H[-2:,-2:]+=S
 if pole is not None:
  V=np.zeros((4*L,2),complex);V[-2:,:]=pole*np.eye(2)
  H=np.block([[H,V],[V.T.conj(),np.zeros((2,2))]])
 return H
def inertia(H):
 e=np.linalg.eigvalsh(H);return [int(sum(e>1e-10)),int(sum(e< -1e-10)),int(sum(abs(e)<=1e-10))]
def K(k,L):
 M,s,D,W=parts(k,L);_,ss,Vh=np.linalg.svd(W);return float(np.sum(abs(Vh[:,-1])**2/(np.dot(s,s)+ss**2)))
cases=[];rng=np.random.default_rng(121)
for L in [1,2,4,8,12]:
 for q in [1,2,3]:
  direction=np.r_[np.ones(q),np.zeros(3-q)]
  corner=np.pi*direction
  for mu in [.1,1.,10.,100.,1000.,-10.]:
   # even arbitrary momentum-dependent spin term continuous from scalar at the origin.
   X=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));X=(X+X.T.conj())/2
   def S(k):return mu*np.eye(2)+np.sum(np.sin(k))*X
   ini=inertia(h(1e-6*direction,L,S(1e-6*direction)));end=inertia(h(corner,L,S(corner)))
   assert ini==([2*L+1,2*L-1,0] if mu>0 else [2*L-1,2*L+1,0]);assert end==[2*L,2*L,0]
   def f(x):
    k=x*direction;return 1-abs(mu)*np.linalg.norm(np.sin(k))*K(k,L)
   assert f(1e-8)<0 and f(np.pi)>0
   root=brentq(f,1e-8,np.pi,xtol=1e-13)
   k=root*direction;M,s,D,W=parts(k,L)
   # A stable scaled test of determinant-lemma zero and ordinary spectral residual.
   assert abs(f(root))<1e-7
   ev=np.linalg.eigvalsh(h(k,L,mu*np.eye(2)));emin=float(np.min(abs(ev)));assert emin<1e-7
   # exact corner asymptote for large |mu|
   m0=2*q;S0=sum(m0**(-2*j) for j in range(1,L+1));pred=1/(abs(mu)*S0)
   cases.append(dict(L=L,corner_order=q,mu=mu,near_origin_inertia=ini,corner_inertia=end,root_k=root,root_s=float(np.linalg.norm(s)),root_eigen_residual=emin,strong_mu_prediction=pred,strong_mu_ratio=float(np.linalg.norm(s)/pred)))
# GHZ atom zero Green spectral identity, independently construct all grade-two matrix elements.
N=10;n=1<<N
def make(j):
 cols=[x for x in range(n) if x>>j&1];return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],([x^(1<<j) for x in cols],cols)),shape=(n,n),dtype=float)
c=[make(j) for j in range(N)];psi=np.zeros(n);psi[[0,n-1]]=1/np.sqrt(2)
qv=(-9,-9,-5,-5,-1,-1,7,7,8,8);assert sum(qv)==0
gam=[op for a in c for op in (a+a.T,1j*(a-a.T))];g2=max(abs(psi@(1j*gam[i]@(gam[j]@psi))) for i,j in it.combinations(range(2*N),2));assert g2<1e-14
for a in c:
 assert abs(np.linalg.norm(a@psi)**2-.5)<1e-14 and abs(np.linalg.norm(a.T@psi)**2-.5)<1e-14
 assert abs(psi@(a@psi))<1e-14
for i,j in it.product(range(N),repeat=2):
 assert abs(psi@(c[i]@(c[j].T@psi))-.5*(i==j))<1e-14
 assert abs(psi@(c[i]@(c[j]@psi)))<1e-14
# Exact atomic Green is z/(z²−g²), g is the supplied atom gap.
atom_green=[]
for g in [.2,1.,5.]:
 for z in [.1j,.3+.2j,2j]:
  val=.5/(z-g)+.5/(z+g);assert abs(val-z/(z*z-g*g))<1e-13
  atom_green.append(dict(g=g,z=[z.real,z.imag],G=[val.real,val.imag]))
# Pole self-energy auxiliary embedding, zero modes at all corners and exact residue/velocity.
poles=[]
for L in [1,2,4,8,12]:
 for delta in [.1,1.,4.,20.]:
  for bits in it.product([0,1],repeat=3):
   q=sum(bits);corner=np.pi*np.array(bits);H=h(corner,L,pole=delta);e,v=np.linalg.eigh(H);idx=np.argsort(abs(e))[:2]
   assert max(abs(e[idx]))<1e-12 and np.sum(abs(e)<1e-9)==2
   U=v[:,idx];res=np.linalg.eigvalsh(U[:-2].T.conj()@U[:-2])
   if q==0:pred=1.
   else:
    m=2*q;S0=sum(m**(-2*j) for j in range(1,L+1));pred=delta*delta*S0/(1+delta*delta*S0)
   assert np.max(abs(res-pred))<1e-11
   # exact slope compressed derivatives in each direction; trace Gram determines |velocity|,
   # oriented triple trace determines chirality.
   ds=[]
   for i in range(3):
    Q=np.block([[np.kron(np.eye(L),sig[i]*((-1)**bits[i])),np.zeros((2*L,2*L+2))],[np.zeros((2*L,2*L)), -np.kron(np.eye(L),sig[i]*((-1)**bits[i])),np.zeros((2*L,2))],[np.zeros((2,4*L+2))]])
    ds.append(U.T.conj()@Q@U)
   assert max(abs(np.trace(ds[i]@ds[j]).real/2-(pred*pred if i==j else 0)) for i in range(3) for j in range(3))<1e-10
   ori=np.trace(ds[0]@ds[1]@ds[2]).imag/2
   assert abs(ori-(-1)**q*pred**3)<1e-10
   poles.append(dict(L=L,gap=delta,corner=list(bits),zero_multiplicity=2,original_residue=pred,velocity=pred,chirality=(-1)**q,zero_residual=float(max(abs(e[idx])))))
# Stronger exact conditional theorem with arbitrary bounded regular part at a corner.
residue_cases=[]
for L in [1,2,4,8]:
 for m in [2,4,6]:
  W=np.kron(m*np.eye(L)-np.diag(np.ones(L-1),-1),np.eye(2));K=W.conj().T@W;nB=2*L
  for rank in [1,2]:
   X=rng.normal(size=(2,rank))+1j*rng.normal(size=(2,rank))
   R=np.zeros((nB,nB),complex);R[-2:,-2:]=X@X.T.conj()
   Y=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));reg=np.zeros_like(R);reg[-2:,-2:]=Y+Y.T.conj()
   residue=np.eye(nB)-W@np.linalg.solve(K+R,W.T.conj())
   ev=np.linalg.eigvalsh(residue);assert min(ev)>-1e-12 and sum(ev>1e-9)==rank
   z=1e-8j;zG=np.eye(nB)-W@np.linalg.solve(K+R+z*reg-z*z*np.eye(nB),W.T.conj())
   assert np.linalg.norm(zG-residue)<1e-6
   residue_cases.append(dict(L=L,M=m,rank=rank,nonzero_weights=[float(e) for e in ev if e>1e-9],regular_part_limit_residual=float(np.linalg.norm(zG-residue))))
print(json.dumps(dict(regular_self_energy_controls=len(cases),regular=cases,GHZ_grade2_trace_max=float(g2),GHZ_green=atom_green,pole_embedding_cases=len(poles),poles=poles,exact_corner_residue_checks=residue_cases,qualified_scope="exact inertia conditional on finite continuous Dyson self-energy; static and pole atomic embeddings are approximations, not exact full interacting wall"),indent=2))
