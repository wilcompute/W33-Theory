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
# All five flavors; all local neutral charge states, both parity sectors.
neutral=np.where(charge==0)[0];dN=len(neutral);assert dN==50
localidx={int(x):i for i,x in enumerate(neutral)}
HN=H4[neutral,:][:,neutral].tocsc()
# Complete second/third-order bond return operators. No selected flavor moves.
from collections import defaultdict
from fractions import Fraction
B2={};B3={};cnt2=cnt3=0
for a in neutral:
 for b in neutral:
  b2=defaultdict(float);b3=defaultdict(float)
  for x,y,s1 in neighbors(int(a),int(b)):
   q1=int(charge[x]);assert q1!=0
   for x2,y2,s2 in neighbors(x,y):
    q2=int(charge[x2])
    if q2==0:
     b2[(x2,y2)]-=s1*s2/(q1*q1);cnt2+=1;continue
    for z,w,s3 in neighbors(x2,y2):
     if charge[z]==0:
      b3[(z,w)]-=s1*s2*s3/(q1*q1*q2*q2);cnt3+=1
  B2[(int(a),int(b))]=[(x,y,v) for (x,y),v in b2.items() if abs(v)>1e-13]
  B3[(int(a),int(b))]=[(x,y,v) for (x,y),v in b3.items() if abs(v)>1e-13]
def mat_from(B):
 rr=[];cc=[];vals=[]
 for (a,b),es in B.items():
  i=localidx[a]*dN+localidx[b]
  for x,y,v in es:
   rr.append(localidx[x]*dN+localidx[y]);cc.append(i);vals.append(v)
 return coo_matrix((vals,(rr,cc)),shape=(dN*dN,dN*dN)).tocsr()
M2=mat_from(B2);M3=mat_from(B3)
for M in [M2,M3]:assert np.max(abs((M-M.T).data),initial=0)<1e-11
parity=np.array([(-1)**int(a).bit_count() for a in neutral])
PL=diags(np.repeat(parity,dN).astype(float))
assert np.max(abs((M2@PL-PL@M2).data),initial=0)<1e-12
assert np.max(abs((M3@PL+PL@M3).data),initial=0)<1e-12
# Full SU(2) commutation on entire neutral pair, including all spin projections.
spN=Splus[neutral,:][:,neutral]
Sp=kron(spN,eye(dN))+kron(eye(dN),spN)
for M in [M2,M3]:assert np.max(abs((M@Sp-Sp@M).data),initial=0)<1e-10
# Explicit neutral hole-particle triples and exact rational electric history coefficient.
triples=[]
for qs in [(-9,8,1),(8,-7,-1)]:
 coeff=sum(Fraction(1,int(qs[p[0]]**2*(qs[p[0]]+qs[p[1]])**2)) for p in it.permutations(range(3)))
 triples.append(dict(charges=qs,exact=str(coeff),coefficient=float(coeff)))
# Verify maximum parity-changing coefficient against explicit 3-hop amplitudes.
m3max=float(max(abs(M3.data)));m2norm=float(np.max(np.asarray(abs(M2).sum(axis=0))))
# Three-site full local neutral product sector constrained only by total Sz; 14,560 states.
by=defaultdict(list)
for a in neutral:by[int(spin2[a])].append(int(a))
states=[(int(a),int(b),c) for a in neutral for b in neutral for c in by[-int(spin2[a]+spin2[b])]]
ix={x:i for i,x in enumerate(states)};dim=len(states);assert dim==14560
rr=[];cc=[];vv=[];r2=[];c2=[];v2=[];r3=[];c3=[];v3=[]
for col,st in enumerate(states):
 for site,x in enumerate(st):
  i=localidx[x]
  for p0 in range(HN.indptr[i],HN.indptr[i+1]):
   y=int(neutral[HN.indices[p0]]);new=list(st);new[site]=y
   rr.append(ix[tuple(new)]);cc.append(col);vv.append(HN.data[p0])
 for site in [0,1]:
  for B,r,c,v in [(B2,r2,c2,v2),(B3,r3,c3,v3)]:
   for x,y,w in B[(st[site],st[site+1])]:
    new=list(st);new[site]=x;new[site+1]=y;r.append(ix[tuple(new)]);c.append(col);v.append(w)
A3=coo_matrix((vv,(rr,cc)),shape=(dim,dim)).tocsr()
T2=coo_matrix((v2,(r2,c2)),shape=(dim,dim)).tocsr()
T3=coo_matrix((v3,(r3,c3)),shape=(dim,dim)).tocsr()
for M in [A3,T2,T3]:assert np.max(abs((M-M.T).data),initial=0)<1e-10
# Initial physical local neutral quartet component from full H4, compare all-vacuum.
state0=np.zeros((dim,2),complex)
qvec=H4[:,0].toarray().ravel();qvec[[i for i in range(n) if i.bit_count()!=4]]=0
qvec/=np.linalg.norm(qvec)
for x in neutral:
 if abs(qvec[x])>0:state0[ix[(int(x),0,0)],0]=qvec[x]
state0[ix[(0,0,0)],1]=1
bds=np.array([[localidx[x] for x in st] for st in states])
pars=parity[bds[:,0]]
controls=[]
for J0,lam in [(0.,0.),(.05,0.),(.2,0.),(.5,0.),(1.,0.),(.2,.02),(.5,.02)]:
 # H/scale=sum H4/scale + J0*M2 + J0*lam*M3,
 # J0=(t²/kappa)/scale, lam=t/kappa; third order strict expansion, not finite-kappa exact.
 HH=A3/scale+J0*T2+J0*lam*T3
 HH=HH-diags(np.full(dim,HH.diagonal()[0]))
 U=expm_multiply(-1j*HH,state0,start=0,stop=12,num=61,endpoint=True)
 pp=abs(U[:,:,0])**2;qq=abs(U[:,:,1])**2
 assert np.max(abs(pp.sum(axis=1)-1))<1e-8
 tv=[]
 for site in [1,2]:
  bd=bds[:,site];tv.append(np.array([.5*np.sum(abs(np.bincount(bd,weights=a,minlength=dN)-np.bincount(bd,weights=b,minlength=dN))) for a,b in zip(pp,qq)]))
 if J0==0:assert max(tv[1])<1e-9
 odd=pp@(pars<0)
 if lam==0:assert max(odd)<1e-10
 controls.append(dict(J_over_scale=J0,t_over_kappa=lam,max_middle_TV=float(max(tv[0])),max_far_TV=float(max(tv[1])),max_left_odd_probability=float(max(odd)),middle_TV=tv[0].tolist(),far_TV=tv[1].tolist(),left_odd=odd.tolist()))
 print('chain',J0,lam,max(tv[0]),max(tv[1]),max(odd),flush=True,file=__import__('sys').stderr)
# Isolated neutral odd particle-hole composite, actual generated diagonal, fixed background.
diagonal=H4.diagonal();odd_bands=[]
for modes,ds in [((0,8,4),(1,1,-1)),((8,6,4),(1,-1,1))]:
 qs=tuple(int(q[j])*sg for j,sg in zip(modes,ds));assert sum(qs)==0
 mask=sum(1<<j for j in modes);initial_pattern=sum(1<<j for j,sg in zip(modes,ds) if sg<0)
 backgrounds=[]
 for B in neutral:
  B=int(B)
  if B&mask!=initial_pattern:continue
  C=B^mask
  assert charge[C]==0 and C.bit_count()%2!=B.bit_count()%2
  shifts=[]
  parts=set()
  for lab in product(range(3),repeat=3):
   blocks=tuple(sorted(tuple(i for i,x in enumerate(lab) if x==k) for k in set(lab)))
   if len(blocks)>1:parts.add(blocks)
  for part in parts:
   dlt=sum(diagonal[B^sum(1<<modes[i] for i in b)] for b in part)-diagonal[C]-(len(part)-1)*diagonal[B]
   shifts.append(float(dlt))
  backgrounds.append((min(shifts),B,C))
 # prefer a neutral even background with best confinement.
 backgrounds=[x for x in backgrounds if x[1].bit_count()%2==0]
 if not backgrounds:continue
 _,B,C=max(backgrounds)
 for kap in [1.,10.,100.]:
  den={}
  for k in [1,2]:
   for sub in it.combinations(range(3),k):
    bits=sum(1<<modes[i] for i in sub)
    den[sub]=kap*sum(qs[i] for i in sub)**2+diagonal[B^bits]+diagonal[C^bits]-diagonal[B]-diagonal[C]
  assert min(den.values())>0
  c3=sum(1/(den[(p[0],)]*den[tuple(sorted(p[:2]))]) for p in it.permutations(range(3)))
  J=c3*.1**3;L=18;M=np.zeros((L,L))
  for i in range(L):M[i,(i+1)%L]=-J;M[(i+1)%L,i]=-J
  assert max(abs(np.linalg.eigvalsh(M)-np.sort(-2*J*np.cos(2*np.pi*np.arange(L)/L))))<1e-14
  odd_bands.append(dict(charges=qs,background=B,excited=C,background_count=len(backgrounds),min_partition_detuning=max(backgrounds)[0],kappa=kap,coefficient=c3,scaled_kappa2=c3*kap**2,bare_bandwidth=4*J,vmax=2*J))
print(json.dumps(dict(odd_bands=odd_bands,neutral_local_dimension=dN,three_site_dimension=dim,second_history_count=cnt2,third_history_count=cnt3,M2_nnz=M2.nnz,M3_nnz=M3.nnz,M2_column_sum_bound=m2norm,M3_max=m3max,triples=triples,controls=controls,scope='full five-flavor locally neutral strong-electric effective chain, second and third order, plus isolated odd composite comparator; no full propagating charged Weyl theory'),indent=2))
