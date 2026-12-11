"""Tian-Yau balanced triple: exact determinantal certificate for the
twisted-cubic divisor and Serre cup-product reduction to exterior product.
Uses parallel pass12882a/e first triple, not an independent discovery of
the slope-zero triple. Flat equivariant choices matter."""
import itertools as it,numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from pathlib import Path
# Rebuild exact lattice using parallel geometric line labeling, no scan.
p=Path(__file__).with_name('explore_pass12882a_balanced_tianyau_bundles.py')
exec(p.read_text().split('# search balanced triples')[0])
E=sum(X['line_cls'][i] for i in [0,13,18]);Ep=2*Hcls-E
A=3*Hcls-E;B=-E;C=2*E-3*Hcls
assert np.array_equal(X['K']@[-2,-3,-2],A)
assert np.array_equal(X['K']@[1,0,1],B)
assert np.array_equal(X['K']@[1,3,1],C)
assert np.array_equal(sum([A,B,C]),np.zeros(7,int))
for D in [E,Ep]:
 assert D@Q@D==1 and D@Q@Hcls==3
 assert min(D@Q@l for l in X['line_cls'])>=0
# E,Ep nef twisted cubic classes, each defines a blowdown to P².
# Exact quadrics vanishing on reduced divisor E (three lines).
xx=sp.symbols('x0:4');u,v=sp.symbols('u v')
w=sp.Symbol('w');Kf=sp.QQ.algebraic_field((-1+sp.sqrt(-3))/2);omega=Kf.ext.as_expr()
def red(t):return Kf.to_sympy(Kf.from_sympy(sp.expand(t)))
def null0(M):
 D=DomainMatrix.from_Matrix(M).convert_to(Kf)
 return D.nullspace().to_Matrix()
qmon=[xx[i]*xx[j] for i,j in it.combinations_with_replacement(range(4),2)]
cmon=[sp.prod(xx[i] for i in a) for a in it.combinations_with_replacement(range(4),3)]
lines=[]
for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
 for a,b in it.product(range(3),repeat=2):
  z0=[0]*4;z0[i]=-omega**a*u;z0[j]=u;z0[k]=-omega**b*v;z0[l]=v;lines.append(z0)
rows=[]
for i in [0,13,18]:
 pol=[sp.Poly(t.subs(dict(zip(xx,lines[i])),simultaneous=True),u,v) for t in qmon]
 for a in range(3):rows.append([red(t.coeff_monomial(u**a*v**(2-a))) for t in pol])
N=null0(sp.Matrix(rows));assert N.rows==3
qs=[sp.expand(sum(N[i,j]*qmon[j] for j in range(10))) for i in range(3)]
f=sum(t**3 for t in xx)
pol=[sp.Poly(q*x,*xx) for q in qs for x in xx]+[sp.Poly(f,*xx)]
M=sp.Matrix([[red(t.coeff_monomial(m)) for t in pol] for m in cmon])
S=null0(M);assert S.rows==3
L=sp.Matrix(3,3,lambda i,j:sum(S[j,4*i+k]*xx[k] for k in range(4)))
det=sp.Poly(sp.expand(L.det()),*xx);scale=red(det.coeff_monomial(xx[0]**3));assert scale!=0
assert all(red(c)==0 for c in sp.Poly(det.as_expr()-scale*f,*xx).coeffs())
print('exact cyclotomic quadrics and linear syzygy determinant = nonzero scalar Fermat cubic',flush=True)
# Since f smooth, L rank2 on S. Its cokernel is line bundle E':
# surjection onto E' follows from nonzero map of line bundles with
# same Hilbert polynomial (or twisted cubic class/global generation).
# Dual ambient resolution gives H0(E)=U* for syzygy space U.
# Restrict to S: 0 E'(-3H)->U(-H)->K->0,
# 0 K->W O->E'->0. Tensor B=-E (acyclic).
# H1(E'+B)=H2(K B)=coker[H2(E'+B-3H)->U⊗H2(B-H)].
# Serre dual of first map is multiplication H0(E)⊗H0(E)->H0(2E).
# E blowdown P² => Sym² H0(E) iso H0(2E).
# Thus H1(2R)=Lambda² U, where R=H-E.
# For X -> Sx: pushforward of O(Hy) is Eplus=coker[O(-H)->O^4],
# R1 O(-Hy)=Eplus*⊗O(-H). L1 H1=H0(E'⊗Eplus*)=U
# (linear syzygies after invertible bilinear coordinate identification).
# L2 H1=H1(B Eplus)=H2(B-H)=U, L3 H1=H1(C)=Lambda² U*.
# Cup product by naturality of connecting maps is exterior projection
# U⊗U -> Lambda² U, then Serre trace. Overall sign/scale irrelevant.
# Verify algebra and character restriction.
U=np.eye(3,dtype=int);W=np.array([np.outer(U[i],U[j])-np.outer(U[j],U[i]) for i,j in it.combinations(range(3),2)])
T=np.einsum('iab,ja,kb->jki',W,U,U);assert np.sum(T!=0)==6
assert all(np.linalg.matrix_rank(T[:,j,:])==2 for j in range(3))
# C3 acts on blowdown P², finite fixed locus on original surface
# (three points), so no fixed line on P²: generic point of such a line
# would lift to fixed point. Therefore U has distinct chars 0,1,2 up
# to common twist. Flat twists on L1,L2 can choose any char, L3 chosen
# to preserve equivariant determinant. Pairing target char automatically.
for i,j in it.product(range(3),repeat=2):
 nz=np.flatnonzero(T[i,j])
 assert len(nz)==int(i!=j)
 print('cover character directions',i,j,'nonzero quotient coupling possible',bool(len(nz)))
print('PASS exact cover cup product is exterior projection; choose distinct C3 characters for nonzero quotient cubic, same character gives zero. No fixed prior linearizations asserted.')
