"""Magnetic H27 family tensor selection and residual ternary shear comparator."""
import numpy as np,itertools as it,sympy as sp,json
from pathlib import Path
w=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,w,w*w])
D=np.diag([1,w,1])
assert np.allclose(D@Z@D.conj().T,Z) and np.allclose(D@X@D.conj().T,Z@X)
# Triple invariants by exact exponent orbit combinatorics, diagonal shift.
# Z invariance i+j+k=0 mod3; X cyclic shift gives three orbits.
trip=set(t for t in it.product(range(3),repeat=3) if sum(t)%3==0)
orbits=[]
while trip:
 t=min(trip);o={tuple((x+a)%3 for x in t) for a in range(3)}
 assert o<=trip;orbits.append(sorted(o));trip-=o
assert len(orbits)==3
# First is diagonal; other two contain all permutations of (0,1,2).
assert orbits[0]==[(0,0,0),(1,1,1),(2,2,2)]
ds=[0,1,0]
phases=[]
for o in orbits:
 p={sum(ds[x] for x in t)%3 for t in o};assert len(p)==1
 phases.append(p.pop())
assert phases==[0,1,1]
# H27 invariant Yukawa tensors with symmetric first two indices:
# two independent coefficients, diagonal and all-distinct; D invariance retains diagonal.
T0=np.zeros((3,3,3),int);T1=T0.copy()
for t in orbits[0]:T0[t]=1
for o in orbits[1:]:
 for t in o:T1[t]=1
def transform(T,U):
 return np.einsum('ai,bj,ck,ijk->abc',U,U,U,T)
for T in [T0,T1]:
 assert np.allclose(transform(T,X),T) and np.allclose(transform(T,Z),T)
assert np.allclose(transform(T0,D),T0) and np.allclose(transform(T1,D),w*T1)
a,b=sp.symbols('a b');h=sp.symbols('h0:3')
Y=sp.Matrix(3,3,lambda i,j:sum((a*int(T0[i,j,k])+b*int(T1[i,j,k]))*h[k] for k in range(3)))
det=sp.factor(Y.det())
assert sp.expand(det-((a**3+2*b**3)*h[0]*h[1]*h[2]-a*b*b*sum(x**3 for x in h)))==0
# Singlet Higgs with conjugate family reps => unique intertwiner I by Schur.
P=sum(np.kron(np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j),
              (np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j)).conj()) for i,j in it.product(range(3),repeat=2))/9
assert np.linalg.matrix_rank(P,tol=1e-9)==1
out=dict(ordered_triple_invariants=orbits,ternary_shear_exponents=phases,symmetric_triple_invariant_dimension=2,
 symmetric_H27_and_shear_invariant_dimension=1,
 Yukawa_matrix=[[str(Y[i,j]) for j in range(3)]for i in range(3)],determinant=str(det),
 shear_invariant_Yukawa='a diag(h0,h1,h2)',conjugate_families_singlet_Higgs_intertwiner_dimension=1,
 scope='Exact abstract representation-theory comparator for three charge-one H27 triplets and a particular order-three shear lift D; not computed theta-function Yukawa overlaps or geometric C3 lift on actual flux zero modes. A family triplet Higgs, charges and VEV potential are supplied. Full H27 invariance alone does not fix VEVs or physical masses.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_family_yukawa.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
