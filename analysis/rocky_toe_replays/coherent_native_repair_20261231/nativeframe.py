"""Exact native affine fermion action versus spinorial tetrahedral shear."""
import itertools as it,json,numpy as np
from scipy.linalg import null_space
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
G=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)])
Id=np.eye(4); edges=list(it.combinations(range(4),2))
e=np.eye(6);d=[];s=[]
while len(d)<3:
 i=next(i for i in range(6) if all(abs(z[i])<.1 for z in d)); j=edges.index(tuple(sorted(set(range(4))-set(edges[i]))))
 d.append((e[i]-e[j])/np.sqrt(2));s.append((e[i]+e[j])/np.sqrt(2))
Q=np.array(d+[(s[0]-s[1])/np.sqrt(2),(s[0]+s[1]-2*s[2])/np.sqrt(6)]).T
def gamma(v):return np.einsum('a,aij->ij',v,G)
def edgeperm(p):
 O=np.zeros((6,6))
 for j,a in enumerate(edges):O[edges.index(tuple(sorted(p[i] for i in a))),j]=1
 return Q.T@O@Q
pts=list(it.product(range(3),repeat=2));st=list(it.combinations(range(9),3));idx={v:i for i,v in enumerate(st)}
C=np.zeros((84,4),int)
for j,v in enumerate([(1,k)for k in range(3)]+[(0,1)]):
 u=set(pts)
 while u:
  a=min(u);line=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3)for t in range(3)]
  z=[pts.index(p)for p in line];C[idx[tuple(sorted(z))],j]=(-1)**sum(x>y for x,y in it.combinations(z,2));u.difference_update(line)
assert np.array_equal(C.T@C,3*Id)
native={}
for f in it.product(range(3),repeat=4):
 M=np.array(f).reshape(2,2)
 if (M[0,0]*M[1,1]-M[0,1]*M[1,0])%3==0:continue
 p9=[pts.index(tuple(M@np.array(p)%3)) for p in pts];R=np.zeros_like(C)
 for i,a in enumerate(st):
  z=[p9[k] for k in a];R[idx[tuple(sorted(z))]]=C[i]*(-1)**sum(x>y for x,y in it.combinations(z,2))
 T=C.T@R/3
 assert np.array_equal(C@T,R)
 p=tuple(np.argmax(abs(T),axis=0));native.setdefault(p,[]).append((M,T))
assert len(native)==24 and all(len(v)==2 and np.array_equal(v[0][1],-v[1][1]) for v in native.values())
Ts=[];Ls=[];Os=[]
for j in range(3):
 p=list(range(4));p[j],p[j+1]=p[j+1],p[j];p=tuple(p)
 M,T=native[p][0];O=edgeperm(p);ev,V=np.linalg.eigh(O);L=gamma(V[:,0])@gamma(V[:,1])
 Ts.append(T);Ls.append(L);Os.append(O)

# Rational/integer Clifford certificate; matrices extracted by the spin-lift
# intertwiner above and now fixed (no basis-selection randomness).
import sympy as sy
mats=[
[[-1,0,1,1],[0,-1,1,-1],[1,1,1,0],[1,-1,0,1]],
[[-1,1,0,-1],[1,1,1,0],[0,1,-1,1],[-1,0,1,1]],
[[-1,-1,-1,0],[-1,1,0,-1],[-1,0,1,1],[0,-1,1,-1]],
[[0,1,-1,-2],[-1,0,-2,1],[1,2,0,1],[2,-1,-1,0]],
[[0,-1,-1,0],[1,0,0,1],[1,0,0,-1],[0,-1,1,0]]]
H=[sy.Matrix(m)/sy.sqrt(3) for m in mats[:3]]+[sy.I*sy.Matrix(mats[3])/sy.sqrt(6),sy.I*sy.Matrix(mats[4])/sy.sqrt(2)]
ident=sy.eye(4)
for i,j in it.product(range(5),repeat=2):
 assert sy.simplify(H[i]*H[j]+H[j]*H[i]-2*int(i==j)*ident)==sy.zeros(4)
# exact unnormalized edge basis, with integer columns
D0=sy.Matrix([[int(round(a)) for a in row] for row in np.column_stack([Q[:,:3]*np.sqrt(2),Q[:,3]*2,Q[:,4]*np.sqrt(12)])])
Qe=D0*sy.diag(1/sy.sqrt(2),1/sy.sqrt(2),1/sy.sqrt(2),sy.Rational(1,2),1/sy.sqrt(12))
assert sy.simplify(Qe.T*Qe)==sy.eye(5)
for p,lst in native.items():
 O=sy.zeros(6)
 for j,a in enumerate(edges):O[edges.index(tuple(sorted(p[i] for i in a))),j]=1
 O=sy.simplify(Qe.T*O*Qe)
 for _,T in lst:
  T=sy.Matrix(T.astype(int))
  for k in range(5):
   assert sy.simplify(T*H[k]*T.T-sum((O[i,k]*H[i] for i in range(5)),sy.zeros(4)))==sy.zeros(4)
# Check adjoint decomposition and native physical pair lift.
Ng=np.array([np.array(h).astype(complex) for h in H])
pairs=list(it.combinations(range(9),2));idx2={v:i for i,v in enumerate(pairs)}
ann=[]
for k in range(9):
 A=np.zeros((36,84),int)
 for j,a in enumerate(st):
  if k in a:A[idx2[tuple(i for i in a if i!=k)],j]=(-1)**a.index(k)
 ann.append(A)
D=np.concatenate([a@C for a in ann],axis=1)
assert np.array_equal(D.T@D,np.eye(36,dtype=int))
# Use integer numerators to certify exact physical pair lift.
physical=[]; leakage=0.; logical=0.; covariance=0.
for m in mats:
 P=D@np.kron(np.eye(9,dtype=int),np.array(m))@D.T
 # actual physical Hermitian operator is scaled by i for skew matrices
 r= sum(a.T@P@a for a in ann)
 assert np.array_equal(r@C,3*C@np.array(m))
 physical.append(dict(pair_matrix_nonzeros=int(np.count_nonzero(P)),three_particle_nonzeros=int(np.count_nonzero(r))))
# gauge consistency: translation acts as identity on code and permutes syndrome.
translations=0
for v in pts:
 p9=[pts.index(tuple((np.array(p)+v)%3)) for p in pts];R=np.zeros_like(C)
 for j,a in enumerate(st):
  z=[p9[k] for k in a];R[idx[tuple(sorted(z))]]=C[j]*(-1)**sum(x>y for x,y in it.combinations(z,2))
 assert np.array_equal(R,C);translations+=1
# finite group commutant dimension via exact real signed permutation action
As=[]
for _,lst in native.items():
 T=lst[0][1].astype(int);As.append(np.kron(np.eye(4,dtype=int),T)-np.kron(T.T,np.eye(4,dtype=int)))
assert sy.Matrix(np.concatenate(As)).rank()==15
# verify projective lift relation and ordinary representation obstruction
assert np.array_equal(Ts[0]@Ts[2],-Ts[2]@Ts[0])
assert all(np.array_equal(T@T,Id) for T in Ts)
# Complex conjugation acts +++--: non-Abelian topological orientation is linked to
# two imaginary shear controls, but reversing both preserves orientation degree.
signs=[int(1 if sy.conjugate(h)==h else -1) for h in H]
assert signs==[1,1,1,-1,-1]
# Character inner products certify which deformation components real exchange can realize.
# Compute exact rational traces in the native edge basis.
mult=sy.zeros(2)
for p,lst in native.items():
 T=sy.Matrix(lst[0][1].astype(int)); O=sy.zeros(6)
 for j,a in enumerate(edges):O[edges.index(tuple(sorted(p[i] for i in a))),j]=1
 O=sy.simplify(Qe.T*O*Qe)
 tr=sy.trace(T);tr2=sy.trace(T*T)
 chi=[sy.trace(O[:3,:3]),sy.trace(O[3:,3:])]
 for i,a in enumerate([(tr**2+tr2)/2,(tr**2-tr2)/2]):
  for j in range(2):mult[i,j]+=a*chi[j]/24
assert mult==sy.Matrix([[2,0],[0,1]])
# Two imaginary doublet controls synthesized EXACTLY using only real symmetric
# physical pair Hamiltonians, not merely perturbative commutators.
from scipy.linalg import expm
Cn=C/np.sqrt(3)
def lift(h):
 P=D@np.kron(np.eye(9),h)@D.T/3
 return sum(a.T@P@a for a in ann)
A=Ng[0]; Ap=lift(A)
R=expm(-1j*np.pi*Ap/4); Rm=R.conj().T
real_pulse=[]
for j in [3,4]:
 B=1j*A@Ng[j]
 assert np.max(abs(B.imag))<1e-10 and np.max(abs(B-B.T))<1e-10
 Bp=lift(B.real);target=Ng[j]
 er=np.max(abs(R@Bp@Rm@Cn-Cn@target))
 reverse=np.max(abs(Rm@Bp@R@Cn+Cn@target))
 assert er<1e-10 and reverse<1e-10
 # finite dwell at both signs, compare complete projected logical propagator
 er2=max(np.max(abs(R@expm(-1j*t*Bp)@Rm@Cn-Cn@expm(-1j*t*target))) for t in [.125,.5,1.1])
 assert er2<1e-10
 real_pulse.append(dict(target=j+1,conjugation_residual=float(er),reverse_residual=float(reverse),finite_dwell_residual=float(er2)))
# Native hypercharge operator from previous 5-space does not commute with full spin lifts of SO5.
# It is invariant under S4, but a true continuous internal generator cannot
# act on the same irreducible 4-state Clifford algebra without another factor.
prod=H[0]*H[1]*H[2]*H[3]*H[4]
assert prod in (ident,-ident)
print(json.dumps(dict(native_actions=48,exact_covariance_checks=240,exact_clifford_checks=25,
translation_checks=translations,commutant_dimension=1,transposition_square=1,
disjoint_anticommute=True,gamma_numerators=mats,gamma_denominators=["sqrt(3)"]*3+["sqrt(6)/i","sqrt(2)/i"],
physical_pair_lift=physical,real_and_skew_shape_multiplicities=[[int(mult[i,j]) for j in range(2)]for i in range(2)],native_real_pulse=real_pulse,complex_conjugation_signs=signs,volume_element=int(prod[0,0])),indent=2))
