"""Uniform quartic mirror chain: exact singlet reduction, XX projection and second order."""
import itertools as it,json
import numpy as np
import sympy as sy
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,diags,kron,eye
from scipy.sparse.linalg import eigsh,lobpcg,LinearOperator
G=sy.diag(1,2,2,2,2,1);A0=sy.Matrix([[0,-2,-2,0,0,0],[-1,0,1,-1,0,0],[-1,1,0,0,1,0],[0,-1,0,0,1,1],[0,0,1,1,0,1],[0,0,0,2,2,0]])
assert A0.T*G==G*A0
P0=sy.Matrix.hstack(*(A0+2*sy.eye(6)).nullspace())
occ=[(0,0,0,0,0),(0,1,2,1,0),(1,1,0,2,0),(1,1,2,0,2),(2,1,0,1,2),(2,2,2,2,2)]
X=sy.diag(*[x[0]-1 for x in occ]);Y=sy.diag(*[x[1]-1-(x[0]-1)/sy.Integer(2) for x in occ])
def proj(D):return (P0.T*G*P0).inv()*P0.T*G*D*P0
x0=proj(X);z0=proj(Y);assert x0*z0+z0*x0==sy.zeros(2)
assert x0*x0==sy.Rational(2,9)*sy.eye(2) and z0*z0==sy.Rational(1,18)*sy.eye(2)
assert A0.eigenvals()=={-2:2,1-sy.sqrt(3):2,1+sy.sqrt(3):2}
metric=np.sqrt(np.diag(np.array(G,float)));h=np.diag(metric)@np.array(A0,float)@np.diag(1/metric)
e,u=eigh(h);x=u.T@np.array(X,float)@u;z=u.T@np.array(Y,float)@u
sx=x[:2,:2]*3/np.sqrt(2);sz=z[:2,:2]*6/np.sqrt(2);syy=1j*sx@sz;I=np.eye(2);pauli=[I,sx,syy,sz]
assert np.linalg.norm(sx@sx-I)<1e-12 and np.linalg.norm(sz@sz-I)<1e-12
# Exact projected free-fermion finite-volume gap. Check spin Hamiltonian independently for small chain.
def kronall(xs):
 out=np.array([[1.]])
 for x0 in xs:out=np.kron(out,x0)
 return out
Jp=2/9;d0=3-np.sqrt(3)
xx=[]
for N in [4,6,8,10,12,16,32,64,128]:
 pred=4*Jp*np.tan(np.pi/(2*N))
 # JW explicit occupied negative levels per ground parity and opposite parity.
 n0=N//2;eps=lambda twist:4*Jp*np.cos(2*np.pi*(np.arange(N)+twist)/N)
 gtw=.5 if n0%2==0 else 0.
 E0=np.sort(eps(gtw))[:n0].sum();Ealt=np.sort(eps(.5-gtw))[:n0+1].sum()
 assert abs((Ealt-E0)-pred)<1e-10
 if N<=8:
  H=np.zeros((2**N,2**N))
  for i in range(N):
   j=(i+1)%N
   for M in [sx,sz]:
    f=[I]*N;f[i]=f[j]=M;H+=Jp*kronall(f).real
  ev=eigh(H,eigvals_only=True);assert abs(ev[1]-ev[0]-pred)<1e-10
 xx.append(dict(N=N,projected_gap_per_J=pred,N_times_gap_per_J=N*pred,JW_gap=Ealt-E0))
# Second-order exact finite-dimensional coefficients from 2-site and adjacent 3-site virtual processes.
def bond(N,i,j):
 f=[np.eye(6)]*N;f[i]=f[j]=x;v=kronall(f)
 f=[np.eye(6)]*N;f[i]=f[j]=z;return v+4*kronall(f)
def local2(N,edges,cross=False):
 idx=np.array([sum(j*6**(N-1-i) for i,j in enumerate(v)) for v in it.product(range(2),repeat=N)])
 vals=np.array([sum(e[j]+2 for j in v) for v in it.product(range(6),repeat=N)])
 rr=np.zeros_like(vals);rr[vals>1e-10]=1/vals[vals>1e-10]
 ar=[bond(N,i,j)[:,idx] for i,j in edges]
 H2=-(ar[0].T*rr)@ar[0] if not cross else -(ar[0].T*rr)@ar[1]-(ar[1].T*rr)@ar[0]
 return H2
def decomp(H,N):
 out={}
 for idx in it.product(range(4),repeat=N):
  P=kronall([pauli[i] for i in idx]);a=np.trace(P@H)/2**N
  assert abs(a.imag)<1e-10
  if abs(a.real)>1e-10:out[''.join('IXYZ'[i] for i in idx)]=float(a.real)
 return out
h22=local2(2,[(0,1)]);h23=local2(3,[(0,1),(1,2)],True)
co2=decomp(h22,2);co3=decomp(h23,3)
assert all(sum(i!='I' for i in k)%2==0 for k in list(co2)+list(co3))
# Exact local algebraic spectral projectors and second-order tensor coefficient certificate.
Es=[-2,1-sy.sqrt(3),1+sy.sqrt(3)];ds=[v+2 for v in Es];Ps=[]
for n0 in range(3):
 P=sy.eye(6)
 for m0 in range(3):
  if n0!=m0:P=P*(A0-Es[m0]*sy.eye(6))/(Es[n0]-Es[m0])
 Ps.append(P.applyfunc(sy.simplify))
Gd=P0.T*G*P0
def pmat(D):return (Gd.inv()*P0.T*G*D*P0).applyfunc(sy.simplify)
ops=[X,Y];coeff=[1,4];small=[pmat(v) for v in ops]
pas=[sy.eye(2),3*x0/sy.sqrt(2),None,6*z0/sy.sqrt(2)];pas[2]=sy.I*pas[1]*pas[3]
fold={(a,i,j):pmat(ops[i]*Ps[a]*ops[j]) for a in range(3) for i,j in it.product(range(2),repeat=2)}
Z2=sy.zeros(4);Z3=sy.zeros(8)
for i,j in it.product(range(2),repeat=2):
 for a,b in it.product(range(3),repeat=2):
  if a==b==0:continue
  Z2-=coeff[i]*coeff[j]*sy.kronecker_product(fold[a,i,j],fold[b,i,j])/(ds[a]+ds[b])
 for a in [1,2]:
  Z3-=coeff[i]*coeff[j]*sy.kronecker_product(small[i],fold[a,i,j]+fold[a,j,i],small[j])/ds[a]
expected2=-sy.Rational(71,243)*sy.eye(4)-sy.Rational(19,243)*sy.kronecker_product(pas[2],pas[2])
expected3=-sy.Rational(4,27)*sy.kronecker_product(pas[1],pas[0],pas[1])-sy.Rational(4,81)*sy.kronecker_product(pas[3],pas[0],pas[3])
assert (Z2-expected2).applyfunc(sy.simplify)==sy.zeros(4)
assert (Z3-expected3).applyfunc(sy.simplify)==sy.zeros(8)
# Generate projected low eigenvectors and exact full 6^N finite-chain ED using local energy basis.
def pair_apply(X,N,i,j,v):
 sh=(6,)*N+(v.shape[1],);a=v.reshape(sh)
 a=np.moveaxis(a,i,0);a=np.tensordot(X,a,axes=(1,0));a=np.moveaxis(a,0,i)
 a=np.moveaxis(a,j,0);a=np.tensordot(X,a,axes=(1,0));a=np.moveaxis(a,0,j)
 return a.reshape(6**N,-1)
full=[]
for N in [3,4,5,6]:
 # numerical projected low spectra as starting vectors
 Hproj=np.zeros((2**N,2**N))
 for i in range(N):
  j=(i+1)%N
  for M in [sx,sz]:
   f=[I]*N;f[i]=f[j]=M;Hproj+=Jp*kronall(f).real
 ep,up=eigh(Hproj)
 idx=np.array([sum(j*6**(N-1-i) for i,j in enumerate(v)) for v in it.product(range(2),repeat=N)])
 vals=np.array([sum(e[j]+2 for j in v) for v in it.product(range(6),repeat=N)])
 init=np.zeros((6**N,4));init[idx,:]=up[:,:4]
 for J in [.002,.01,.05]:
  def app(v):
   v=np.asarray(v);v=v[:,None] if v.ndim==1 else v
   out=vals[:,None]*v
   for i in range(N):
    j=(i+1)%N;out+=J*(pair_apply(x,N,i,j,v)+4*pair_apply(z,N,i,j,v))
   return out
  H=LinearOperator((6**N,6**N),matvec=lambda v:app(v)[:,0],matmat=app,dtype=float)
  pre=LinearOperator((6**N,6**N),matvec=lambda v:v.reshape(-1)/(vals+max(.05,J*N)),matmat=lambda v:v/(vals[:,None]+max(.05,J*N)),dtype=float)
  ev,U=lobpcg(H,init,M=pre,largest=False,tol=2e-8,maxiter=100)
  order=np.argsort(ev);ev=ev[order];U=U[:,order]
  residuals=np.linalg.norm(app(U)-U*ev,axis=0);assert max(residuals)<1e-5
  if N%2:assert abs(ev[1]-ev[0])<1e-9
  nu=10*N*J;kappa=nu**2/(d0-2*nu) if d0>2*nu else None
  if kappa is not None:
   assert max(ev-J*ep[:4])<1e-6 and min(ev-J*ep[:4])>=-kappa-1e-6
  full.append(dict(N=N,J=J,singlet_sector_dim=6**N,projected_gap=float(J*(ep[1]-ep[0])),actual_gap=float(ev[1]-ev[0]),energies_relative_onsite=ev.tolist(),max_residual=float(max(residuals)),global_outsider_gap_lb=12-40*J,Schur_error_ub=kappa))
print(json.dumps(dict(projected_uniform=xx,second_order_two_site=co2,second_order_adjacent_three_site=co3,exact_second_order_certificate=True,actual_singlet_chain=full,scope="exact physical singlet reduction and odd-ring Kramers, projected XX thermodynamic spectrum; actual finite-chain controls only"),indent=2))
