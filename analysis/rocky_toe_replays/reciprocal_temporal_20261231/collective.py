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


# lightest two-state projection
light=[0,1,16,17];vlight=v[np.ix_(light,light)]
print('light projected bond',vlight)
print('light leakage norm', np.linalg.norm(v[:,light],ord=2), np.linalg.norm(v[np.ix_([i for i in range(256) if i not in light],light)],ord=2))
print('light one cell Schmidt',np.linalg.eigvalsh(u[:,1].reshape(4,4)@u[:,1].reshape(4,4).T))
# coefficient matrix in x/y/z Pauli convention two qubits per pointer cell.
p=[np.eye(2),X,Y,Z]; operators=[np.kron(x,y) for x in p for y in p]
labels=[''.join(x) for x in it.product('IXYZ',repeat=2)]
mat=np.array([[np.trace(np.kron(a,b)@pair)/16 for b in operators]for a in operators])
print('pauli', [(labels[i],labels[j],complex(mat[i,j]))for i,j in zip(*np.where(abs(mat)>1e-8))])
print('operator Schmidt eigenvalues',np.linalg.eigvalsh(mat.real))
# Chiral operator symmetry of local excitations
g=u[:,0].reshape(4,4)
for i in range(16):
 a=u[:,i].reshape(4,4)@g.T*4
 print('state',i,ep[i], 'sym/antisym',np.linalg.norm(a-a.T),np.linalg.norm(a+a.T), 'square scalar',np.linalg.norm(a@a-np.trace(a@a)/4*np.eye(4)))
# Microscopic projective symmetry certificate using exact Gaussian integers.
Ufull=op({0:K})
Rfull=op({i:G[0] for i in range(4)})
Icell=np.eye(256)
assert np.array_equal(Ufull@Ufull,Icell)
assert np.array_equal(Rfull@Rfull,Icell)
assert np.array_equal(Ufull@Rfull,-Rfull@Ufull)
assert np.array_equal(Ufull@H@Ufull,H)
assert np.array_equal(Rfull@H@Rfull,H)
checks=0
for i,a in it.product(range(4),range(4)):
 gamma=Gs[i][a]
 assert np.array_equal(Ufull@gamma@Ufull,(-1 if i==0 else 1)*gamma);checks+=1
 assert np.array_equal(Rfull@gamma@Rfull,(1 if a==0 else -1)*gamma);checks+=1
# Projected true symmetry controls, separate from exact full proof.
BB=np.zeros((256,4),complex)
for m in [0,15]: BB[np.ix_(idx[m],range(2*(m//15),2*(m//15+1)))]=B[m]
U=(BB.conj().T@Ufull@BB).real; R=(BB.conj().T@Rfull@BB).real
assert np.max(abs(U@R+R@U))<1e-10
assert np.max(abs(np.kron(U,U)@pair-pair@np.kron(U,U)))<1e-10
assert np.max(abs(np.kron(R,R)@pair-pair@np.kron(R,R)))<1e-10
def skron(ops):
 return reduce(lambda a,b:sp.kron(a,b,format='csr'),map(sp.csr_matrix,ops))
def ring(n,twist):
 dim=4**n
 nums=np.arange(dim);digits=np.array(np.unravel_index(nums,(4,)*n)).T
 nextnums=np.ravel_multi_index(np.roll(digits,1,axis=1).T,(4,)*n)
 shift=sp.csr_matrix((np.ones(dim),(nextnums,nums)),shape=(dim,dim))
 edge=skron([pair,np.eye(4**(n-2))]);edges=[edge]
 for i in range(n-1):edges.append(shift@edges[-1]@shift.T)
 h=sum(edges)
 Ul=skron([U,np.eye(4**(n-1))]);Ra=skron([R]*n)
 Ua=skron([U]*n)
 sym=shift
 if twist:
  h=h-edges[-1]+Ul@edges[-1]@Ul
  sym=Ul@shift
 else: sym=Ua
 q1=h@sym-sym@h;q2=h@Ra-Ra@h;anti=Ra@sym+sym@Ra
 r=lambda m: float(abs(m.data).max()) if m.nnz else 0.
 assert max(r(q1),r(q2),r(anti))<1e-10
 e=eigsh(h,k=6,which='SA',tol=1e-10,ncv=48,v0=np.random.default_rng(123).normal(size=dim),return_eigenvectors=False)
 e.sort();assert abs(e[0]-e[1])<1e-10
 return dict(n=n,twisted=twist,symmetry_residual=round(max(r(q1),r(q2),r(anti)),14),lowest_eigenvalues=[round(x,12) for x in e])
ringtests=[ring(n,n%2==0) for n in [3,4,5,6]]
# Kinematic Lorentz obstruction: E(k)=Delta+2 eta h cos k+...
# E(k)^2=m^2+c_eff^2 k^2+... yields c_eff^2/eta -> -2 Delta h.
from fractions import Fraction as F
dispersions=[(F(7,576),F(-5,2304),1),(F(5,384),F(-1,512),2),(F(1,72),F(-1,576),3),(F(17,1152),F(-7,4608),2),(F(1,64),F(-1,768),1),(F(1,48),F(0),6)]
vel=[dict(Delta=str(d),h=str(h),multiplicity=m,first_squared_cone=str(-2*d*h),relative_to_lightest=str((-2*d*h)/(-2*dispersions[0][0]*dispersions[0][1]))) for d,h,m in dispersions]
assert len(set(x['first_squared_cone'] for x in vel))==6

localgram=sy.diag(*[sy.Matrix(Bb[m].T@Bb[m]) for m in (0,15)])
realigned=sy.Matrix(16,16,lambda a,b:exactpair[(a//4)*4+b//4,(a%4)*4+b%4])
assert realigned.rank()==10
for k0 in range(16):
 for a in (realigned[:,k0], realigned[k0,:].T):
  m=sy.Matrix(4,4,list(a))
  assert localgram*m==m.T*localgram
gr=(exactpair+sy.eye(16)/54).nullspace()[0]
grm=sy.Matrix(4,4,list(gr));assert grm.det()!=0
symcount=0;skewcount=0
for l,mult in exactpair.eigenvals().items():
 for w in (exactpair-l*sy.eye(16)).nullspace():
  opw=sy.Matrix(4,4,list(w))*grm.inv()
  if l==sy.Rational(1,432):
   assert localgram*opw==-opw.T*localgram;skewcount+=1
  else:
   assert localgram*opw==opw.T*localgram;symcount+=1
assert (symcount,skewcount)==(10,6)
# Exact light-state projected interaction in rational nonorthogonal coordinates.
Gpair=sy.kronecker_product(localgram,localgram)
e0=sy.Rational(-1,54); e1=e0+sy.Rational(7,576)
g0=gr;g1=(exactpair-e1*sy.eye(16)).nullspace()[0]
# Rational inner products in product basis; normalizing with square roots cancels.
norm0=(g0.T*Gpair*g0)[0];norm1=(g1.T*Gpair*g1)[0]
lightB=sy.Matrix.hstack(g0/sy.sqrt(norm0),g1/sy.sqrt(norm1))
bb=sy.kronecker_product(lightB,lightB)
vmd=sy.kronecker_product(sy.eye(4),exactpair,sy.eye(4))
vproj=sy.simplify(bb.T*sy.kronecker_product(Gpair,Gpair)*vmd*bb)
x=sy.Matrix([[0,1],[1,0]])
assert vproj==-5*sy.eye(4)/1728-5*sy.kronecker_product(x,x)/2304
# Confirm higher levels are not removed exactly, independent of full ED.
leakmat=vmd*bb-bb*vproj
assert leakmat!=sy.zeros(*leakmat.shape)
print('exact real split',symcount,skewcount,'light slice',vproj)
print(json.dumps({'microscopic_symmetry_checks':checks+5,'ring_tests':ringtests,'operator_Schmidt_rank':10,'symmetric_excitation_count_including_vacuum':10,'antisymmetric_excitation_count':6,'light_projection_constant':'-5/1728','light_projection_XX':'-5/2304','light_projection_invariant':False,'formal_Ising_critical_eta':'14/5','squared_cone_coefficients':vel,'all_assertions_passed':True},indent=2))
