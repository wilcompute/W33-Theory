"""Explicit common magnetic/Payne/trinification H27 representation and E6 cubic."""
import numpy as np,itertools as it,json,sympy as sp
from pathlib import Path
w=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,w,w*w]);I=np.eye(3)
# Three cyclic oriented bifundamentals: A=(3,bar3,1), B=(1,3,bar3), C=(bar3,1,3).
# In matrix notation C has row in third SU3, column in first.
def action(U):
 return np.block([[np.kron(U[i],U[(i+1)%3].conj()) if i==j else np.zeros((9,9),complex) for j in range(3)]for i in range(3)])
TX=action([X,X,X]);TZ=action([I,Z@Z,Z])
assert np.allclose(TZ@TX,w*TX@TZ)
assert np.allclose(TX@TX@TX,np.eye(27)) and np.allclose(TZ@TZ@TZ,np.eye(27))
# Clock eigenvalue 1 multiplicity 9; canonical monomial orbit basis.
seeds=np.flatnonzero(abs(TZ.diagonal()-1)<1e-10)
T=np.column_stack([np.linalg.matrix_power(TX,k)[:,j] for j in seeds for k in range(3)])
assert np.allclose(T.conj().T@T,np.eye(27))
assert np.allclose(T.conj().T@TX@T,np.kron(np.eye(9),X))
assert np.allclose(T.conj().T@TZ@T,np.kron(np.eye(9),Z))
# Compare central characters with regular Payne addresses.
H=list(it.product(range(3),repeat=3));idx={g:i for i,g in enumerate(H)}
def mul(g,h):
 a,b,d=g;c,e,f=h;return ((a+c+b*f-d*e)%3,(b+e)%3,(d+f)%3)
def rho(g):
 a,b,d=g;return w**((a+2*b*d)%3)*np.linalg.matrix_power(X,b)@np.linalg.matrix_power(Z,d)
def tri(g):
 a,b,d=g;return w**((a+2*b*d)%3)*np.linalg.matrix_power(TX,b)@np.linalg.matrix_power(TZ,d)
Ts=[np.array([rho(g).conj().T[j,:]/3 for g in H]) for j in range(3)]
W=np.column_stack(Ts);assert np.allclose(W.conj().T@W,np.eye(9))
for h in H:
 inv=tuple(-x%3 for x in h);perm=[idx[mul(inv,g)] for g in H]
 assert np.allclose(W[perm],W@np.kron(I,rho(h)))
 assert np.allclose(T.conj().T@tri(h)@T,np.kron(np.eye(9),rho(h)))
# Three copies of the regular positive-central-character sector is exactly E6 27 as H-module.
J=T@np.kron(np.eye(3),W.conj().T)
assert np.allclose(J@J.conj().T,np.eye(27))
for h in H:
 inv=tuple(-x%3 for x in h);perm=[idx[mul(inv,g)] for g in H]
 L=np.eye(27)[perm]
 assert np.allclose(J@np.kron(np.eye(3),L),tri(h)@J)
# Explicit cubic E6 invariant in three matrix blocks.
def cubic(y):
 A,B,C=y.reshape(3,3,3);return np.linalg.det(A)+np.linalg.det(B)+np.linalg.det(C)-np.trace(A@B@C)
rng=np.random.default_rng(228)
for i in range(20):
 y=rng.normal(size=27)+1j*rng.normal(size=27)
 for g in H:
  assert abs(cubic(tri(g)@y)-cubic(y))<1e-10
# Restriction to a factorized 3-family state m tensor f is Hesse pencil.
# Compute exact coefficient polynomials in nine multiplicity coordinates.
m=sp.symbols('m0:9');f=sp.symbols('f0:3')
TT=sp.Matrix(np.rint(T.real).astype(int).tolist());assert np.max(abs(T.imag))<1e-12
yy=TT*sp.Matrix([a*b for a in m for b in f])
A,B,C=[sp.Matrix(3,3,list(yy[9*i:9*(i+1)])) for i in range(3)]
cub=sp.Poly(sp.expand(A.det()+B.det()+C.det()-sp.trace(A*B*C)),*f)
a=cub.coeff_monomial(f[0]**3);b=cub.coeff_monomial(f[0]*f[1]*f[2])
assert sp.expand(cub.as_expr()-a*sum(z**3 for z in f)-b*sp.prod(f))==0
# E8 external A2 opposite central character cancels diagonal H27 center.
GX=np.kron(TX,X);GZ=np.kron(TZ,Z.conj())
assert np.allclose(GX@GZ,GZ@GX)
# Every one of nine simultaneous characters occurs nine times.
chars=[]
for r,s in it.product(range(3),repeat=2):
 P=sum(w**(-r*i-s*j)*np.linalg.matrix_power(GX,i)@np.linalg.matrix_power(GZ,j) for i,j in it.product(range(3),repeat=2))/9
 chars.append(int(round(np.trace(P).real)))
assert chars==[9]*9
out=dict(E6_central_character_multiplicity={'0':0,'+1':27,'-1':0},Payne_regular_central_character_dimensions={'0':9,'+1':9,'-1':9},
 common_H27_generator='X=(X,X,X), Z=(I,Z²,Z) in cyclic bifundamentals',E6_Schrodinger_copies=9,Payne_positive_Schrodinger_copies=3,
 common_intertwiner_rank=27,intertwiner_source_dimension=81,exact_monomial_basis_columns=np.argmax(abs(T),axis=0).tolist(),
 Hesse_cubic_coefficients=[str(a),str(b)],E8_grade1_diagonal_H27_quotient_character_multiplicities=chars,
 scope='Explicit trinification action on supplied complex E6 27 cubic matrix model, exact monomial intertwiner (phases numeric checked), magnetic and Payne H27 generator choice. No full 27-address equivariant identification: central character obstruction. E8 grade1 27x3 diagonal quotient is abelian, not a derivation of a physical family gauge group. Hesse cubic on factorized state is not the U1-gauge-invariant magnetic Higgs coupling.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_trinification_magnetic_intertwiner.json').write_text(json.dumps(out,indent=2))
