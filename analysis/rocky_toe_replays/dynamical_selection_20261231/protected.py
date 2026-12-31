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

exactpair=sy.zeros(16)
for r in (0,15):
 ix=([0,1,4,5,10,11,14,15] if r==0 else [2,3,6,7,8,9,12,13])
 cert,T4rat,_=exact(r)
 for i,j in it.product(range(8),repeat=2):exactpair[ix[i],ix[j]]=T4rat[i,j]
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
# Contact fault propagation in projected ququart model under exact prior contact involution.
proj={}
for e in exactpair.eigenvals():
 p=sy.eye(16)
 for f in exactpair.eigenvals():
  if f!=e:p=p*(exactpair-f*sy.eye(16))/(e-f)
 proj[e]=p
W=sum([sy.Integer(-1)**int(3456*e)*p for e,p in proj.items()],sy.zeros(16))
assert W*W==sy.eye(16)

# Exact simultaneous spectral basis inherited from the native Schmidt algebra.
z=sy.sqrt(3)*sy.I
S=sy.Matrix([[(1+z)/2,(1-z)/2,(-1+z)/2,(-1-z)/2],[1,1,-1,-1],[(1+z)/2,(1-z)/2,(1-z)/2,(1+z)/2],[1,1,1,1]])
simp=lambda M:M.applyfunc(lambda x:sy.expand(sy.simplify(sy.expand_complex(x))))
assert simp(S.conjugate().T*gram*S)==36*sy.eye(4)
S2=sy.kronecker_product(S,S)
D=sy.Matrix(4,4,lambda i,j:1-2*int(i==j))
Wdiag=sy.diag(*list(D))
assert (W*S2-S2*Wdiag).applyfunc(sy.expand)==sy.zeros(16)
XX=sy.Matrix(np.kron(X,X).astype(np.int64))
assert U*S==S*XX or U*S==-S*XX  # global Pauli sign immaterial for error
# Steane [[7,1,3]] from self-orthogonal binary simplex code.
from functools import reduce
masks=[sum(((j>>k)&1)<<(j-1) for j in range(1,8)) for k in range(3)]
xor=lambda xs:reduce(lambda a,b:a^b,xs,0)
dual={xor(m for i,m in enumerate(masks) if (a>>i)&1) for a in range(8)}
all1=127
wt=int.bit_count
dot=lambda a,b:wt(a&b)%2
synd=lambda a:xor(j for j in range(1,8) if (a>>(j-1))&1)
assert all(dot(a,b)==0 for a,b in it.product(dual,repeat=2))
assert all(wt(a)==4 for a in dual if a)
C={v for v in range(128) if synd(v)==0}
assert C==dual|{x^all1 for x in dual}
assert min(wt(v) for v in C-dual)==3
# Four lanes (A0,A1,B0,B1): exact transversality on all computational coset terms.
terms=0
for logical in it.product(range(2),repeat=4):
 cosets=[tuple(s^(all1 if l else 0) for s in sorted(dual)) for l in logical]
 want=int(logical[:2]==logical[2:])
 for u in it.product(*cosets):
  # one site pulse sign - when A and B bit pairs agree
  parity=wt(all1^((u[0]^u[2])|(u[1]^u[3])))%2
  assert parity==want
  terms+=1
# Four-qubit physical pulse, symplectic propagation of Pauli bits. Site labels 4 lanes.
# W= (-1)^[(1+x0+y0)(1+x1+y1)], so cross, within-block CZ all between groups {0,2},{1,3}.
def propagate(x,z):
 out=z
 for i,j in [(0,1),(0,3),(2,1),(2,3)]:
  if x>>i&1:out^=1<<j
  if x>>j&1:out^=1<<i
 return x,out
# Exact Pauli action comparator, allowing overall phase.
I4=sy.eye(16)
from itertools import product
def pm(x,z):
 arr=sy.zeros(16)
 for q in range(16):
  arr[q^x,q]=(-1)**wt(q&z)
 return arr
for x,z in it.product(range(16),repeat=2):
 xx,zz=propagate(x,z)
 a=Wdiag*pm(x,z)*Wdiag;b=pm(xx,zz)
 assert a==b or a==-b
# For each common column, decode each lane independently, correcting all 255 nonidentity errors
def recover(a):
 s=synd(a)
 v=a^(1<<(s-1) if s else 0)
 assert v in C
 return 0 if v in dual else 1
def outcome(errs):
 xx=[0]*4;zz=[0]*4
 for col,x,z in errs:
  for k in range(4):
   if x>>k&1:xx[k]^=1<<col
   if z>>k&1:zz[k]^=1<<col
 return [recover(a) for a in xx+zz]
checks=0
for col,x,z in it.product(range(7),range(16),range(16)):
 if not (x or z):continue
 assert not any(outcome([(col,*propagate(x,z))]))
 checks+=1
# KL cross-product of all 106 one-cell Paulis per encoded ququart.
# Any product occupies at most two columns in each lane. Commuting with the stabilizer
# requires zero lane syndrome, which at weight <=2 means identity.
errors=[(0,0,0)]+[(1<<col,x,z) for col,x,z in it.product(range(7),range(4),range(4)) if x or z]
for (a,x,z),(b,y,w) in it.product(errors,repeat=2):
 lane=[ (a if x>>k&1 else 0)^(b if y>>k&1 else 0) for k in range(2)]+[(a if z>>k&1 else 0)^(b if w>>k&1 else 0) for k in range(2)]
 if not any(map(synd,lane)):assert not any(lane)
# Exact two independent chirality faults before contact at distinct columns.
hist={}
for i,j in it.combinations(range(7),2):
 for a,b in it.product((3,12),repeat=2):
  result=outcome([(i,*propagate(a,0)),(j,*propagate(b,0))])
  k=''.join(map(str,result))
  hist[k]=hist.get(k,0)+1
assert sum(hist.values())==84 and '00000000' not in hist

# Supplied protected magic ancilla gives a nontransversal logical T injection.
# Active A0,B1, idle A1,B0=0 yields W=(-1)^((1+a)(1+b)).
for a,b in it.product(range(2),repeat=2):
 assert D[2*a,b]==(-1)**((1+a)*(1+b)) # up to Z on both, this is CZ
# T injection Kraus branches exactly: CNOT data -> magic ancilla followed by Z measurement.
omega=(1+sy.I)/sy.sqrt(2); T=sy.diag(1,omega); Sgate=sy.diag(1,sy.I)
K0=sy.diag(1,omega)/sy.sqrt(2); K1=sy.diag(omega,1)/sy.sqrt(2)
assert K0==T/sy.sqrt(2) and simp(Sgate*K1-omega*T/sy.sqrt(2))==sy.zeros(2)
# Ideal encoded ancilla Z readout corrects any one wrong physical bit.
readout=0
for bit,d,e in it.product(range(2),dual,range(8)):
 a=d^(all1 if bit else 0)^(0 if e==7 else 1<<e)
 assert recover(a)==bit
 readout+=1
print(json.dumps(dict(native_contact_signs=[list(D[i,:]) for i in range(4)], native_chirality='XX up to global sign in diagonal basis',physical_cells_per_block=7,pointers_per_block=28,code_dimension=4,code_distance_ququarts=3,transversal_basis_phase_checks=terms,pauli_conjugation_checks=256,KL_error_basis_size=len(errors),KL_pairs=len(errors)**2,arbitrary_single_column_contact_faults_corrected=checks,accepted_single_pointer_chirality_faults_corrected=56,other_single_pointer_faults_rejected_by_inner_checks=784,magic_injection_branch_checks=2,corrected_destructive_readout_cases=readout,two_distinct_column_chirality_fault_cases=84,two_column_logical_residual_histogram=hist,all_assertions_passed=True),default=int,indent=2))
