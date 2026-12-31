"""Odd-cylinder projective LSM with genuine local spin-singlet pair transfer."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.linalg import eigh
N=10;n=1<<N;q0=(-9,-5,-1,7,8);q=np.repeat(q0,2)
def make(j,N):
 n=1<<N;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
c=[make(j,N) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge.astype(float))
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));par=diags([float((-1)**i.bit_count()) for i in range(n)])
H=H4+H6/2+40*(Q@Q+S2)
neutral=np.where(charge==0)[0];w,u=eigh(H[neutral,:][:,neutral].toarray());E0=float(w[0]);gap=float(w[1]-w[0]);psi=np.zeros(n);psi[neutral]=u[:,0]
gaplo=1010/1081;assert gap>gaplo and abs(E0+2.521459251)<1e-8
import sympy as sy
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lobpcg,cg
# pure onsite quartic doublet
Hq=H4+40*(Q@Q+S2)
w,u=eigh(Hq[neutral,:][:,neutral].toarray());assert abs(w[0]+2)<1e-12 and abs(w[1]+2)<1e-12
assert w[2]-w[0]>1.267
U0=np.zeros((n,2));U0[neutral,:]=u[:,:2]
G0=sy.diag(1,2,2,2,2,1);A0=sy.Matrix([[0,-2,-2,0,0,0],[-1,0,1,-1,0,0],[-1,1,0,0,1,0],[0,-1,0,0,1,1],[0,0,1,1,0,1],[0,0,0,2,2,0]])
P0=sy.Matrix.hstack(*(A0+2*sy.eye(6)).nullspace())
occ=[(0,0,0,0,0),(0,1,2,1,0),(1,1,0,2,0),(1,1,2,0,2),(2,1,0,1,2),(2,2,2,2,2)]
def proj(j):
 D=sy.diag(*[x[j]-1 for x in occ]);return (P0.T*G0*P0).inv()*P0.T*G0*D*P0
X=proj(0);Y=proj(1)-X/2
assert X*Y+Y*X==sy.zeros(2) and X*X==sy.Rational(2,9)*sy.eye(2) and Y*Y==sy.Rational(1,18)*sy.eye(2)
eff=sy.kronecker_product(X,X)+4*sy.kronecker_product(Y,Y)
assert eff.eigenvals()=={-sy.Rational(4,9):1,0:2,sy.Rational(4,9):1}
d0=3-np.sqrt(3)
assert 4/9-100*.002/(d0-20*.002)>.25
# Resolve each added or removed local charged state into exact local spectral data.
# On an Lx,Ly>=4 square torus a nearest bond touches 6 plaquettes.
from scipy.linalg import svd
from itertools import product
from scipy.sparse.linalg import eigsh
spectra={}
def spectral(qtarget,sz2):
 key=(qtarget,sz2)
 if key not in spectra:
  ids=np.where((charge==qtarget)&(np.rint(2*Sz).astype(int)==sz2))[0]
  ev,vec=eigh(Hq[ids,:][:,ids].toarray())
  spectra[key]=(ids,ev,vec)
 return spectra[key]
def specop(op,qtarget,sz2):
 ids,ev,vec=spectral(qtarget,sz2)
 r=vec.T@(op@U0)[ids,:]
 assert np.linalg.norm(r.T@r-U0.T@(op.T@op@U0))<1e-10
 return ev+2,r
sigma=[np.eye(2),np.array([[0,1],[1,0.]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
# Local SW projected coupling into one actual exterior fermion spin orbital (zero bare energy).
# The mirror is a Kramers doublet; PH exchanges its two charged virtual channels.
sw=[]
for g,K in product([1.,10.,100.],[.01,1.,10.]):
 for f,qf in enumerate(q0):
  ma=[]
  for spin in [0,1]:
   modes=[]
   j=2*f+spin
   for aug in [1,-1]:
    ea,ra=specop(d[j] if aug>0 else c[j],aug*qf,aug*(1-2*spin))
    den=g*ea+4*K
    modes.append(ra.T@(ra/den[:,None]))
   ma.append(modes)
  assert np.linalg.norm(ma[0][0]-ma[1][0])<1e-10
  assert np.linalg.norm(ma[0][1]-ma[1][1])<1e-10
  A,B=ma[0]
  assert np.linalg.norm(A+B-np.trace(A+B)/2*np.eye(2))<1e-10
  assert abs(np.trace(A-B))<1e-10
  # -[A n+B(1-n)] = -(A+B)/2 +(B-A)(n-1/2)
  sw.append(dict(g=g,K=K,q=qf,scalar_energy=-np.trace(A+B)/4,logical_density_coupling_norm=float(np.linalg.norm(A-B,2)),logical_density_pauli=[float(np.trace((B-A)@a).real/2) for a in sigma]))
assert min(x['logical_density_coupling_norm'] for x in sw)>1e-10
# Wen hole partition: exact stabilizer expansion for each defect mask on 3x3, 3x4, 4x4.
# Extended hole spaces include dummy qubits at each hole; ratio <=1 by Gibbs variational inequality.
from math import log,cosh,tanh
hole_checks=[]
for Lx,Ly in [(3,3),(3,4),(4,4)]:
 Nsites=Lx*Ly;full=(1<<Nsites)-1
 idx=lambda i,j:(i%Lx)*Ly+j%Ly
 supports=[sum(1<<idx(i+a,j+b) for a,b in product([0,1],repeat=2)) for i,j in product(range(Lx),range(Ly))]
 if Lx%2==Ly%2==0:
  rel0=sum(1<<idx(i,j) for i,j in product(range(Lx),range(Ly)) if (i+j)%2==0)
  rels=[0,rel0,full^rel0,full]
 else:rels=[0,full]
 for betaK in [.01,.1,1.,5.]:
  def logz(mask):
   return Nsites*log(2)+mask.bit_count()*log(cosh(betaK))+log(sum(tanh(betaK)**r.bit_count() for r in rels if (r&mask)==r))
  z0=logz(full);maxratio=0.
  for holes in range(1<<Nsites):
   live=sum(1<<i for i,x in enumerate(supports) if not x&holes)
   lr=logz(live)-z0;assert lr<=1e-10
   if holes:maxratio=max(maxratio,float(np.exp(lr)))
  hole_checks.append(dict(Lx=Lx,Ly=Ly,betaK=betaK,defect_masks=1<<Nsites,max_nonempty_extended_partition_ratio=maxratio))
# Free truncated Wilson nodes and boundary weights; charge response in the joint limit.
nodes=[]
for L in [4,8,16,32]:
 for p in product([0,1],repeat=3):
  r=sum(p);M=2*r
  z=np.array([float(M)**j for j in range(L)]);z/=np.linalg.norm(z)
  T=np.zeros((L-1,L))
  for i in range(L-1):T[i,i]=-M;T[i,i+1]=1
  assert np.linalg.norm(T@z)<1e-12
  assert np.linalg.svd(T,compute_uv=False)[-1]>=abs(1-M)-1e-12
  nodes.append(dict(L=L,corner=p,chirality=(-1)**r,left_weight=z[0]**2,right_weight=z[-1]**2))
charge2=sum(q*q for q in q0);charge4=sum(q**4 for q in q0);assert sum(q0)==sum(q**3 for q in q0)==0
eta=.05
limit=8*(charge2/6+eta**2*charge4/(12*np.pi**2))
print(json.dumps(dict(local_SW=sw,wen_hole_partition_checks=hole_checks,wilson_nodes=nodes,chi_fd_over_T2_joint_strong_limit=limit,charge_moments=[0,charge2,0,charge4],scope='full gapless Wilson bulk pressure bound with physical Wen mirror; local SW static coefficient, not a fixed coupling chiral continuum'),indent=2))
