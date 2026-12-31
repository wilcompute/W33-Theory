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

# Exact two-ququart entangling pulse at rational-eigenphase dwell time.
localgram=gram;G2=sy.kronecker_product(gram,gram)
spec=exactpair.eigenvals();projectors={}
for e in spec:
 p=sy.eye(16)
 for f in spec:
  if f!=e:p=p*(exactpair-f*sy.eye(16))/(e-f)
 projectors[e]=p
 assert p*p==p
assert sum(projectors.values(),sy.zeros(16))==sy.eye(16)
assert all((3456*e).q==1 for e in spec)
pulse=sum([sy.Integer(-1)**int(3456*e)*p for e,p in projectors.items()],sy.zeros(16))
assert pulse*pulse==sy.eye(16) and pulse.T*G2*pulse==G2
for gen in generators: assert pulse*sy.kronecker_product(gen,gen)==sy.kronecker_product(gen,gen)*pulse
ent=[]
for i,j in it.product(range(4),repeat=2):
 v=pulse[:,4*i+j];A=sy.Matrix(4,4,list(v));norm=(v.T*G2*v)[0]
 reduced=A*gram*A.T*gram/norm
 purity=sy.trace(reduced*reduced)
 ent.append((str(purity),i,j,int(A.rank())))
print('product entanglement',ent,flush=True)
# Star-shaped monomer permutation loops (state graph abstract; each move is previous gap-certified transfer).
def star(m):
 # dimer index b, labels on remaining leaves; label -1 is occupied by dimer end.
 initial=tuple(list(range(m))+[-1]);seen={initial};queue=[initial]
 while queue:
  v=queue.pop();b=v.index(-1)
  for a in range(m+1):
   if a==b:continue
   w=list(v);w[a],w[b]=w[b],w[a];w=tuple(w)
   if w not in seen:seen.add(w);queue.append(w)
 assert len(seen)==math.factorial(m+1)
 loops=sum(v[-1]==-1 for v in seen);assert loops==math.factorial(m)
 # three moves exchange any pair while dimer returns to last leaf.
 for i,j in it.combinations(range(m),2):
  q=list(initial)
  for a in (i,j,m):
   b=q.index(-1);q[a],q[b]=q[b],q[a]
  exp=list(initial);exp[i],exp[j]=exp[j],exp[i]
  assert q==exp
 return dict(m=m,labeled_states=len(seen),closed_logical_permutations=loops)
starchecks=[star(m) for m in range(2,8)]
print('star',starchecks,flush=True)
# Orthogonal realignment/dual unitarity tests using metric on matrix-vectorized local operators.
# A two-site operator in nonorthonormal coordinates W: realignment C_(i,k),(j,l).
# Physical Euclidean HS metric for operator coordinates: G (row) tensor G^{-T} (column).
def realign(M):
 return sy.Matrix(16,16,lambda a,b:M[(a//4)*4+b//4,(a%4)*4+b%4])
# Orthonormal-coordinate realignment C_orth=(S⊗S^{-T}) C (S⊗S^{-T})^T.
# Thus C_orth C_orth^T=I iff C (G⊗G^{-1}) C^T=(G⊗G^{-1})^{-1}.
metric_realignment=sy.kronecker_product(gram,gram.inv())
Wreal=realign(pulse)
dual=Wreal*metric_realignment*Wreal.T==metric_realignment.inv()
# Partial transpose unitary test: transpose second subsystem in its physical metric.
# (I ⊗ t_G)(W) = (I ⊗ G^-1) plain partial transpose (I ⊗ G).
Wpt=sy.Matrix(16,16,lambda a,b:pulse[4*(a//4)+b%4,4*(b//4)+a%4])
Wpt=sy.kronecker_product(sy.eye(4),gram.inv())*Wpt*sy.kronecker_product(sy.eye(4),gram)
ptunit=Wpt.T*G2*Wpt==G2
print('operator Schmidt rank',Wreal.rank(),'dual-unitary',dual,'partial-transpose unitary',ptunit,flush=True)
# All 16 nonorthogonal product records attain maximal entanglement under this pulse.
assert all(p=='1/4' and rank==4 for p,i,j,rank in ent)
# Entanglement across equivalent time-space Choi bipartitions depends on these exact tests.
# Evaluate operator Schmidt squared spectrum in physical HS metric.
op_spec=(Wreal*metric_realignment*Wreal.T*metric_realignment).eigenvals()
print('reshuffled squared spectrum',op_spec,flush=True)
algebra=[]
for mat in (Wreal,Wreal.T):
 ops=[sy.Matrix(4,4,list(v)) for v in mat.columnspace()]
 comm=all(a*b==b*a for a,b in it.combinations(ops,2));sa=all(gram*a==a.T*gram for a in ops)
 rankspan=sy.Matrix.hstack(*[sy.Matrix(list(a)) for a in ops])
 includesI=rankspan.row_join(sy.Matrix(list(sy.eye(4)))).rank()==4
 print('Schmidt algebra commutative',comm,'self adjoint',sa,'includesI',includesI,flush=True)
 algebra.append((comm,sa,includesI))
star_algebra=[]
for mat in (Wreal,Wreal.T):
 ops=[sy.Matrix(4,4,list(v)) for v in mat.columnspace()]
 span=sy.Matrix.hstack(*[sy.Matrix(list(a)) for a in ops])
 def within(a):return span.row_join(sy.Matrix(list(a))).rank()==4
 adj=all(within(gram.inv()*a.T*gram) for a in ops)
 close=all(within(a*b) for a,b in it.product(ops,repeat=2))
 star_algebra.append((adj,close))
 assert adj and close
 print('Schmidt * algebra closed',adj,close,flush=True)
# Test accidental continuous multiplicity rotation symmetry (from S4 order-three element).
cyc=Ps[0]*Ps[1];jmat=cyc-cyc.inv()
assert jmat*jmat==-3*sy.eye(4)
Jtot=sy.kronecker_product(jmat,sy.eye(4))+sy.kronecker_product(sy.eye(4),jmat)
print('rotation symmetry',exactpair*Jtot==Jtot*exactpair,flush=True)
# Lie algebra dimension lower bound over modular fields for T acting on all three pairs.
A=sy.kronecker_product(exactpair,sy.eye(4))
B3=sy.kronecker_product(sy.eye(4),exactpair)
perm=np.zeros((64,64),int)
for i,j,k in it.product(range(4),repeat=3):perm[i*16+k*4+j,i*16+j*4+k]=1
P3=sy.Matrix(perm);C3=P3*A*P3.T
def modular(M,p):
 d=int(sy.ilcm(*[sy.denom(z) for z in M]));N=np.array((M*d).tolist(),dtype=np.int64)
 return N*pow(d,-1,p)%p
def lie(p):
 gs=[modular(M,p) for M in [A,B3,C3]]
 piv=[];vecs=[];states=[]
 def add(x):
  x=x.ravel().copy()
  for i,v in zip(piv,vecs):
   y=x[i]
   if y:x=(x-y*v)%p
  nz=np.flatnonzero(x)
  if not len(nz):return False
  i=int(nz[0]);x=x*pow(int(x[i]),-1,p)%p
  piv.append(i);vecs.append(x);states.append(x.reshape(64,64))
  return True
 for g in gs:add(g)
 q=0
 while q<len(states):
  x=states[q];q+=1
  for g in gs:add((g@x-x@g)%p)
  assert len(states)<=176
 print('lie',p,len(states),flush=True)
 return len(states)
dims=[lie(p) for p in (257,509)]
# Projective move contraction as independent exact check of phase-corrected transport.
gvec=(exactpair+sy.eye(16)/54).nullspace()[0]; gmat=sy.Matrix(4,4,list(gvec))
gnorm=(gvec.T*G2*gvec)[0]
assert gmat.T==gmat
contract=gmat*gram*gmat.T*gram/gnorm
assert contract==sy.eye(4)/4
print('projection contraction',contract,flush=True)
# Necessary exact unitary-pulse facts
assert Wreal.rank()==4 and not dual and ptunit
assert op_spec=={sy.Integer(4):4,sy.Integer(0):12}
assert all(x[0] and x[2] for x in algebra) and all(x[0] and x[1] for x in star_algebra)
assert exactpair*Jtot==Jtot*exactpair
assert dims==[136,136]
print(json.dumps({'star_exchange':starchecks,'move_postselected_amplitude':'1/4','three_move_exchange_postselected_probability':'1/4096','pulse_dimensionless_time':'3456*pi','pulse_minus_eigenspace_dimension':int(sum(m for e,m in spec.items() if int(3456*e)%2)),'pulse_involution':True,'product_basis_entanglement_checks':[dict(i=i,j=j,purity=p,schmidt_rank=k) for p,i,j,k in ent],'pulse_operator_Schmidt_squared_spectrum':{str(k):int(v) for k,v in op_spec.items()},'dual_unitary':dual,'partial_transpose_unitary':ptunit,'commutative_unital_adjoint_closed_Schmidt_algebras':True,'three_defect_lie_dimension_lower_bound':136,'modular_ranks':dict(zip(['257','509'],dims)),'continuous_multiplicity_rotation_symmetry':True,'all_assertions_passed':True},indent=2))
