"""Ternary invariant isotropic D5 flux, three-family index and magnetic H27."""
import sympy as sp,numpy as np,itertools as it,json
from pathlib import Path
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
I=sp.eye(4);perm=[0,2,3,1];C=sp.Matrix.hstack(*[I[:,i] for i in perm])
assert C**3==I and C.det()==1
a,b=sp.symbols('a b',real=True)
F=sp.Matrix([[0,a,a,a],[-a,0,b,-b],[-a,-b,0,b],[-a,b,-b,0]])
assert C.T*F*C==F
s=sp.symbols('s:6');G=sp.zeros(4)
for x,(i,j) in zip(s,it.combinations(range(4),2)):G[i,j]=x;G[j,i]=-x
sol=sp.linsolve(list(C.T*G*C-G),s)
assert len(next(iter(sol)).free_symbols)==2
pf=lambda M:M[0,1]*M[2,3]-M[0,2]*M[1,3]+M[0,3]*M[1,2]
assert pf(F)==3*a*b
assert all(sp.expand(x)==0 for x in (F**2+3*a*a*I).subs(b,a))
assert all(sp.expand(x)==0 for x in (F**2+3*a*a*I).subs(b,-a))
# F^T F isotropic implies a²=b² from diagonal comparison; primitive integer nonzero ±1.
K=F.subs({a:1,b:1})
assert K**2==-3*I and K.det()==9
assert list(smith_normal_form(K,domain=ZZ).diagonal())==[1,1,3,3]
# Flux descends to D5: pullback under projection to Z4; reflection y->-y
# and C3 (fixing e1 and fifth coordinate) preserve both lattice and gluing.
# Quadratic transition signs give invariant line bundle, not just invariant curvature.
def c(n):return sum(int(K[i,j])*n[i]*n[j] for i,j in it.combinations(range(4),2))%2
for n,m in it.product(list(it.product([0,1],repeat=4)),repeat=2):
 assert (c(tuple(x+y for x,y in zip(n,m)))-c(n)-c(m)-int((sp.Matrix(n).T*K*sp.Matrix(m))[0]))%2==0
 assert c(list(C*sp.Matrix(n)))==c(n)
# Magnetic translation group K^-1 Z4 / Z4, order9 and exponent3.
ker=[sp.Matrix(v) for v in it.product(range(3),repeat=4) if all(int(x)%3==0 for x in K*sp.Matrix(v))]
assert len(ker)==9
u=sp.Matrix([0,1,1,1]);v=sp.Matrix([1,0,2,1]);UV=sp.Matrix.hstack(u,v)
assert all(int(x)%3==0 for x in K*UV)
assert (u.T*K*v)[0]==-3
coords={tuple(int(x)%3 for x in UV*sp.Matrix([i,j])):(i,j) for i,j in it.product(range(3),repeat=2)}
assert len(coords)==9
action=sp.Matrix.hstack(*[sp.Matrix(coords[tuple(int(x)%3 for x in C*z)]) for z in [u,v]])
assert action!=sp.eye(2) and all(int(x)%3==0 for x in action**3-sp.eye(2)) and action.det()%3==1
# Schrödinger representation of order-27 Heisenberg group on the three chiral zero modes.
w=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,w,w*w])
assert np.allclose(Z@X,w*X@Z)
grp=[w**c*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for c,a,b in it.product(range(3),repeat=3)]
assert len({tuple(np.rint(np.r_[z.real.ravel(),z.imag.ravel()]*1e8).astype(np.int64)) for z in grp})==27
# Classical 4D Einstein frame radion potential: V=-A L^-14+B L^-9+C L^-5.
# A>0 negative Casimir, B>=0 flux. At stationary V'=0:
L,A,B,Cc=sp.symbols('L A B C',positive=True)
# allow bulk coefficient signed via independent c
cc=sp.symbols('c',real=True)
V=-A/L**14+B/L**9+cc/L**5
ast=(9*B*L**5+5*cc*L**9)/14
Vst=sp.simplify(V.subs(A,ast));d2=sp.simplify(sp.diff(V,L,2).subs(A,ast))
assert sp.simplify(Vst-(5*B+9*cc*L**4)/(14*L**9))==0
assert sp.simplify(d2+45*(B+cc*L**4)/L**11)==0
# Stable min requires c L^4<-B -> Vst negative. For c>=0 no stable min.
out=dict(C3_matrix=np.array(C,int).tolist(),invariant_integral_flux_general=str(F),isotropic_condition='a²=b²',
 primitive_nonzero_flux=np.array(K,int).tolist(),primitive_Pfaffian=3,flux_squared_norm=6,
 flux_smith=[1,1,3,3],magnetic_translation_group='Z3 x Z3',magnetic_translation_generators_numerators=[list(map(int,u)),list(map(int,v))],
 commutator_pairing='-1/3',C3_action_mod3=np.array(action,int).tolist(),Heisenberg_group_order=27,
 conditional_chiral_family_count=3,
 Einstein_frame_radion_potential=str(V),stationary_value=str(Vst),stationary_second_derivative=str(d2),
 radion_no_go='For negative massless Casimir, positive two-form flux and arbitrary bulk cosmological term, every stable stationary point in this three-term Einstein-frame ansatz is AdS; for nonnegative bulk term no stable stationary point.',
 scope='Exact symmetry/integrality result for supplied horizontal positive or negative selfdual flux and C3 invariance, reflection projection, primitive nonzero flux sector. Index from positive line bundle on flat complex T4, not a prediction that flux condenses. Magnetic H27 is standard finite theta group realized here on three family zero modes, no identified map to existing repository H27 beyond abstract representation. 4D Einstein-frame potential assumes standard higher-dimensional Einstein reduction and common isotropic radius; not derived from native lattice.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_ternary_flux_H27.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
