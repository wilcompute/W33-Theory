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
# Physical Wen axes in the same exact atom doublet frame.
Xw=3/np.sqrt(2)*(U0.T@(d[0]@c[0]+d[1]@c[1]-I)@U0)
Yw=6/np.sqrt(2)*U0.T@(d[2]@c[2]+d[3]@c[3]-I-(d[0]@c[0]+d[1]@c[1]-I)/2)@U0
assert np.linalg.norm(Xw@Yw+Yw@Xw)<1e-12
assert np.linalg.norm(Xw@Xw-np.eye(2))<1e-12 and np.linalg.norm(Yw@Yw-np.eye(2))<1e-12
g=10.;K=1.
coeff=[]
for f,qf in enumerate(q0):
 mats=[]
 for aug in [1,-1]:
  ea,ra=specop(d[2*f] if aug>0 else c[2*f],aug*qf,aug)
  mats.append(ra.T@(ra/(g*ea+4*K)[:,None]))
 D=mats[1]-mats[0]
 a,b=np.trace(D@Xw)/2,np.trace(D@Yw)/2
 assert np.linalg.norm(D-a*Xw-b*Yw)<1e-11
 coeff.append([float(a),float(b)])
C=np.array(coeff);gram=C@C.T/(4*K)
assert np.linalg.matrix_rank(C)==2
# Exact syndrome orbit for two neighboring sites (0,0),(1,0) and a far control.
def wen_orbit(delta):
 L=6;N=L*L;idx=lambda i,j:(i%L)*L+j%L
 terms=[]
 for i,j in product(range(L),repeat=2):
  xx=(1<<idx(i,j))|(1<<idx(i+1,j+1));zz=(1<<idx(i+1,j))|(1<<idx(i,j+1));terms.append((xx,zz))
 sites=[idx(0,0),idx(*delta)]
 syn=[]
 for j in range(16):
  x=sum(((j>>(2*l))&1)<<s for l,s in enumerate(sites));z=sum(((j>>(2*l+1))&1)<<s for l,s in enumerate(sites))
  syn.append(sum((((x&zz).bit_count()+(z&xx).bit_count())%2)<<i for i,(xx,zz) in enumerate(terms)))
 assert len(set(syn))==16
 Xs=[];Zs=[]
 for l in range(2):
  Xs.append(np.array([[float(i==j^(1<<(2*l))) for j in range(16)] for i in range(16)]))
  Zs.append(np.array([[float(i==j^(1<<(2*l+1)))*(-1)**((j>>(2*l))&1) for j in range(16)] for i in range(16)]))
 return np.diag([2*K*s.bit_count() for s in syn]),Xs,Zs,syn
# Four exterior modes with actual CAR across two cells. Hopping is spin preserving.
fc=[make(j,4).toarray() for j in range(4)]
ns=[x.T@x for x in fc]
Ntot=sum(ns);dA=ns[0]+ns[1]-np.eye(16);dB=ns[2]+ns[3]-np.eye(16)
hop=sum(fc[j].T@fc[j+2]+fc[j+2].T@fc[j] for j in [0,1])
pA=fc[1]@fc[0];pB=fc[3]@fc[2];pair=pA.T@pB+pB.T@pA
spin2=ns[0]-ns[1]+ns[2]-ns[3]
controls=[];static=[]
a,b=C[2];A=float((a*a+b*b)/(4*K))
for delta in [(1,0),(1,1),(3,3)]:
 H0,Xs,Zs,syn=wen_orbit(delta)
 # Fourth-order cross response between two commuting fields with distinct syndromes.
 # 4 connected paths and 2 normalization terms; non-overlapping excitations cancel.
 cross4=0.
 for j,v in [(1,a),(2,b)]:
  for k,w in [(4,a),(8,b)]:
   Ei=H0[j,j];Ej=H0[k,k];Eij=H0[j|k,j|k]
   assert Ei==Ej==4*K and Eij>0
   cross4+=v*v*w*w*(2/Ei**3-4/(Ei**2*Eij))
 for scale in [1.,10.,100.,500.]:
  F=[scale*(a*Xs[i]+b*Zs[i]) for i in range(2)]
  pol=scale**2*A
  def e(d1,d2):return np.linalg.eigvalsh(H0+d1*F[0]+d2*F[1])[0]
  cross=e(1,1)-e(1,0)-e(0,1)+e(0,0)
  if scale==10: assert abs(cross-scale**4*cross4)<1e-11
  static.append(dict(delta=delta,scale=scale,polarization_exact=e(1,0),leading=-pol,cross_energy=cross,cross_fourth_order=scale**4*cross4,all_same_syndrome_energies=sorted(set(np.diag(H0).tolist()))))
  for ratio in [.1,1.,10.]:
   t=ratio*pol
   H=np.kron(H0,np.eye(16))-t*np.kron(np.eye(16),hop)+np.kron(F[0],dA)+np.kron(F[1],dB)
   Hub=-t*hop-pol*(dA@dA+dB@dB)
   energies=[];hubenergies=[];gs=None
   for n0 in range(5):
    ids=np.where(np.diag(Ntot)==n0)[0]
    full=np.array([i*16+j for i,j in product(range(16),ids)])
    ev,u=eigh(H[np.ix_(full,full)]);energies.append(float(ev[0]));hubenergies.append(float(np.linalg.eigvalsh(Hub[np.ix_(ids,ids)])[0]))
    if n0==2:
     gs=np.zeros(256);gs[full]=u[:,0]
     gap=ev[1]-ev[0]; spinids=np.where((np.diag(Ntot)==2)&(np.diag(spin2)==2))[0];si=[i*16+j for i,j in product(range(16),spinids)]
     sgap=float(np.linalg.eigvalsh(H[np.ix_(si,si)])[0]-ev[0])
   assert abs(energies[0]-energies[4])<1e-10 and abs(energies[1]-energies[3])<1e-10
   Z=float(np.sum(abs(gs[:16])**2))
   bind=energies[2]+energies[0]-2*energies[1]
   pairrho=float(gs@np.kron(np.eye(16),pair)@gs)
   single=float(gs@np.kron(np.eye(16),hop)@gs)
   var=float(gs@np.kron(np.eye(16),dA@dA)@gs)
   # charge-changing curvature and zero-chemical-potential spectral gaps
   controls.append(dict(delta=delta,scale=scale,t=t,t_over_pol=ratio,pol=pol,ground_by_number=energies,Hubbard_ground_by_number=hubenergies,relative_Hubbard_error=max(abs(np.array(energies)-hubenergies))/pol,pair_binding=bind,spin_gap=sgap,single_charge_gap=energies[1]-energies[2],pair_charge_gap=energies[0]-energies[2],singlet_sector_gap=float(gap),wen_vacuum_probability=Z,pair_coherence=pairrho,single_coherence=single,local_charge_variance=var))
print(json.dumps(dict(g=g,K=K,charges=q0,logical_density_coefficients=C.tolist(),rank=int(np.linalg.matrix_rank(C)),induced_density_Gram=gram.tolist(),gram_eigenvalues=np.linalg.eigvalsh(gram).tolist(),static_controls=static,dynamic_controls=controls,scope='exact two-active-site syndrome orbit coupled to genuinely hopping exterior CAR modes; no full Wilson phase claim'),indent=2))
