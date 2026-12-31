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



# Exact local projective irrep certificate.
Pbas=np.zeros((256,4),dtype=np.int64)
for m in (0,15): Pbas[np.ix_(idx[m],range((m//15)*2,(m//15+1)*2))]=Bb[m]
pb=sy.Matrix(Pbas);gram=pb.T*pb
def opint(M):
 assert np.max(abs(M.imag))<1e-9
 return sy.Matrix(np.rint(M.real).astype(np.int64))
def restrict(M):
 mp=opint(M)*pb
 a=gram.inv()*pb.T*mp
 assert pb*a==mp
 return a
# physical chirality and reflection act on the unpaired cell.
Ufull=op({0:K}); Rfull=op({i:G[0] for i in range(4)})
U=restrict(Ufull);R=restrict(Rfull)
assert U*R==-R*U and U*U==R*R==sy.eye(4)
def permutation_swap(i,j):
 z=np.arange(256); b=np.array(np.unravel_index(z,(4,4,4,4))).T
 b[:,[i,j]]=b[:,[j,i]]
 nextz=np.ravel_multi_index(b.T,(4,4,4,4))
 return np.eye(256,dtype=int)[:,nextz]
Ps=[restrict(permutation_swap(i,i+1)) for i in range(3)]
assert all(U*p==p*U and R*p==p*R for p in Ps)
generators=[U,R]+Ps
# Solve commutant dimension exactly (16 matrix components).
cols=[]
for i,j in it.product(range(4),repeat=2):
 mat=sy.zeros(4);mat[i,j]=1
 cols.append(sy.Matrix([entry for g in generators for entry in list(mat*g-g*mat)]))
M=sy.Matrix.hstack(*cols); print('commutant rank',M.rank());assert M.rank()==15
for sw in Ps: assert sw*sw==sy.eye(4)
# Continuous local monomer transport using original fourth-order bond, not ideal projector.
H_L=np.kron(pair,np.eye(4)); H_R=np.kron(np.eye(4),pair)
grid=np.linspace(0,1,201)
rows=[]
for s0 in grid:
 es=np.linalg.eigvalsh((1-s0)*H_R+s0*H_L)
 assert max(es[:4])-min(es[:4])<1e-10
 rows.append([s0,float(es[4]-es[0])])
print('path minimum gap',min(rows,key=lambda x:x[1]),flush=True)
# All-parameter exact gap via rational inertia at 17 anchors and Lipschitz interpolation.
gram3=sy.kronecker_product(gram,gram,gram)
TL=sy.kronecker_product(exactpair,sy.eye(4));TR=sy.kronecker_product(sy.eye(4),exactpair)
assert gram3*TL==TL.T*gram3 and gram3*TR==TR.T*gram3
# fraction-free symmetric elimination: leading determinant signs -> LDL signs.
def exact_inertia(a):
 den=sy.ilcm(*[sy.denom(x) for x in a]); a=[[int(x*den) for x in row] for row in a.tolist()]; n=len(a)
 prev=1; neg=0
 for k in range(n):
  if a[k][k]==0:
   # Symmetric row/column exchange within current Schur complement.
   j=next((i for i in range(k+1,n) if a[i][i]),None)
   if j is None: raise ValueError('zero diagonal; choose another threshold')
   a[k],a[j]=a[j],a[k]
   for row in a: row[k],row[j]=row[j],row[k]
  p=a[k][k];neg+=int(p*prev<0)
  for i in range(k+1,n):
   aik=a[i][k]
   for j in range(i,n):
    y=a[i][j]*p-aik*a[k][j];q,r=divmod(y,prev);assert r==0
    a[i][j]=q;a[j][i]=q
  prev=p
 return neg
records=[]
for n in range(17):
 q=sy.Rational(n,16)
 es=np.linalg.eigvalsh(float(q)*H_L+(1-float(q))*H_R)
 a=sy.Rational(int(np.ceil((es[3]+.0003)*10**6)),10**6)
 b=sy.Rational(int(np.floor((es[4]-.0003)*10**6)),10**6)
 A=gram3*(q*TL+(1-q)*TR)
 na=exact_inertia(A-a*gram3);nb=exact_inertia(A-b*gram3)
 assert na==4 and nb==4
 records.append(dict(s=str(q),low_upper=str(a),high_lower=str(b),inertia_low=na,inertia_high=nb))
 print('anchor',q,a,b,flush=True)
min_gap=min(sy.Rational(r['high_lower'])-sy.Rational(r['low_upper']) for r in records)
# spectral diameter of T is 1/48, so gap Lipschitz constant <=1/24.
cert_gap=min_gap-sy.Rational(1,24*32)
assert cert_gap>sy.Rational(1,400)
print('cert gap',cert_gap,flush=True)
# Endpoint and Kato transport controls in orthonormal coordinates.
g0=u[:,0];L0=np.kron(np.eye(4),g0[:,None]);R0=np.kron(g0[:,None],np.eye(4))
P0=L0.copy()
for s0 in grid[1:]:
 _,vec=np.linalg.eigh((1-s0)*H_R+s0*H_L)
 X0=vec[:,:4];cross=X0.T@P0
 a0,z0,b0=np.linalg.svd(cross)
 P0=X0@(a0@b0)
out=R0.T@P0
phase=np.trace(out)/4
assert np.max(abs(out-phase*np.eye(4)))<1e-10
assert abs(abs(phase)-1)<1e-10
# Finite-duration product evolutions retain global symmetry and thus conditional transfer
# map is scalar, with leakage allowed. Use common midpoint piecewise schedule.
timing=[]
for total in (100,500,1000,2000,4000):
 state=L0.astype(complex)
 steps=400
 for k in range(steps):
  s0=(k+.5)/steps
  vals,vec=np.linalg.eigh((1-s0)*H_R+s0*H_L)
  state=vec@(np.exp(-1j*vals*total/steps)[:,None]*(vec.T@state))
 amp=R0.T@state; alpha=np.trace(amp)/4
 residual=np.max(abs(amp-alpha*np.eye(4)))
 assert residual<1e-10
 timing.append(dict(duration=total,success_probability=round(abs(alpha)**2,12),scalar_residual=float(residual)))
print('timing',timing)

# Translation-twist certificate for periodic rectangular lattices in d=1,2,3.
# Test edge cochain and seam-crossing parity, no exponential-size Hilbert matrix.
def geometry(shape):
 d=len(shape); sites=list(it.product(*map(range,shape)))
 edges=[]
 for x in sites:
  for j in range(d):
   y=list(x);y[j]=(y[j]+1)%shape[j]
   edges.append((x,tuple(y),j))
 shift=lambda x:((x[0]+1)%shape[0],)+x[1:]
 twist=lambda x,y,j: int(j==0 and x[0]==shape[0]-1)
 old={(x,y,j):twist(x,y,j) for x,y,j in edges}
 translated={(shift(x),shift(y),j):old[x,y,j] for x,y,j in edges}
 for x,y,j in edges:
  # conjugating a site by U toggles incident bond twist; simultaneous U on both ends has no effect.
  got=translated[x,y,j]^(x[0]==0)^(y[0]==0)
  assert got==old[x,y,j]
 c=math.prod(shape[1:]); return (len(edges),c%2)
geo=[]
for d in (1,2,3):
 count=edges=odd=0
 for shape in it.product(range(3,9),repeat=d):
  e,o=geometry(shape);count+=1;edges+=e;odd+=o
 geo.append(dict(dimension=d,geometry_count=count,edge_identities=edges,odd_transverse_count=odd))
print(json.dumps({'exact_commutant_rank':15,'projective_multiplet_dimension':4,'certified_interpolation_gap':str(cert_gap),'rational_anchors':records,'numerical_201_point_minimum_gap':min(x[1] for x in rows),'kato_transfer_scalar_residual':float(np.max(abs(out-phase*np.eye(4)))),'kato_transfer_absolute_amplitude':float(abs(phase)),'finite_time_transfer':timing,'higher_dimensional_twist_controls':geo,'all_assertions_passed':True},indent=2))
