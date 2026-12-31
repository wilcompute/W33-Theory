import json,itertools as it
from functools import reduce
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
I=np.eye(2); X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
kron=lambda a:reduce(np.kron,a)
G=[kron([X,I]),kron([Y,I]),kron([Z,X]),kron([Z,Y])]
K=reduce(np.matmul,G)
op=lambda inds: kron([inds.get(i,np.eye(4)) for i in range(4)])
Gs=[[op({i:g}) for g in G] for i in range(4)]
A=np.zeros((256,256),complex)
for p in it.permutations(range(4)):
 s=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
 A+=s*op(dict(enumerate(G[j] for j in p)))
L=[sum(op({i:1j*G[a]@G[b]}) for i in range(4)) for a,b in it.combinations(range(4),2)]
C=sum(l@l for l in L);Ks=sum(op({i:K}) for i in range(4))
D=16*np.eye(256)-Ks@Ks;H=C+D
bits=np.array(list(it.product(range(4),repeat=4)));k=np.diag(K).real
mask=(k[bits]>0)@(2**np.arange(4));idx=[np.where(mask==m)[0] for m in range(16)]
B={}
for m in (0,15):
 e,u=np.linalg.eigh(H[np.ix_(idx[m],idx[m])]);B[m]=u[:,e<1e-8]
Ag=B[15].conj().T@A[np.ix_(idx[15],idx[0])]@B[0]/(8*np.sqrt(3))
assert np.allclose(Ag.conj().T@Ag,np.eye(2))
B[15]=B[15]@Ag
def link(a,b,i):
 aa=a^(1<<i);bb=b^(1<<i)
 return sum(np.kron(Gs[i][j][np.ix_(idx[aa],idx[a])],Gs[i][j][np.ix_(idx[bb],idx[b])]) for j in range(4))
def sector(r):
 hs=[]
 V=[[None]*16 for _ in range(16)]
 M=np.zeros((4096,8))
 Os=[[None]*16 for _ in range(16)]
 for m in range(16):
  n=m^r
  hs.append(np.kron(H[np.ix_(idx[m],idx[m])],np.eye(16))+np.kron(np.eye(16),H[np.ix_(idx[n],idx[n])]))
  Os[m^15][m]=sp.csr_matrix((np.kron(A[np.ix_(idx[m^15],idx[m])],A[np.ix_(idx[n^15],idx[n])])/192).real)
  for i in range(4):
   V[m^(1<<i)][m]=sp.csr_matrix(link(m,n,i).real)
  if m in (0,15):
   M[m*256:(m+1)*256,(m//15)*4:(m//15+1)*4]=np.kron(B[m],B[n]).real
 V=sp.bmat(V,format='csr'); H0=sp.block_diag(hs,format='csr').real
 O=sp.bmat(Os,format='csr'); Oground=M.T@O@M
 assert np.allclose(Oground@Oground,np.eye(8))
 # Exact spectral inverse numerically, restrict to excited subspace by zero reciprocal on ground.
 inv=[]
 for block in hs:
  en,u=np.linalg.eigh(block.real);sel=en>1e-7; inv.append((u[:,sel]/en[sel])@u[:,sel].T)
 def R(mat):
  return np.vstack([inv[m]@mat[m*256:(m+1)*256] for m in range(16)])
 VP=V@M
 RV=R(VP)
 T2=-VP.T@RV
 E2=np.trace(T2)/8
 assert np.max(abs(T2-E2*np.eye(8)))<1e-10
 # Feshbach H_eff(E)= -V R V - V R V R V R V - E V R^2 V
 # E=g^2 E2 ; so T4= - V R V R V R V - E2 V R^2 V.
 T4=-RV.T@V@R(V@RV)-E2*(RV.T@RV)
 assert np.max(abs(T4-T4.T))<1e-12
 es,U=np.linalg.eigh(T4)
 Odiag=np.diag(U.T@Oground@U)
 return H0,V,O,M,T4,es,Odiag,Oground

# Rational spectral certificate on nonorthonormal ground columns.
import sympy as sy
import math
from fractions import Fraction
def clean(A,d):
 g=math.gcd(d,int(np.gcd.reduce(A.ravel()))); return (A//g,d//g)
def add(vs):
 vs=list(vs); d=math.lcm(*[d for A,d in vs]); bound=sum(int(np.max(np.abs(A)))*(d//e) for A,e in vs)
 assert bound<2**63, bound
 return clean(sum(A*(d//e) for A,e in vs),d)
def mul(X,Y):
 A,d=X;B,e=Y
 bound=int(np.max(np.abs(A)))*int(np.max(np.abs(B)))*A.shape[1]
 assert bound<2**63,bound
 return clean(A@B,d*e)
def ten(X,Y):
 A,d=X;B,e=Y;return clean(np.kron(A,B),d*e)
def spectral(H,e,ens):
 i=np.eye(len(H),dtype=np.int64);M=i.copy();d=1
 for f in ens:
  if f!=e:M=M@(H-f*i);d*=e-f
 if d<0:M=-M;d=-d
 return clean(M,d)
Sp={}
Bb={}
for m in range(16):
 hm=np.rint(H[np.ix_(idx[m],idx[m])].real).astype(np.int64)
 ens=np.unique(np.rint(np.linalg.eigvalsh(hm)).astype(int))
 Sp[m]={e:spectral(hm,e,ens) for e in ens}
 for e,(n,d) in Sp[m].items():
  assert np.array_equal(hm@n,e*n) and np.array_equal(n@n,d*n)
  assert np.trace(n)>0
 n,d=add(Sp[m].values());assert np.array_equal(n,d*np.eye(16,dtype=np.int64))
 if m in (0,15):
  n,d=Sp[m][0];cols=sy.Matrix(n).rref()[1];assert len(cols)==2;Bb[m]=n[:,cols]
def syM(X):
 a,d=X;return sy.Matrix(a)/d
def exact(r):
 # Use eight independent integer ground columns as coordinates.
 M={}
 for m in (0,15):
  a=np.zeros((256,8),dtype=np.int64)
  a[:,(m//15)*4:(m//15+1)*4]=np.kron(Bb[m],Bb[m^r]);M[m]=a,1
 Z0=(np.zeros((256,8),np.int64),1)
 R={}
 for m in range(16):
  terms=[]
  for e,P in Sp[m].items():
   for f,Q in Sp[m^r].items():
    if e+f:
     n,d=ten(P,Q);terms.append((n,d*int(e+f)))
  R[m]=add(terms)
 V={(m,i):(np.rint(link(m,m^r,i).real).astype(np.int64),1) for m in range(16) for i in range(4)}
 def v(x):
  return {m:add([mul(V[m^(1<<i),i],x.get(m^(1<<i),Z0)) for i in range(4)]) for m in range(16)}
 def rr(x):
  return {m:mul(R[m],x.get(m,Z0)) for m in range(16)}
 def inn(x,y):
  return syM(add([mul((x.get(m,Z0)[0].T,x.get(m,Z0)[1]),y.get(m,Z0)) for m in range(16)]))
 gram=inn(M,M); VP=v(M); RV=rr(VP)
 T2=-gram.inv()*inn(VP,RV);assert T2==-sy.eye(8)/3
 T4=gram.inv()*(-inn(RV,v(rr(v(RV))))+inn(RV,RV)/3)
 # P A P is sign flip, A^2=192 on cell, so product denominator exactly 192.
 om={}
 for m in (0,15):
  n=m^r
  aa=np.rint(A[np.ix_(idx[m],idx[m^15])].real).astype(np.int64)
  bb=np.rint(A[np.ix_(idx[n],idx[n^15])].real).astype(np.int64)
  om[m]=mul((np.kron(aa,bb),192), M[m^15])
 O=gram.inv()*inn(M,om)
 assert O*O==sy.eye(8)
 assert O*T4==T4*O
 eig=T4.eigenvals()
 # Spectral projectors identify orientation-resolved eigenspaces.
 spectrum=[]
 for l,mult in sorted(eig.items()):
  mat=sy.eye(8)
  for x in eig:
   if x!=l:mat=mat*(T4-x*sy.eye(8))/(l-x)
  o=sy.trace(O*mat)
  assert sy.trace(mat)==mult and (mult+o)%2==0
  if r==0 and l==min(eig):
   # Orthogonal projector onto the unique pair ground, reduced to the nonorthonormal one-cell coordinates.
   proj=mat*gram.inv()
   for m in (0,15):
    off=(m//15)*4
    ga=sy.Matrix(Bb[m].T@Bb[m]);gb=ga
    pa=sy.zeros(2);pb=sy.zeros(2)
    for i,j in it.product(range(2),repeat=2):
     pa[i,j]=sum(proj[off+2*i+a,off+2*j+b]*gb[a,b] for a,b in it.product(range(2),repeat=2))
     pb[i,j]=sum(proj[off+2*a+i,off+2*b+j]*ga[a,b] for a,b in it.product(range(2),repeat=2))
    assert pa==ga.inv()/4 and pb==gb.inv()/4
  spectrum.append({'eigenvalue':str(l),'multiplicity':int(mult),'aligned':int((mult+o)/2),'anti_aligned':int((mult-o)/2)})
 return spectrum,T4,gram
out=[]; exactpair=sy.zeros(16); pair=np.zeros((16,16))
for r in (0,15):
 H0,V,O,M,T4,es,Odiag,Og=sector(r)
 print('r',r,'T4',es, 'Odiag',Odiag,flush=True)
 ix=([0,1,4,5,10,11,14,15] if r==0 else [2,3,6,7,8,9,12,13]);pair[np.ix_(ix,ix)]=T4
 cert,T4rat,gram=exact(r);
 for i,j in it.product(range(8),repeat=2):exactpair[ix[i],ix[j]]=T4rat[i,j];
 print('exact spectrum',cert,flush=True)
 rec={'exact_spectrum':cert,'r':r,'fourth_order_eigenvalues':es.tolist(),'fourth_order_orientation_diagonal':Odiag.tolist(),'tests':[]}
 for g in (.2,.4,.8,1.2):
  e,u=eigsh(H0+g*V,k=12,which='SA',tol=1e-11,v0=np.random.default_rng(123).normal(size=H0.shape[0]),ncv=48)
  ix=np.argsort(e);e=e[ix][:8];u=u[:,ix][:,:8]
  orient=np.diag(u.T@(O@u))
  ground_overlap=np.sum((M.T@u)**2,axis=0)
  print(g,e,orient,ground_overlap,flush=True)
  rec['tests'].append({'g':g,'eigenvalues':e.tolist(),'orientation':orient.tolist(),'bare_ground_weight':ground_overlap.tolist()})
 out.append(rec)

# Check unique pair ground and maximal entanglement.
e,u=np.linalg.eigh(pair);w=u[:,0].reshape(4,4)
schmidt=np.linalg.eigvalsh(w@w.T)
assert np.max(abs(schmidt-.25))<1e-10
print('pair Schmidt probabilities',schmidt,flush=True)

# Dimer-dimer interaction on middle cells (open chain coarse blocks).
e,u=np.linalg.eigh(pair)
# one dimer consists of two four-dimensional cells; basis of old pair eigenstates.
ep=e-e[0]
Vmid=sp.kron(sp.kron(sp.eye(4,format='csr'),sp.csr_matrix(pair)),sp.eye(4,format='csr'),format='csr')
U2=np.kron(u,u)
v=U2.T@(Vmid@U2)
print('dimer gap energies',ep)
for i in range(1,16):
 a=i; b=16*i
 print('i=',i, 'gap=',ep[i], 'hopping=',v[a,b], 'onsite_L=',v[b,b]-v[0,0], 'onsite_R=',v[a,a]-v[0,0], 'creation=',v[a,0], 'pair_create=',v[16*i+i,0])
print("vac",v[0,0])

# Exact weak-link transfer map in the nonorthonormal basis.
localgram=sy.diag(*[sy.Matrix(Bb[m].T@Bb[m]) for m in (0,15)])
pairgram=sy.kronecker_product(localgram,localgram)
assert exactpair.T*pairgram==pairgram*exactpair
g=(exactpair+sy.eye(16)/54).nullspace()[0]
norm=(g.T*pairgram*g)[0]
gdual=g.T*pairgram/norm
Pg=g*gdual
Id=sy.eye(16);Q=Id-Pg
vm=sy.kronecker_product(sy.eye(4),exactpair,sy.eye(4))
vmleft=sy.kronecker_product(gdual,Id)
vmright=sy.kronecker_product(Id,g)
hop=vmleft*vm*vmright
mu=(gdual*hop*g)[0]
print('exact mu=',mu,'commutes=',hop*exactpair==exactpair*hop)
print('exact hop identity=',Q*hop*Q==(exactpair-Id/432)*Q/4)
print('left onsite=',sy.kronecker_product(Id,gdual)*vm*sy.kronecker_product(Id,g)==mu*Id)
print('right onsite=',sy.kronecker_product(gdual,Id)*vm*sy.kronecker_product(g,Id)==mu*Id)
assert Q*hop*Q==(exactpair-Id/432)*Q/4
assert sy.kronecker_product(Id,gdual)*vm*sy.kronecker_product(Id,g)==mu*Id
assert sy.kronecker_product(gdual,Id)*vm*sy.kronecker_product(g,Id)==mu*Id
assert hop*Pg==mu*Pg and Pg*hop==mu*Pg
target=ep[-1]
rr=np.add.outer(ep,ep).ravel()
den=np.zeros_like(rr); np.divide(1,target-rr,out=den,where=abs(target-rr)>1e-10)
top=np.arange(10,16)
HL=top*16;HR=top
he2=(v*den[None,:])@v
h2=he2[np.ix_(HR,HL)]
print('second hopping matrix',h2, 'eig=',np.linalg.eigvals(h2))
print('second onsite L', np.linalg.eigvalsh(he2[np.ix_(HL,HL)]))
# Exact rational second-order transfer on the top eigenspace, within two-dimer cluster.
E0=-sy.Rational(1,54); Etop=sy.Rational(1,432); spec=exactpair.eigenvals(); projs={}
for l in spec:
 p=Id
 for k0 in spec:
  if k0!=l:p=p*(exactpair-k0*Id)/(l-k0)
 projs[l]=p
topP=projs[Etop]; topB=sy.Matrix.hstack(*topP.columnspace()); assert topB.shape==(16,6)
topD=(topB.T*pairgram*topB).inv()*topB.T*pairgram
rx=vm*sy.kronecker_product(topB,g)
lx=sy.kronecker_product(gdual,topD)*vm
h2rat=sy.zeros(6)
for a,pa in projs.items():
 for b,pb in projs.items():
  d=Etop+E0-a-b
  if d:
   # sparse Kronecker product action is a sum of exact rational virtual resolvents.
   h2rat += lx*sy.kronecker_product(pa,pb)*rx/d
v2rat=h2rat.eigenvals()
print('exact second hop',v2rat)
assert all(k<0 for k in v2rat)
assert np.allclose(sorted(map(float,np.linalg.eigvals(h2).real)),sorted([float(k) for k,m in v2rat.items() for _ in range(m)]))
# Test absence of *any* single weak-link matrix element between top and vacuum on one site.
dark_external_L=sy.kronecker_product(gdual,Id)*vm*sy.kronecker_product(topB,Id)
dark_external_R=sy.kronecker_product(Id,gdual)*vm*sy.kronecker_product(Id,topB)
print('dark to vacuum local selection',dark_external_L==sy.zeros(16,96),dark_external_R==sy.zeros(16,96))
assert dark_external_L==sy.zeros(16,96) and dark_external_R==sy.zeros(16,96)
onsL=sy.zeros(6);onsR=sy.zeros(6);gs2=sy.Rational(0)
lxL=sy.kronecker_product(topD,gdual)*vm
rxR=vm*sy.kronecker_product(g,topB)
lx0=sy.kronecker_product(gdual,gdual)*vm
rx0=vm*sy.kronecker_product(g,g)
for a,pa in projs.items():
 for b,pb in projs.items():
  d=Etop+E0-a-b
  if d:
   pr=sy.kronecker_product(pa,pb)
   onsL+=lxL*pr*rx/d
   onsR+=lx*pr*rxR/d
  d0=2*E0-a-b
  if d0:gs2+=(lx0*sy.kronecker_product(pa,pb)*rx0)[0]/d0
ons=onsL+onsR-2*gs2*sy.eye(6)
comm=ons*h2rat-h2rat*ons
print('second ground shift',gs2,'onsite commutes?',comm==sy.zeros(6),'onsite eig',ons.eigenvals())
print('top second-order dispersion at k=0', (ons+2*h2rat).eigenvals())
print('top second-order dispersion at k=pi',(ons-2*h2rat).eigenvals())
assert comm==sy.zeros(6)
heavy=[]
for h,m in sorted(v2rat.items()):
 p=sy.eye(6)
 for h0 in v2rat:
  if h0!=h:p=p*(h2rat-h0*sy.eye(6))/(h-h0)
 v0=sy.trace(p*ons)/m
 assert p*ons==v0*p
 heavy.append({'multiplicity':int(m),'hop2':str(h),'onsite2':str(v0),'k0_shift2':str(v0+2*h),'kpi_shift2':str(v0-2*h)})
 print('heavy',h,m,v0)
# Numeric two-dimer exact diagonalizations across decreasing eta.
comparisons=[]
for eta in (.1,.04,.02,.01,.005):
 h=np.kron(np.diag(ep),np.eye(16))+np.kron(np.eye(16),np.diag(ep))+eta*v
 e2=np.linalg.eigvalsh(h); e2-=e2[0]
 pred1=sorted([d+sign*eta*(d-1/48)/4 for d in ep[1:10] for sign in [-1,1]]) 
 predtop=[]
 # one weak edge: onsiteL/R and offdiagonal h2, relative to ground shift.
 topblock=np.block([[he2[np.ix_(HL,HL)],he2[np.ix_(HL,HR)]],[he2[np.ix_(HR,HL)],he2[np.ix_(HR,HR)]]])
 predtop=np.linalg.eigvalsh(topblock)-float(gs2)
 err1=max(abs(e2[1:19]-pred1));err2=max(abs(e2[19:31]-(1/48+eta**2*predtop)))
 comparisons.append(dict(eta=eta,first_error=round(err1,13),first_over_eta_squared=round(err1/eta**2,10),top_second_error=round(err2,13),top_over_eta_cubed=round(err2/eta**3,10),lowest_gap=round(e2[1],13),top_band_width=round(e2[30]-e2[19],13)))
print(json.dumps({'vacuum_bond_expectation':str(mu),'pair_energies_and_first_hopping':[{ 'energy':str(l-E0),'multiplicity':int(m),'hop':str((l-Etop)/4)} for l,m in sorted(spec.items()) if l!=E0],'lightest_gap':'7/576','two_particle_threshold':'7/288','first_order_dark_multiplicity':6,'exact_dark_to_vacuum_selection':True,'ground_shift2':str(gs2),'heavy_second_order_branches':heavy,'two_dimer_finite_checks':comparisons,'all_assertions_passed':True},indent=2))
