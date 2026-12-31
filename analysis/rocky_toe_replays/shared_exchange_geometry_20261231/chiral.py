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
# Elementary normal exchange c†a+a†c and all minimal, charge-neutral four-mode conversions.
# Full atomic charged resolvents, no free approximation.
from itertools import combinations,permutations
move_patterns=[]
for ids in combinations(range(10),4):
 for signs in product([1,-1],repeat=4): # + means atom creation, exterior annihilation
  if signs[0]!=1:continue
  qs=[int(q[j])*s for j,s in zip(ids,signs)]
  ss=[(1-2*(j%2))*s for j,s in zip(ids,signs)]
  if sum(qs)!=0 or sum(ss)!=0:continue
  if any(sum(qs[i] for i in z)==0 for k in [1,2,3] for z in combinations(range(4),k)):continue
  move_patterns.append((ids,signs))
print("minimal patterns",len(move_patterns),file=__import__('sys').stderr)
def bath_step(bits,j,creation):
 if bool(bits>>j&1)==creation:return None
 return bits^(1<<j),(-1)**((bits&((1<<j)-1)).bit_count())
def transition(ids,signs,g,K):
 start=sum(1<<j for j,s in zip(ids,signs) if s==1)
 finish=sum(1<<j for j,s in zip(ids,signs) if s==-1)
 total=np.zeros((2,2));sum_norm=0.;pieces=[]
 for order in permutations(range(4)):
  x=start;Qcur=Scur=0;v=U0.copy();sgn=1
  for r,i in enumerate(order):
   j=ids[i];s=signs[i];creation=s==1
   sgn*=(-1)**(r+(s==-1)) # atom-first tensor Jordan-Wigner sign
   x,bsgn=bath_step(x,j,not creation);sgn*=bsgn
   v=(d[j] if creation else c[j])@v
   Qcur+=s*int(q[j]);Scur+=s*(1-2*(j%2))
   if r<3:
    assert Qcur!=0
    ix,ev,vec=spectral(Qcur,Scur)
    ww=vec.T@v[ix,:]
    v=np.zeros_like(v);v[ix,:]=vec@(ww/(g*(ev+2)+4*K)[:,None])
  assert x==finish and Qcur==Scur==0
  M=-sgn*(U0.T@v);total+=M;sum_norm+=np.linalg.norm(M);pieces.append(float(np.trace(M)/2))
 return total,sum_norm,pieces
controls=[]
for g,K in [(1.,.1),(10.,1.),(10.,.1),(100.,1.)]:
 for ids,signs in move_patterns:
  M,norm,pieces=transition(ids,signs,g,K)
  R,_,_=transition(ids,tuple(-s for s in signs),g,K)
  assert np.linalg.norm(M-R.T)<1e-11
  scalar=float(np.trace(M)/2)
  controls.append(dict(g=g,K=K,modes=ids,atom_changes=signs,charge_changes=[int(q[j])*s for j,s in zip(ids,signs)],matrix=M.tolist(),scalar=scalar,traceless_norm=float(np.linalg.norm(M-scalar*np.eye(2))),sum_path_norm=norm,path_scalar=pieces,reverse_residual=float(np.linalg.norm(M-R.T))))
# Classification by net flavor occupation changes, modulo conjugation.
classes={}
for ids,signs in move_patterns:
 change=[sum(s for j,s in zip(ids,signs) if j//2==f) for f in range(5)]
 canon=tuple(change if next(x for x in change if x)!=0 and next(x for x in change if x)>0 else [-x for x in change])
 classes.setdefault(canon,0);classes[canon]+=1
print("classes",classes,file=__import__('sys').stderr)
# Exact microscopic overall charge transfer matrix on exterior 10 modes, at leading 4-hop order.
# scalar compression onto Wen ground; exterior fermion phase convention from canonical CAR.
# Build using each orientation and all spectator occupations. Matrix element sign relative to empty spectators.
from scipy.sparse import coo_matrix
rows=[];cols=[];vals=[]
reps=[x for x in controls if x['g']==10 and x['K']==1]
for rec in reps:
 ids=rec['modes'];signs=rec['atom_changes'];base=sum(1<<j for j,s in zip(ids,signs) if s==1)
 mask=sum(1<<j for j in ids)
 def phase(bits):
  s=1
  for j,z in zip(ids,signs):
   bits,p=bath_step(bits,j,z==-1);s*=p
  return bits,s
 _,baseph=phase(base)
 for x in range(1024):
  if x&mask!=base:continue
  y,ph=phase(x);amp=rec['scalar']*ph*baseph
  rows.extend([x,y]);cols.extend([y,x]);vals.extend([amp,amp])
He=coo_matrix((vals,(rows,cols)),shape=(1024,1024)).tocsr()
assert np.max(abs((He@Q-Q@He).data),initial=0)<1e-12
assert np.max(abs((He@S2-S2@He).data),initial=0)<1e-11
assert np.linalg.norm((He-He.T).data)<1e-12
# Additional atomic equality: rank of induced charge-conversion moves in exterior flavor space.
CM=sy.Matrix(list(classes));rnk=CM.rank()
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
snf=smith_normal_form(CM,domain=ZZ)
# Class strengths, compare induced spectrum to bare atom quartic.
neutral_ids=np.where(charge==0)[0];eig=np.linalg.eigvalsh(He[neutral_ids,:][:,neutral_ids].toarray())
# Exact homogeneity when g,K are scaled together, and nonzero conversion amplitudes.
for x,y in zip([z for z in controls if z['g']==1],[z for z in controls if z['g']==10 and z['K']==1]):
 assert abs(x['scalar']-1000*y['scalar'])<1e-14
assert min(abs(x['scalar']) for x in reps)>1e-15
# Neutral conversion-only effective dynamics, including actual fermionic signs.
# No ordinary particle-number conservation: vacuum can evolve into neutral 4-particle states.
sub=He[neutral_ids,:][:,neutral_ids].toarray()
ev,U=eigh(sub);ground0=np.zeros(len(neutral_ids));ground0[np.where(neutral_ids==0)[0][0]]=1
unit=max(abs(ev));dyn=[]
for tau in np.linspace(0,30,301):
 psi=U@(np.exp(-1j*ev*tau/unit)*(U.T@ground0))
 probs={str(n0):float(sum(abs(psi[i])**2 for i,x in enumerate(neutral_ids) if int(x).bit_count()==n0)) for n0 in range(11)}
 assert abs(sum(probs.values())-1)<1e-12
 dyn.append(dict(tau=float(tau),occupation_probabilities=probs,mean_exterior_particles=sum(int(k)*v for k,v in probs.items())))
print(json.dumps(dict(dynamics=dyn,pattern_count=len(move_patterns),flavor_classes=[dict(change=k,count=v) for k,v in classes.items()],rank=rnk,smith=[int(snf[i,i]) for i in range(min(snf.shape))],transition_controls=controls,exterior_generated_nonzero_entries=He.nnz,neutral_sector_dimension=len(neutral_ids),neutral_spectrum=eig.tolist(),scope='minimal four-hop static normal exchange induced conversion; scalar toric projection, not full Wilson phase'),indent=2))
