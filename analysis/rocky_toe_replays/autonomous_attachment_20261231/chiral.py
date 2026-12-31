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
# Freeze flavors -9,+8, retain complete spin doublets of -5,-1,+7; full projected H4.
active=np.array([x<<2 for x in range(64)])
H=H4[active,:][:,active].tocsc()
q3=charge[active];s3=spin2[active];num=np.array([i.bit_count() for i in range(64)])
qmode=np.repeat([-5,-1,7],2)
assert np.max(abs((H@diags(q3.astype(float))-diags(q3.astype(float))@H).data),initial=0)<1e-12
loc=H[:,0].toarray().ravel();loc[num!=4]=0
scale=max(abs(loc));loc/=np.linalg.norm(loc)
from collections import defaultdict
by=defaultdict(list)
for a in range(64):by[(int(q3[a]),int(s3[a]))].append(a)
states=[(a,b,c) for a in range(64) for b in range(64) for c in by[(-int(q3[a]+q3[b]),-int(s3[a]+s3[b]))]]
dim=len(states);ix={x:i for i,x in enumerate(states)}
rr=[];cc=[];vv=[];hr=[];hc=[];hv=[]
for col,st in enumerate(states):
 for site,x in enumerate(st):
  for j in range(H.indptr[x],H.indptr[x+1]):
   y=H.indices[j];new=list(st);new[site]=y
   rr.append(ix[tuple(new)]);cc.append(col);vv.append(H.data[j])
 # full CAR on open 3-site chain
 occ=sum(x<<(6*i) for i,x in enumerate(st))
 for site in [0,1]:
  for m in range(6):
   a=6*site+m;b=a+6
   if (occ>>a&1)==(occ>>b&1):continue
   dest=occ^(1<<a)^(1<<b)
   new=tuple((dest>>(6*i))&63 for i in range(3))
   sg=(-1)**((occ&(((1<<b)-1)^((1<<(a+1))-1))).bit_count())
   assert q3[new[site]]-q3[st[site]] in [qmode[m],-qmode[m]]
   hr.append(ix[new]);hc.append(col);hv.append(sg)
A3=coo_matrix((vv,(rr,cc)),shape=(dim,dim)).tocsr()
T3=coo_matrix((hv,(hr,hc)),shape=(dim,dim)).tocsr()
assert np.max(abs((A3-A3.T).data),initial=0)<1e-12 and np.max(abs((T3-T3.T).data),initial=0)<1e-12
states=np.array(states);EL=q3[states[:,0]];ER=q3[states[:,0]]+q3[states[:,1]]
EL2=EL**2;ER2=ER**2;E=diags((EL2+ER2).astype(float))
initial=np.zeros((dim,2),complex)
for a,v in enumerate(loc):
 if abs(v)>0:initial[ix[(a,0,0)],0]=v
initial[ix[(0,0,0)],1]=1
controls=[]
for t0,k0 in [(0.,0.),(.1,0.),(.1,.1),(.4,0.),(.4,.1),(.4,.5),(1.,.1)]:
 HH=A3-t0*scale*T3+k0*scale*E
 HH=(HH-diags(np.full(dim,HH.diagonal()[0])))/scale
 UU=expm_multiply(-1j*HH,initial,start=0,stop=16,num=81,endpoint=True)
 prob=abs(UU[:,:,0])**2;ref=abs(UU[:,:,1])**2
 assert np.max(abs(prob.sum(axis=1)-1))<1e-8
 tvs=[]
 for site in [1,2]:
  bd=states[:,site];tv=np.array([.5*np.sum(abs(np.bincount(bd,weights=a,minlength=64)-np.bincount(bd,weights=b,minlength=64))) for a,b in zip(prob,ref)])
  tvs.append(tv)
 if t0==0: assert max(tvs[1])<1e-8
 p4far=prob@((num[states[:,2]]==4)&(q3[states[:,2]]==0)).astype(float)
 controls.append(dict(t_over_scale=t0,kappa_over_scale=k0,max_middle_TV=float(max(tvs[0])),max_far_TV=float(max(tvs[1])),max_E12=float(max(prob@EL2)),max_E23=float(max(prob@ER2)),max_far_local_quartet=float(max(p4far)),middle_TV=tvs[0].tolist(),far_TV=tvs[1].tolist(),E12=(prob@EL2).tolist(),E23=(prob@ER2).tolist()))
 print('chain',t0,k0,dim,max(tvs[0]),max(tvs[1]),max(prob@ER2),flush=True,file=__import__('sys').stderr)
# Pure quartet transfer band for arbitrary periodic N, number-conserving comparator.
from fractions import Fraction
from math import prod
bands=[]
for qs in [(-9,-5,7,7),(-5,-1,-1,7)]:
 C4=sum(Fraction(1,prod(sum(qs[j] for j in p[:k])**2 for k in [1,2,3])) for p in it.permutations(range(4)))
 C2=sum(Fraction(1,q*q) for q in qs)
 # Pure hopping with one quartet: all empty adjacent sites give the same second-order shift.
 # Finite periodic chain has degree 2, so no relative detuning; open chain boundaries differ.
 for L in [6,10,18,34]:
  kap=10.;t=.1;J=float(C4)*t**4/kap**3;shift=-2*float(C2)*t*t/kap
  k=2*np.pi*np.arange(L)/L
  M=np.eye(L)*shift
  for i in range(L):M[i,(i+1)%L]=-J;M[(i+1)%L,i]=-J
  e=np.linalg.eigvalsh(M);target=np.sort(shift-2*J*np.cos(k))
  assert max(abs(e-target))<1e-15
  bands.append(dict(charges=qs,L=L,C4=str(C4),C2=str(C2),hopping=J,second_order_shift=shift,bandwidth=4*J,vmax=2*J,dispersion_residual=float(max(abs(e-target)))))
# Include exactly generated diagonal energy in virtual electric denominators.
diagonal=H4.diagonal()
dressed=[];partition_bounds=[]
for modes in [(0,3,6,7),(2,4,5,7)]:
 qs=tuple(int(q[j]) for j in modes);full=sum(1<<j for j in modes)
 shifts=[]
 # Every distribution of the four labeled particles over arbitrarily many occupied sites
 # corresponds to a partition into <=4 nonempty blocks.
 parts=set()
 for lab in product(range(4),repeat=4):
  blocks=tuple(sorted(tuple(i for i,x in enumerate(lab) if x==k) for k in set(lab)))
  if len(blocks)>1:parts.add(blocks)
 for blocks in parts:
  dlt=sum(diagonal[sum(1<<modes[i] for i in b)] for b in blocks)-diagonal[full]-(len(blocks)-1)*diagonal[0]
  shifts.append(float(dlt))
 partition_bounds.append(dict(charges=qs,partitions=len(parts),min_onsite_detuning=min(shifts),max_onsite_detuning=max(shifts)))
 for kap in [.1,1.,10.,100.]:
  den={}
  for k0 in [1,2,3]:
   for subset in it.combinations(range(4),k0):
    bits=sum(1<<modes[i] for i in subset)
    delta=float(diagonal[bits]+diagonal[full^bits]-diagonal[full]-diagonal[0])
    den[tuple(subset)]=kap*sum(qs[i] for i in subset)**2+delta
  if min(den.values())<=0:
   dressed.append(dict(charges=qs,kappa=kap,min_denominator=min(den.values()),stable=False));continue
  amp=sum(1/prod(den[tuple(sorted(p[:k]))] for k in [1,2,3]) for p in it.permutations(range(4)))
  shift=-2*sum(1/den[(i,)] for i in range(4))
  dressed.append(dict(charges=qs,kappa=kap,min_denominator=min(den.values()),stable=True,coefficient_times_t4=amp,scaled_kappa3=amp*kap**3,second_order_shift_times_t2=shift))
print(json.dumps(dict(local_active_dimension=64,local_scale=float(scale),chain_dimension=dim,controls=controls,quartet_bands=bands,dressed_quartet_coefficients=dressed,partition_bounds=partition_bounds,scope='three active spinful flavors frozen others; actual 3-cell gauge chain; pure quartet direct-transfer with derived H4 diagonal comparator'),indent=2))
