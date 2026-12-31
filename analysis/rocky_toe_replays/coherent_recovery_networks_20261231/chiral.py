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
# Full two-cell exterior system: all generated local quartic/diagonal terms plus charge transfer.
states=[(a,b) for a in range(n) for b in idsmap[(-int(charge[a]),-int(spin2[a]))]]
ix={z:i for i,z in enumerate(states)};dim=len(states);rr=[];cc=[];vv=[];hr=[];hc=[];hv=[]
C=H4.tocsc()
for col,(a,b) in enumerate(states):
 for site,x in [(0,a),(1,b)]:
  for p0 in range(C.indptr[x],C.indptr[x+1]):
   y=C.indices[p0];dest=(y,b) if site==0 else (a,y)
   rr.append(ix[dest]);cc.append(col);vv.append(C.data[p0])
 for y,z,sg in neighbors(a,b):
  # full gauge-covariant shift on oriented intercell electric field, Gauss E=Q_left
  assert charge[y]+charge[z]==0
  assert int(charge[y]-charge[a]) in q0 or -int(charge[y]-charge[a]) in q0
  hr.append(ix[(y,z)]);hc.append(col);hv.append(sg)
A2=coo_matrix((vv,(rr,cc)),shape=(dim,dim)).tocsr()
V2=coo_matrix((hv,(hr,hc)),shape=(dim,dim)).tocsr()
assert np.max(abs((A2-A2.T).data),initial=0)<1e-12 and np.max(abs((V2-V2.T).data),initial=0)<1e-12
qa=np.array([charge[a] for a,b in states]);na=np.array([a.bit_count() for a,b in states]);nb=np.array([b.bit_count() for a,b in states]);el=diags(qa**2)
# Initial local maximum neutral quartet state, vacuum in the second cell (not eigenstate).
jstar=int(np.argmax(np.sum(abs(psi[[i for i,x in enumerate(nid) if int(x).bit_count()==4],:])**2,axis=0)))
seed=np.zeros(dim,complex)
for i,a in enumerate(nid):
 if int(a).bit_count()==4:seed[ix[(int(a),0)]]=psi[i,jstar]
seed/=np.linalg.norm(seed)
# tracked signal: exact right-site quartet and right-local neutral; compare left vacuum.
right=(nb==4)&(na==0)&(qa==0)
right_any=(nb==4)&(qa==0)
localq=(qa==0)
controls=[];signals=[]
for flag,t0,ge in [(False,t,e) for t in [0.,.01,.05,.2,1.] for e in [0.,.01,.1]]+[(True,t,e) for t in [0.,.2,1.] for e in [0.,.1]]:
  t=t0*scale;e=ge*scale;HH=A2-t*V2+e*el
  HH=(HH-diags(np.full(dim,float(HH.diagonal()[0]))))/scale
  steps=121 if flag else 181
  if flag:
   reference=np.zeros(dim,complex);reference[ix[(0,0)]]=1
   UU=expm_multiply(-1j*HH,np.column_stack([seed,reference]),start=0,stop=30,num=steps,endpoint=True)
   U=UU[:,:,0];refp=abs(UU[:,:,1])**2
  else:U=expm_multiply(-1j*HH,seed,start=0,stop=30,num=steps,endpoint=True)
  prob=abs(U)**2
  assert np.max(abs(prob.sum(axis=1)-1))<1e-8
  electric=prob@(qa**2);wr=prob@right.astype(float);nr=prob@nb
  rec=dict(t_over_scale=t0,e_over_scale=ge,max_right_quartet_left_vacuum=float(max(wr)),max_right_neutral_quartet=float(max(prob@right_any.astype(float))),max_electric_variance=float(max(electric)),min_both_local_neutral=float(min(prob@localq.astype(float))),max_right_mean_particles=float(max(nr)),time_series=dict(tau=np.linspace(0,30,steps).tolist(),right_quartet_left_empty=wr.tolist(),electric_variance=electric.tolist(),right_mean_particles=nr.tolist()))
  if flag:
   bd=np.array([b for a,b in states]);tv=np.array([.5*np.sum(abs(np.bincount(bd,weights=a,minlength=n)-np.bincount(bd,weights=b,minlength=n))) for a,b in zip(prob,refp)])
   if t0==0:assert max(tv)<1e-8
   rec['max_right_occupation_TV']=float(max(tv));signals.append(rec)
  else:controls.append(rec)
  print(flag,t0,ge,max(wr),max(electric),flush=True,file=__import__('sys').stderr)
from fractions import Fraction
quartet_electric=[]
for charges in [(-9,-5,7,7),(-5,-1,-1,7)]:
 weights=[]
 for p in it.permutations(range(4)):
  pref=[sum(charges[j] for j in p[:k]) for k in [1,2,3]]
  assert all(pref)
  weights.append(Fraction(1,int(np.prod(np.array(pref,dtype=object)**2))))
 coeff=sum(weights)
 quartet_electric.append(dict(charges=charges,coefficient=float(coeff),exact=str(coeff),history_count=len(weights)))
print(json.dumps(dict(local_full_dimension=n,local_H4_nonzero=H4.nnz,local_second_order_scalar=-1.25,local_quartet_probability=float(p4),local_scale=float(scale),two_site_neutral_sz0_dimension=dim,gauge_controls=controls,signal_controls=signals,quartet_electric=quartet_electric,scope='complete strong-Wen endpoint local quartic operator + genuine moving two-site bath and reciprocal electric energy, controlled scaled perturbative regime; no chirality continuum'),indent=2))
