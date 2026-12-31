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


# Single local field-induced chirality mixer, exact shortest fourth-order words.
mvol={0:sy.Matrix(Bb[0])}
for size in range(1,5):
 for m in range(1,16):
  if m.bit_count()!=size:continue
  accum=sy.zeros(16,2)
  for i in range(4):
   if (m>>i)&1:
    pre=m^(1<<i)
    gam=opint(Gs[i][0][np.ix_(idx[m],idx[pre])])
    accum+=gam*mvol[pre]
  if m!=15:
   resolv=sum([sy.Matrix(n)/(d*e) for e,(n,d) in Sp[m].items()],sy.zeros(16))
   accum=resolv*accum
  mvol[m]=accum
BB=sy.Matrix(Bb[15]);target=-(BB.T*BB).inv()*BB.T*mvol[15]
Rblock=R[2:4,0:2]
coef=sy.trace(Rblock.inv()*target)/2
assert target==coef*Rblock
print('single field mixing coeff',coef,flush=True)
# Native symmetry-breaking local Hamiltonian terms:
P12,P23=Ps[:2];Kp=U
# two-pointer symmetrized conditional swap physical operator.
K1=op({0:K});K2=op({1:K})
S12=permutation_swap(0,1)
Cond=(K1+K2)@S12/2
assert np.array_equal(Cond,Cond.T.conj()) and np.array_equal(Cond@H,H@Cond)
CP=restrict(Cond);assert CP==Kp*P12
# Each local term is separately Gram self-adjoint and preserves parent exactly (R as a four-pointer term).
for a in [U,R,P12,P23,CP]: assert gram*a==a.T*gram
# Minimal pulse-type test: single composite local control C=R + P23 + U P12.
Ctrl=R+P23+CP
print('control trace',sy.trace(Ctrl),flush=True)
assert sy.trace(Ctrl)==0
# Algebra rank via integer modular coefficients; skew Hermitian over R complexifies to generators.
def modular(M,p):
 d=int(sy.ilcm(*[sy.denom(z) for z in M]));N=np.array((M*d).tolist(),dtype=np.int64)
 return N*pow(d,-1,p)%p
def lie(gs0,p):
 n=gs0[0].rows; gs=[modular(M,p) for M in gs0]
 piv=[];vecs=[];states=[]
 def add(x):
  x=x.ravel().copy()
  for i,v in zip(piv,vecs):
   y=x[i]
   if y:x=(x-y*v)%p
  nz=np.flatnonzero(x)
  if not len(nz):return False
  i=int(nz[0]);x=x*pow(int(x[i]),-1,p)%p
  piv.append(i);vecs.append(x);states.append(x.reshape(n,n))
  return True
 for g in gs:add(g)
 q=0
 while q<len(states):
  x=states[q];q+=1
  for g in gs:add((g@x-x@g)%p)
  if len(states)>=n*n-1:break
 return len(states)
T0=exactpair-sy.trace(exactpair)*sy.eye(16)/16
def controls(C):
 return [T0,sy.kronecker_product(C,sy.eye(4)),sy.kronecker_product(sy.eye(4),C)]
variants={'R':R,'R+P23':R+P23,'R+CP':R+CP,'P23+CP':P23+CP,'R+P23+CP':Ctrl}
rank_records={}
for label,c in variants.items():
 ranks=[lie(controls(c),p) for p in (257,509)]
 rank_records[label]=ranks
 print(label,ranks,flush=True)

assert rank_records['R+P23+CP']==[255,255] and coef==-sy.Rational(1,576)
# All support <=3 projected operators preserve uniform chirality. 1-/2-pointer Pauli fault census.
locpa=[np.kron(a,b) for a,b in it.product([I,X,Y,Z],repeat=2)][1:]
# Full basis columns pb are real integers; precompute monomial actions.
rows=[]
for a in locpa:
 ix=np.argmax(abs(a),axis=0);ph=a[ix,np.arange(4)]
 rows.append((ix,ph))
def fold(positions,labels):
 digits=bits.copy();factors=np.ones(256,complex)
 for i,k in zip(positions,labels):
  ix,ph=rows[k]
  factors*=ph[bits[:,i]]
  digits[:,i]=ix[bits[:,i]]
 ix=np.ravel_multi_index(digits.T,(4,)*4)
 v=np.zeros((256,4),complex);v[ix,:]=factors[:,None]*Pbas
 small=Pbas.T@v
 num=sy.Matrix(np.rint(small.real).astype(np.int64))+sy.I*sy.Matrix(np.rint(small.imag).astype(np.int64))
 return gram.inv()*num
faults={}
for weight in (1,2):
 hist={};bad=harmless=detected=0; examples=[]
 for pos in it.combinations(range(4),weight):
  for labels in it.product(range(15),repeat=weight):
   M=fold(pos,labels);prob=sy.trace(M*M)/4
   if M==sy.zeros(4):detected+=1;kind='detected'
   elif M==sy.trace(M)*sy.eye(4)/4:harmless+=1;kind='scalar'
   else:
    bad+=1;kind='logical_non_scalar'
    if len(examples)<3:examples.append(dict(positions=pos,labels=labels,projection_success=str(prob)))
   key=kind+':'+str(prob);hist[key]=hist.get(key,0)+1
 faults[str(weight)]={'detected':detected,'accepted_scalar':harmless,'non_scalar':bad,'histogram':hist,'examples':examples}
 print('faults',weight,faults[str(weight)],flush=True)
assert faults['1']['detected']==56 and faults['1']['non_scalar']==4
# Finite t numerical validation of uniform local mixer splitting.
field=sum(Gs[i][0] for i in range(4)); mixer=[]
for t in (.2,.4,.6,.8):
 es=np.linalg.eigvalsh(H+t*field)
 assert abs(es[0]-es[1])<1e-10 and abs(es[2]-es[3])<1e-10
 split=es[2]-es[0]
 mixer.append(dict(t=t,gap_over_t4=float(split/t**4),predicted='1/288',leakage_gap=float(es[4]-es[3])))

# Contact fault propagation in projected ququart model under exact prior contact involution.
proj={}
for e in exactpair.eigenvals():
 p=sy.eye(16)
 for f in exactpair.eigenvals():
  if f!=e:p=p*(exactpair-f*sy.eye(16))/(e-f)
 proj[e]=p
W=sum([sy.Integer(-1)**int(3456*e)*p for e,p in proj.items()],sy.zeros(16))
assert W*W==sy.eye(16)
contactprop=[]
for g,name in ((U,'chirality_U'),(R,'reflection_R'),(P12,'pointer_swap12'),(P23,'pointer_swap23'),(CP,'conditional_swap')):
 f=W*sy.kronecker_product(g,sy.eye(4))*W
 realigned=sy.Matrix(16,16,lambda a,b:f[(a//4)*4+b//4,(a%4)*4+b%4])
 localA=all(f[4*i+j,4*k+l]==(f[4*i,4*k] if j==l else 0) for i,j,k,l in it.product(range(4),repeat=4))
 localB=all(f[4*i+j,4*k+l]==(f[j,l] if i==k else 0) for i,j,k,l in it.product(range(4),repeat=4))
 contactprop.append(dict(fault=name,operator_schmidt_rank=realigned.rank(),local_only=bool(localA or localB)))
 print('propagate',contactprop[-1],flush=True)
print(json.dumps({'single_pointer_field_fourth_order_R_coefficient':str(coef),'two_ququart_lie_modular_ranks':rank_records,'universal_su16_dimension':255,'fault_census_ideal_projection':faults,'finite_mixer_checks':mixer,'contact_fault_propagation':contactprop,'all_assertions_passed':True},indent=2))
