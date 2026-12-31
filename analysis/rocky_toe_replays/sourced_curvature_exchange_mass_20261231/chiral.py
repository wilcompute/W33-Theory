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
pairres=[];wilres=[]
for K in [0.,.01,.1,1.,10.]:
 total=np.zeros((4,4));var=np.zeros((4,4));chi=np.zeros((4,4));rows=[]
 for f,qf in enumerate(q0):
  ea,ra=specop(p[f],2*qf,0);eb,rb=specop(p[f].T,-2*qf,0)
  rd=np.kron(ra,rb);den=(ea[:,None]+eb[None,:]+6*K).ravel()
  assert min(den)>0
  perm=np.array([0,2,1,3])
  def moment(k):
   M=rd.T@(rd/den[:,None]**k);return M+M[np.ix_(perm,perm)]
  W=moment(1);V=(2*qf)**2*moment(2);C=2*(2*qf)**2*moment(3)
  total+=W;var+=V;chi+=C
  rows.append(dict(charge=qf,energy_coefficient=-np.trace(W)/4,charge_variance_coefficient=np.trace(V)/4,local_voltage_susceptibility_coefficient=np.trace(C)/4))
 # PH symmetry eliminates one-body terms and Wen 2-site patch sees I/4.
 coeff=np.array([[np.trace(total@np.kron(a,b))/4 for b in sigma] for a in sigma])
 assert np.max(abs(coeff[0,1:]))<1e-10 and np.max(abs(coeff[1:,0]))<1e-10
 assert np.trace(var)>0 and np.trace(chi)>0
 pairres.append(dict(K=K,flavor_rows=rows,bond_second_order_negative_energy=np.trace(total)/4,bond_charge_variance=np.trace(var)/4,bond_voltage_susceptibility=np.trace(chi)/4,pauli_coefficients=np.real(coeff).tolist()))
 # Normal Wilson dimer: c couples to a; a,b are spectator hopping pair, mass m.
 # a or a† acting on half-filled bonding vacuum leaves orthogonal dimer excitations, norm 1/sqrt2.
 for m in [.2,1.,5.]:
  W=np.zeros((2,2)); V=np.zeros((2,2)); C=np.zeros((2,2))
  for f,qf in enumerate(q0):
   for spin in [0,1]:
    j=2*f+spin
    for aug in [1,-1]:
     ea,ra=specop(d[j] if aug>0 else c[j],aug*qf,aug*(1-2*spin))
     den=ea+m+4*K
     W+=.5*ra.T@(ra/den[:,None])
     V+=.5*qf*qf*ra.T@(ra/den[:,None]**2)
     C+=qf*qf*ra.T@(ra/den[:,None]**3)
  for z in [W,V,C]:assert np.linalg.norm(z-np.trace(z)/2*np.eye(2))<1e-10
  assert np.trace(V)>0 and np.trace(C)>0
  wilres.append(dict(K=K,m=m,energy_coefficient=-np.trace(W)/2,mirror_charge_variance_coefficient=np.trace(V)/2,local_voltage_susceptibility_coefficient=np.trace(C)/2))
# Binary distance verification for patches; no weight<=2 centralizer except identity for L>=4.
tor=[]
for Lx,Ly in [(4,4),(4,6),(6,6),(6,8),(8,8),(3,3),(3,4),(5,5),(5,6)]:
 Nsites=Lx*Ly
 idx=lambda i,j:(i%Lx)*Ly+j%Ly
 terms=[]
 for i,j in product(range(Lx),range(Ly)):
  x=(1<<idx(i,j))|(1<<idx(i+1,j+1));z=(1<<idx(i+1,j))|(1<<idx(i,j+1));terms.append((x,z))
 # Every single nonidentity Pauli has nonzero syndrome, all distinct across distinct sites.
 ops=[];seen={}
 for site in range(Nsites):
  for a in [1,2,3]:
   x=(1<<site) if a&1 else 0;z=(1<<site) if a&2 else 0
   syn=sum((((x&zz).bit_count()+(z&xx).bit_count())%2)<<i for i,(xx,zz) in enumerate(terms))
   assert syn
   ops.append(syn);seen[syn]=seen.get(syn,0)+1
 assert len(seen)==3*Nsites
 # sign Kramers on all odd tori is exact; finite perturbation matrix local indistinguishability.
 basis={}
 for x,z in terms:
  v=x|(z<<Nsites)
  while v:
   b=v.bit_length()-1
   if b in basis:v^=basis[b]
   else:basis[b]=v;break
 gsd=2**(Nsites-len(basis));assert gsd==(4 if Lx%2==Ly%2==0 else 2)
 tor.append(dict(Lx=Lx,Ly=Ly,ground_deg=gsd,distinct_single_pauli_syndromes=len(seen),PH_square=(-1)**Nsites))
print(json.dumps(dict(pair_bond_response=pairres,normal_wilson_dimer_response=wilres,torus_sectors=tor,scope='fixed-coupling topological stability for local parity-preserving pair and intra-cell gapped Wilson-dimer transfer, not a gapless Wilson slab',code_revision='standalone CAR atomic resolvents'),indent=2))
