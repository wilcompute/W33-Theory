"""All-five-channel occupied-adjoint FCC plaquette model on periodic
primitive-coordinate patches. Fixed adjoint links, no vacuum-link
creation, electric energy constant; local Casimir control supplied."""
import numpy as np,itertools as it
from scipy.sparse.linalg import LinearOperator,eigsh
from toe_20261211_e8_four_valent_crossing_dynamics import P,G,T,U,dims,reps
D=np.diag(np.sqrt(dims));Pi=np.array(P,float)
def cross(S):return D@np.linalg.solve(Pi,np.array(S,float)@Pi)@np.linalg.inv(D)
O=cross(T);R=cross(U)
assert np.allclose(O@O,np.eye(5)) and np.allclose(R@R,np.eye(5))
c=np.array([reps[k] for k in dims],float)
# At vertex two adjoint insertions contracted over color give
# sum_a t_a(i)t_a(j) = (C_pair-2C_adj)/2, Hermitian generators.
# Normalizing each link by C_adj=60 gives local factors c/120-1.
K=np.diag(c/120-1);K02=O@K@O.T;K12=R@K02@R.T
assert np.allclose(np.linalg.eigvalsh(K02),np.sort(c/120-1))
assert np.linalg.norm(K02@K12-K12@K02)>1e-4
H0=np.diag(c/60)
# Crossed singlet has mean zero and norm²=1/d_adj, with exactly
# one adjoint component (single generator on a singlet produces adjoint).
for M in [K02,K12]:
 assert abs(M[0,0])<1e-14 and np.isclose(np.linalg.norm(M[:,0])**2,1/248)
 assert np.allclose(M[2:,0],0)
print('single plaquette on local singlet product has norm 1/d_adj² =',1/248**2)
rng=np.random.default_rng(1141)
def model(Lx,Ly):
 N=Lx*Ly;shape=(5,)*N;dim=5**N
 pos=list(it.product(range(Lx),range(Ly)));ix={v:i for i,v in enumerate(pos)}
 plaq=[]
 for x,y in pos:
  a=ix[x,y];b=ix[(x+1)%Lx,y];c=ix[(x+1)%Lx,(y+1)%Ly];d=ix[x,(y+1)%Ly]
  assert len({a,b,c,d})==4
  # incident leg order incoming x,outgoing x,incoming y,outgoing y.
  # SW pair(1,3) complementary to(0,2); SE(0,3) complementary
  # to(1,2); NE(0,2); NW(1,2).
  plaq.append([(a,K02),(b,K12),(c,K02),(d,K12)])
 def apply(A,j,M):
  return np.moveaxis(np.tensordot(M,A,axes=(1,j)),0,j)
 diag=sum(np.diag(H0).reshape((1,)*j+(5,)+(1,)*(N-j-1)) for j in range(N))
 def magnetic(A):
  out=np.zeros(shape)
  for terms in plaq:
   B=A
   for j,M in terms:B=apply(B,j,M)
   out+=B
  return out
 # Gauge invariance exact: each term acts solely on vertex invariant
 # tensor factors. Matrix-free Hermiticity random bilinear check.
 x=rng.normal(size=shape);y=rng.normal(size=shape)
 assert abs(np.vdot(x,magnetic(y))-np.vdot(magnetic(x),y))<1e-8
 for g in [.25,1,3,10,30]:
  def mv(v):
   A=v.reshape(shape);return (diag*A-g*magnetic(A)).ravel()
  A=LinearOperator((dim,dim),matvec=mv,dtype=float)
  ev,V=eigsh(A,k=3,which='SA',v0=rng.normal(size=dim),tol=1e-9)
  o=np.argsort(ev);ev=ev[o];v=V[:,o[0]]
  assert max(np.linalg.norm(A@V[:,i]-ev[j]*V[:,i]) for j,i in enumerate(o))<1e-6
  p=np.sum(abs(v.reshape(5,-1))**2,axis=1);rho=v.reshape(5,-1)@v.reshape(5,-1).T
  s=np.linalg.eigvalsh(rho);entropy=-sum(t*np.log2(t) for t in s if t>1e-14)
  print('patch',Lx,Ly,'dim',dim,'g',g,'energy/site',ev[0]/N,'Ritz gap',ev[1]-ev[0],'local channel probabilities',p.tolist(),'site entanglement bits',entropy,flush=True)
# Periodic length2 produces distinct parallel lattice edges (not a
# simple graph). Each link adjoint; all local 4-leg channels included.
model(2,2);model(3,2)
print('PASS full four-valent channel finite plaquette model; no link-occupation dynamics, thermodynamic limit or continuum claim')
