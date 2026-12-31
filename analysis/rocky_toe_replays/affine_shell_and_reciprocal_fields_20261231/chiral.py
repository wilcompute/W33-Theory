"""Complete strong-Wen local operator and moving compact-link matter comparator."""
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
# Complete fourth-order degenerate perturbation theory in an actual local Wen environment.
# The environment Schmidt partner is dimension 2; projectors act on full atom.
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.sparse import block_diag
from collections import defaultdict
Xw=3/np.sqrt(2)*(U0.T@(d[0]@c[0]+d[1]@c[1]-I)@U0)
Yw=6/np.sqrt(2)*U0.T@(d[2]@c[2]+d[3]@c[3]-I-(d[0]@c[0]+d[1]@c[1]-I)/2)@U0
P=U0@U0.T;A=U0@Xw@U0.T;B=U0@Yw@U0.T
# environment uses transpose of physical frame matrices (not an arbitrary axis choice).
Bell=(U0/np.sqrt(2)).reshape(-1)
spin2=np.rint(2*Sz).astype(int)
idsmap=defaultdict(list)
for i in range(n):idsmap[(int(charge[i]),int(spin2[i]))].append(i)
g=10.;K=1.
# Strong physical Wen endpoint K=1. Exact H4 on all exterior occupations using V².
# R on odd states = I/4, R on even states = (I-Pbell)/4-P8/8.
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from collections import defaultdict
Bvec=Bell
B8=(A@B@U0/np.sqrt(2)).reshape(-1)
assert abs(Bvec@B8)<1e-12 and abs(B8@B8-1)<1e-12
# Actual two-hop CAR action, atom occupies low 10 bits and exterior upper 10.
def neighbors(a,x):
 occ=a|(x<<N)
 for j in range(N):
  if ((a>>j)&1)==((x>>j)&1):continue
  sg=(-1)**((occ&(((1<<(N+j))-1)^((1<<(j+1))-1))).bit_count())
  yield a^(1<<j),x^(1<<j),sg
rows=[];cols=[];vals=[]
for x in range(n):
 terms=defaultdict(float)
 for ie,v in enumerate(Bvec):
  if abs(v)<1e-14:continue
  a=ie//2;e=ie%2
  for a1,x1,s1 in neighbors(a,x):
   for a2,x2,s2 in neighbors(a1,x1):
    terms[(a2*2+e)*n+x2]+=v*s1*s2
 for row,value in terms.items():
  if abs(value)>1e-13:rows.append(row);cols.append(x);vals.append(value)
Z=coo_matrix((vals,(rows,cols)),shape=(2*n*n,n)).tocsr()
# Pbell and P8 return matrices. Build sparse contraction rather than dense V.
C0=csr_matrix((n,n));C8=csr_matrix((n,n))
for ie,v in enumerate(Bvec):
 if abs(v)>1e-14:C0+=v*Z[ie*n:(ie+1)*n,:]
for ie,v in enumerate(B8):
 if abs(v)>1e-14:C8+=v*Z[ie*n:(ie+1)*n,:]
assert np.max(abs((C0-5*I).data),initial=0)<1e-12
H4=(-(Z.T@Z)+2*(C0.T@C0))/64+(C8.T@C8)/128
H4=H4.tocsr();H4.data[abs(H4.data)<1e-13]=0;H4.eliminate_zeros()
assert np.max(abs((H4@Q-Q@H4).data),initial=0)<1e-12
assert np.max(abs((H4@S2-S2@H4).data),initial=0)<1e-12
assert np.max(abs((H4-H4.T).data),initial=0)<1e-12
# Verify against previous limiting case: neutral Sz0, vacuum quartet.
nid=np.where((charge==0)&(spin2==0))[0];Hloc=H4[nid,:][:,nid].toarray()
ev,u=eigh(Hloc);iv=int(np.where(nid==0)[0][0]);scale=max(abs(Hloc[:,iv]-np.eye(len(nid))[:,iv]*Hloc[iv,iv]))
times=np.linspace(0,30,601)
psi=u@(np.exp(-1j*(ev[:,None]-ev[0])*times[None,:]/scale)*(u[iv,:][:,None]))
p4=np.max(np.sum(abs(psi[[i for i,x in enumerate(nid) if int(x).bit_count()==4],:])**2,axis=0))
assert abs(p4-.800679835568455)<1e-9
# Frozen odd-composite sectors recognized earlier; only H4 generated diagonal retained.
# Fixed excitations above neutral even per-site background; full fermion signs.
from scipy.sparse.linalg import eigsh
from math import prod
from fractions import Fraction
from itertools import combinations,permutations
def car_step(bits,j,create):
 if bool(bits>>j&1)==create:return None
 return bits^(1<<j),(-1)**((bits&((1<<j)-1)).bit_count())
def hopping(bits,a,b): # c_a† c_b
 z=car_step(bits,b,False)
 if z is None:return None
 x,s=z;z=car_step(x,a,True)
 if z is None:return None
 return z[0],s*z[1]
diag=H4.diagonal()
specs=[((0,8,4),(1,1,-1),116),((8,6,4),(1,-1,1),202)]
channels=[]
for modes,ds,B in specs:
 mask=sum(1<<j for j in modes);C=B^mask
 qs=tuple(int(q[j])*s for j,s in zip(modes,ds));assert sum(qs)==0
 assert charge[B]==charge[C]==0 and B.bit_count()%2==0 and C.bit_count()%2==1
 # Actual local diagonal energy referred to a linear chemical weighting of 0/3 excitations.
 delta={}
 for r in [1,2]:
  for sub in combinations(range(3),r):
   sm=sum(1<<modes[i] for i in sub)
   delta[sub]=float(diag[B^sm]-diag[B]-r/3*(diag[C]-diag[B]))
 Cneg=max(0.,-min(delta.values()))
 # For coordination z=6, sum q_x² <= 2z sum E²; defect sites <= sum q_x².
 kap=10.;t=.1
 den={}
 for r in [1,2]:
  for sub in combinations(range(3),r):
   den[sub]=kap*sum(qs[i] for i in sub)**2+delta[sub]+delta[tuple(i for i in range(3) if i not in sub)]
 assert min(den.values())>0 and kap-12*Cneg>0
 S2coef=sum(1/den[(i,)] for i in range(3))
 J3coef=sum(1/(den[(p[0],)]*den[tuple(sorted(p[:2]))]) for p in permutations(range(3)))
 # Verify signed actual microscopic path amplitude on two-site physical occupations.
 ini=C|(B<<N);fin=B|(C<<N);hs=[]
 for order in permutations(range(3)):
  x=ini;s=1
  for i in order:
   j=modes[i];src=j if ds[i]>0 else N+j;dst=N+j if ds[i]>0 else j
   x,ss=hopping(x,dst,src);s*=ss
  assert x==fin
  hs.append(s)
 assert len(set(hs))==1
 sign=hs[0]
 channels.append(dict(modes=modes,occupation_changes=ds,charges=qs,background=B,excited=C,kappa=kap,t=t,negative_local_detuning_bound=Cneg,isolated_gauge_gap_lb=kap-12*Cneg,denominators=[float(x) for x in den.values()],second_order_coefficient=S2coef,third_order_coefficient=J3coef,microscopic_path_sign=sign,J=t**3*J3coef,W=2*t*t*S2coef,repulsion_to_hop=2*S2coef/(t*J3coef)))
# Periodic 3D cubic lattice L4; two odd composites (fixed M=2). Leading strong-recovery Hamiltonian.
L=4;Ns=L**3
idx=lambda x,y,z:(x%L)*L*L+(y%L)*L+z%L
xyz=list(product(range(L),repeat=3));edges=[(idx(*x),idx(*(tuple(x[j]+int(j==axis) for j in range(3))))) for x in xyz for axis in range(3)]
assert len(edges)==3*Ns
states=[(1<<a)|(1<<b) for a,b in combinations(range(Ns),2)]
ix={x:i for i,x in enumerate(states)};dim=len(states)
# Adjacent-site effective hopping sign test on actual microscopic CAR paths for random placements.
rng=np.random.default_rng(11);signchecks=0
for spec,ch in zip(specs,channels):
 modes,ds,B=spec;C=ch['excited'];sg0=ch['microscopic_path_sign']
 for _ in range(200):
  a,b=edges[int(rng.integers(len(edges)))];other=int(rng.choice([i for i in range(Ns) if i not in [a,b]]))
  bits=(1<<a)|(1<<other)
  actual=sum((C if bits>>i&1 else B)<<(N*i) for i in range(Ns))
  expected,scomp=hopping(bits,b,a)
  for order in permutations(range(3)):
   x=actual;s=1
   for i in order:
    j=modes[i];src=N*a+j if ds[i]>0 else N*b+j;dst=N*b+j if ds[i]>0 else N*a+j
    x,ss=hopping(x,dst,src);s*=ss
   fin=sum((C if expected>>i&1 else B)<<(N*i) for i in range(Ns))
   assert x==fin and s==sg0*scomp
   signchecks+=1
# Closed exchange of two composites around square: physical CAR sign -1, no spinor/chiral interpretation.
square=[idx(0,0,0),idx(1,0,0),idx(1,1,0),idx(0,1,0)]
a,b,c0,d0s=square;bits=(1<<a)|(1<<c0);initial=bits;sgn=1
for src,dst in [(a,b),(c0,d0s),(b,c0),(d0s,a)]:
 bits,sg=hopping(bits,dst,src);sgn*=sg
assert bits==initial and sgn==-1
# Two-particle Hamiltonian in units J. Remove constant chemical shift -z t² S2 per particle.
rr=[];cc=[];vv=[];adj=[]
for col,bits in enumerate(states):
 adj.append(sum(bool(bits>>a&1) and bool(bits>>b&1) for a,b in edges))
 for a,b in edges:
  for src,dst in [(a,b),(b,a)]:
   hop=hopping(bits,dst,src)
   if hop:
    x,sg=hop;rr.append(ix[x]);cc.append(col);vv.append(-sg)
Ht=coo_matrix((vv,(rr,cc)),shape=(dim,dim)).tocsr();adj=np.array(adj,float)
assert max(abs((Ht-Ht.T).data),initial=0)==0 if (Ht-Ht.T).nnz else True
# free two-fermion cubic spectrum (spin-polarized single composite species).
mom=np.array(list(product(range(L),repeat=3)))*2*np.pi/L;eps=-2*np.cos(mom).sum(axis=1)
free_min=float(np.sort(eps)[:2].sum())
# Repulsion controls: ground pair-at-contact weight, low spectrum, energy cost.
controls=[]
for u in sorted(set([0.,1.,10.]+[x['repulsion_to_hop'] for x in channels])):
 HH=Ht+diags(u*adj)
 ev,vec=eigsh(HH,k=8,which='SA',tol=1e-10,v0=np.random.default_rng(23).normal(size=dim));order=np.argsort(ev);ev=ev[order];vec=vec[:,order]
 assert ev[0]>=free_min-1e-8
 resid=float(max(np.linalg.norm(HH@vec-vec*ev,axis=0)))
 assert resid<1e-7
 controls.append(dict(W_over_J=u,ground=float(ev[0]),free_ground=free_min,adjacent_probability=float(np.sum(adj*abs(vec[:,0])**2)),low_spectrum=ev.tolist(),residual=resid))
# High repulsively-bound adjacent pair band. Triangle-free cubic lattice forbids one-hop P_adj H P_adj.
adjids=np.where(adj>0)[0];sepids=np.where(adj==0)[0];assert len(adjids)==len(edges)
assert Ht[adjids,:][:,adjids].nnz==0
Bpair=Ht[sepids,:][:,adjids];Kpair=(Bpair.T@Bpair).toarray();kspec=np.linalg.eigvalsh(Kpair)
pairbands=[]
for ch in channels:
 u=ch['repulsion_to_hop'];HH=Ht+diags(u*adj)
 ev,vec=eigsh(HH,k=6,which='LA',tol=1e-11,v0=np.random.default_rng(12).normal(size=dim))
 order=np.argsort(ev)[::-1];ev=ev[order];vec=vec[:,order]
 contact=np.sum(abs(vec[adjids,:])**2,axis=0)
 pred=u+kspec/u
 nearest=np.array([pred[np.argmin(abs(pred-x))] for x in ev])
 # Uniform min-max band gap since ||Ht||<=12; high subspace isolated for u>24.
 assert u>24 and min(contact)>1-1e-3
 pairbands.append(dict(W_over_J=u,number_high_states=len(adjids),rigorous_leading_band_gap_lb=u-24,high_eigenvalues=ev.tolist(),second_order_nearest_prediction=nearest.tolist(),max_error=float(max(abs(ev-nearest))),min_contact=float(min(contact)),leading_bandwidth_over_J=float(np.ptp(kspec)/u)))
print(json.dumps(dict(pairbands=pairbands,pair_rotation_spectrum_min_max=[float(min(kspec)),float(max(kspec))],channels=channels,sign_checks=signchecks,square_exchange_sign=sgn,L=L,sites=Ns,two_composite_dimension=dim,controls=controls,scope='frozen-background odd neutral composite strong gauge perturbation; cubic 3D reciprocal band, exchange signs and two-composite repulsion, not Weyl or SM'),indent=2))
